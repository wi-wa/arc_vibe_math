# STATEMENT

**Lemma 42.** This gives an affirmative answer to [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] on a subclass of [[GRADIENT_ARCHITECTURE]] allowing trained square matrices, repeated uses in either orientation, arbitrary public vector data and scalar feedback.

Let $A\in\mathcal A_{\rm gd}$ of [[CLASSES]] have a live square product in inference. Assume the following conditions.

* With two or more training steps the loss uses no maximum. A one-step loss may use arbitrary maxima.
* At every use of a **model square matrix** in inference, in either orientation, the input is
$$
                              c\,x\odot w,                          \tag{1}
$$
where $w$ has been computed before drawing a separate fresh standard normal vector $x$ for this use. On the real reference inputs require $1\le |w_i|\le 2$, for example by writing $w=1+\min(1,\max(0,v))$ for an arbitrary earlier vector $v$. The common scalar $c$ can vanish and can depend on $x$. The condition allows removal of a redundant scalar multiple in the real computation, including ordinary reassociation of products. All prescribed operands must be available by the time of the call.

Then $A$ is [[MECHANISTIC_TO_ORDER_K|mechanistic to every positive order]]. For zero training steps the result is advice-free. Fresh square matrices need no condition (1). The loss can use scalar operands, transposes and fresh square matrices. Inference can use maxima, reuse the $x$ vectors, and perform arbitrarily sharp selections in the ordinary wide grammar.

For example, at a fixed number of steps an inference input can use the clipped response of a previously trained matrix multiplied by a new noise vector. Every model matrix can receive many such inputs in a fixed program. No Gram matrix condition is needed on the training queries or on the fresh square products.

Write $n=N$, use $b$ as in [[WIDE_ARCHITECTURE]], $\widetilde O$ for fixed powers of $b$ times the displayed costs, and $\nu$ for $O_D(n^{-D})$ for every fixed $D$. We can use any fixed polynomial error exponent throughout by increasing the exponents as needed.

# PROOF

## Supplying training draws

By [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], $t_I=\Omega(n^2)$ for a live square product. The full unpruned training and inference templates have size $\widetilde O(n^2)$, with $O(n^2 b)$ random input bits by the specified quantile construction. If
$$
                              t_I\ge n^2 b/16,                      \tag{2}
$$
the training inputs with at least one training child can be sent as advice. Their number is at most $t_T$ by the edge count and at most $O(n^2b)=O(t_I)$ by (2). The remaining surviving training inputs already belong to the visible model.

Use the edge scan of [[TRAINING_CAN_BE_REMOVED_FROM_CONJECTURE_6]], sending each indicated input once in order of first appearance as an internal training edge tail, by a fixed number of NAND edges per bit. To decide when to send this list use the timeout of [[ADVICE_BUYS_SAMPLES]] on the printer for $A$. A timeout implies $t_I>t_T$, so the list can be sent whether (2) holds or not. On completion send it only if (2) holds. At $t_T=0$ no copies are needed. This is an explainer under [[EXPLAINER]].

When (2) holds the estimator can replay the templates with pruning and hence recognize the inputs, including any available at the model boundary. Fill in the missing random inputs independently. This restores the exact joint law of all training draws and the supplied visible model, since the newly sampled inputs had no path to any output. All unpruned and pruned template work costs $\widetilde O(n^2)$. The estimator can now use any coupling of these draws with independent continuous normals having the quantile accuracy of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. At zero steps, instead restore the independent Gaussian words conditionally on their visible bits by the model-bit construction of [[LOCAL_COMPUTATION|Lemma 4]], as in [[PERMUTATION_AVERAGED_QUERIES]]. This case uses no advice.

## Few surviving bits

Here is a way to handle failure of (2) without making assumptions about which individual bits survive pruning. In formal inference on model words each used model bit has a crossing edge. For each model square matrix some off-diagonal word therefore has fewer than $b/2$ used bits, for all large $n$. Fix all other words and fresh inputs on polynomial boxes. Vary that word over its valid grid in a polynomial interval $[-n^C,n^C]$ covering all values needed. The rounded output takes at most $2^{b/2}$ distinct values. By the instruction estimates in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]], the continuous real clipped function on this interval lies within $n^{O(1)}2^{-b}$ of that finite set. Indeed this holds at grid points by the rounding argument, which is uniform on arbitrary polynomial boxes, and between grid points by polynomial Lipschitz continuity. Use the same quantized values of the other inputs for both computations. The image of the interval is connected, so its diameter is at most $n^{O(1)}2^{-b/2}=\nu$ by summing lengths of these covering intervals. This estimate also holds with other inputs anywhere in the boxes by grid approximation. In the grid argument the other model variables and fresh draws can be set as arbitrary formal words in inference, as the paths from model bits are determined by the templates.

The real computation is invariant under simultaneous permutation of the vector coordinates, row coordinates, and both indices of all square matrices. Thus every off-diagonal entry of that same matrix can be varied at a cost $\nu$ in the output. Repeat for all off-diagonal entries of all model square matrices to replace them by zero. Start with the minimum-magnitude completion of model words in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], which preserves the rounded output and has polynomially bounded values. The resulting model products are diagonal actions. Simulate each fresh square matrix by the projection method of that result. Independent runs now cost $\widetilde O(n)$ each up to negligible error. Taking $n^{k+1}$ runs gives the required mean squared error at the stated budget. This finishes the small-$t_I$ branch.

## A padded reference training run

Suppose (2) holds. Couple all original inputs to independent continuous normals. Use the implemented learning rate as a real coefficient. For polynomial loss, the real gradient updates approximate the discrete ones to $\nu$ outside probability $\nu$ by the polynomial box and arithmetic estimates of [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] and [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]]. For a one-step loss with maxima we justify the same comparison below.

Every current real square parameter is its initial Gaussian matrix plus a sum of a bounded number of outer products. In reverse mode a call $y=\bar M v$ contributes $N^{-1/2}\delta_y v^\top$ to the derivative with respect to $M$, with factors swapped for a transposed use. Multiplying by the learning rate and adding over the fixed schedule proves the assertion by induction. Thus one can run training using a fixed list of queries to original square matrices or their transposes, plus these known outer products. This includes the backward multiplication by current matrices. All non-queried training randomness can be fixed in advance, including any independent data matrices that will never be needed in inference.

Use independent Gaussian padding to make all original square parameter matrices size $n+h$ for a fixed $h$ at least the total number of queries in training. At the $j$th query of the original Gaussian part, extend the actual input by $\epsilon e_j$, where
$$
                       \epsilon=2^{-\lfloor b^{3/4}\rfloor}.
$$
Observe the full response but use its first $n$ coordinates for the actual product with the original normalization. The new entry of the input is zero in every earlier query in its orientation, so every Gram remainder has length at least $\epsilon$. On the Gaussian box the extra term in each product is at most $b\epsilon$ before normalization. The fixed number of forward and backward operations incurs only a polynomial amplification by the preceding argument. Hence the perturbed run gives training and subsequent inference outputs agreeing up to $\nu$ in $L^2$ with the originals. The same perturbation can be used for fresh square matrices in inference, detailed below.

## Comparisons in a one-step loss

At initialization the weights and data are independent Gaussian coordinates. Freeze each maximum to its chosen argument. Every comparison difference is then a polynomial of bounded degree in these coordinates. Every nonzero coefficient has magnitude at least $n^{-C}$ uniformly over choices. Indeed, only fixed rationals, means and factors $n^{-1/2}$ occur before the update. After multiplication by a common integer of polynomial size each coefficient is $a+b'\sqrt n$ for polynomially bounded integers $a,b'$. This follows by induction using the fixed multiplication depth and polynomial lengths of sums. For nonsquare $n$ multiply by the conjugate and use the nonzero integral norm. For square $n$ the cleared coefficient is integral.

Fix a coordinate and condition on all the others. The line splits into only polynomially many intervals of constant choices. Each comparison layer subdivides every existing interval at the roots of polynomially many bounded-degree univariate polynomials, with no cut for an identity. There are only constantly many layers. For a realized difference polynomial $P$ and any formal partial derivative $Q$ of $P$ (including $P$ itself), further split at $\partial_j Q=\pm t$ along coordinate $j$. On pieces where $|\partial_jQ|\ge t>0$ the restriction is monotone and $|Q|\le s$ occupies length at most $2s/t$. Bounded Gaussian density gives
$$
 \Pr\{|Q|\le s,\ |\partial_j Q|\ge t\}\le n^{C'}s/t.
$$
This bound already accounts for branch choices along the line. For the degree bound $d$ use thresholds $t_r=n^{-C-(d-r)M}$ for $0\le r\le d$. Apply the bound with $s=t_r,t=t_{r+1}$ to all comparisons and derivative chains of length at most $d$. There are polynomially many, so for every fixed $D$ one can take $M$ large enough to exclude all these events outside probability $O(n^{-D})$. A top-degree monomial of a nonzero $P$ gives a constant derivative of magnitude at least $n^{-C}$. Following the chain backwards shows that every nonidentity gap exceeds $2\Delta$ outside probability $\nu$, where $\Delta=2^{-\lfloor b^{3/5}\rfloor}$ is smaller than any fixed inverse power.

At an identity the two frozen operands are equal as polynomials in the initial weights and data. Changing the decisions at any such ties leaves every forward polynomial unchanged by induction, hence leaves the aggregate gradient unchanged by differentiation. Intermediate reverse variables may change. Compare the discrete run to the exact run with the discrete decisions frozen. The forward perturbation is at most $n^{O(1)}2^{-b}$ on the Gaussian box by quantile coupling and the Lipschitz bound for maxima. Thus all nonidentity decisions agree, and the fixed-choice reverse pass has only polynomial error amplification.

In the padded real run and its numerical replay, choose the second operand whenever the absolute gap is at most $\Delta$. The padding perturbation $n^{O(1)}\epsilon$ and numerical errors $2^{-b+o(b)}$ are both $o(\Delta)$. Induction therefore gives the same masks in these two runs and in the unpadded reference with its prescribed ties. The padding estimate above now applies with frozen masks. The choice tests use only the responses already observed, so the Gaussian completion below uses the same transcript. This proof uses the independent weight coordinates before the first update. At later steps a polynomial identity after substitution need not imply equality of gradients in the current weights.

## Completing the unseen blocks

For each original padded Gaussian parameter matrix $M$, let $U$ be the span of training inputs in the forward orientation, and $V$ the analogous span for transpose queries. Write $P_U,P_V$ for the orthogonal projections, $Q_U=I-P_U$, $Q_V=I-P_V$. Use the entire real perturbed training query transcript, together with the other training draws and the resulting low-rank updates, as public information $\Theta$. Store only needed vectors and scalars for the later independent simulations. In particular
$$
        K=M P_U+P_V M Q_U
$$
is known through a fixed number of outer products from the queried answers and orthonormal bases. Conditional on $\Theta$, the unseen blocks $Q_V M Q_U$ have the law of these projections of independent standard Gaussian matrices. This follows by successive orthogonal Gaussian conditioning, since each next query is chosen from previous observations and initially independent data. More explicitly, in a new forward direction perpendicular to previous forward inputs, the component of the answer in the old opposite span is already known. Its orthogonal component is independent of the remaining matrix on the smaller pair of complements. Update that direction's span and repeat, swapping orientations when needed. This is the argument of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] on the padded matrices.

Draw a separate independent standard Gaussian matrix $H$ for each such parameter and put
$$
                     G=Q_V M Q_U+H-Q_V H Q_U .
$$
Given $\Theta$, these are independent full standard Gaussian matrices, since the two complementary matrix projections are orthogonal in Frobenius inner product. Their conditional law is constant, so they are independent of $\Theta$. Moreover
$$
                    M=K+Q_V G Q_U                                    \tag{3}
$$
exactly. Use (3) and the training outer products to represent each trained matrix in inference, appending zeros to its input and taking only the first $n$ response coordinates. This gives precisely (1) of [[DENSE_FEEDBACK_WITH_SITE_DATA]] with known parts, also for the transpose. A common scalar $c$ of (1) above may be multiplied after the call including in the known part. In the perturbed real program the factor $w$ obeys the required polylogarithmic bounds, by the stated bounds and the perturbation comparison.

Preparing this information to the required accuracy on the recovered training draws costs $\widetilde O(n^2)$ with uniform printing. For the Gram computations use the indicated inputs and full answers with the same linear combinations for orthogonalization. There are boundedly many operations with divisions by remainders of length at least $\epsilon$. Their total amplification is bounded by $n^{O(1)}\epsilon^{-O(1)}$ by induction, so input accuracy $O(2^{-b})$ on Gaussian coordinates suffices even for negligible error. All products of an arbitrary matrix with a rank-bounded projection can be formed by a bounded number of matrix-vector products or outer products. Compute the projections and $K$ and $G$ using those formulas, with guard bits. In the exact reference calculation the basis vectors have unit norm and their true responses are polynomially bounded by the matrix norm. Thus the public data needed in inference have polynomial magnitude bounds independent of the conditioning of the Gram computation. Use independent randomized rounding of the public data as described in [[DENSE_FEEDBACK_WITH_SITE_DATA]] before using any of its conditional site estimators.

## Fresh matrices in inference and the target

Fresh square matrices can be integrated in each run by the same independent-response simulation and Gram procedure as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. To ensure the integer transcript condition used in [[DENSE_FEEDBACK_WITH_SITE_DATA]], use the following variation specifically for fresh matrices in inference. Pad their inputs by $\epsilon_1 e_j$ with $\epsilon_1=2^{-\lceil B\log_2(n+1)\rceil}$ and $B$ a sufficiently large fixed constant. These calls use separate private response vectors independent of the independent simulation for the model matrices. They are ordinary site operations and scalar reductions with polynomial error amplification, since every Gram denominator is at least $\epsilon_1$ in the exact run. The boundedly many additional coordinates can be placed at added sites or treated as fresh scalar registers. General nondegeneracy of fresh inputs is unnecessary. At model calls, even after using fresh matrices, the new $x$ is independent of all preceding data used to construct $w$. Unused private normals for later fresh calls can always be sampled independently of it.

The program with these fresh matrices has the same conditional mean and variance as with actual padded fresh Gaussian matrices. Couple instead by keeping the upper left block from the original fresh normal inputs. By polynomial Lipschitz continuity of the original inference, the output difference has $L^2$ norm $O(n^{C_2}\epsilon_1)+\nu$ with $C_2$ independent of $B$. Choose $B$ before applying the cutoff theorem to get any prescribed transfer accuracy.

Let $\mathcal D$ include the original training bits, their continuous coupling and all training padding and completion draws. The mean conditional on $\mathcal D$ of the original output is exactly $\mu_N(W)$, because the full inference on the original model equals the pruned output and fresh draws are independent of $\mathcal D$. The conditional mean of the reference output is exactly $m_F(\Theta,G)$ by (3). Hence their squared $L^2$ distance is bounded by the squared error of the coupled outputs by Jensen. The expected conditional variances differ by at most a constant times the $L^2$ error by boundedness. At zero steps, the completion of pruned words gives the same argument up to its negligible coupling error. By [[REGULAR]] the resulting transfers meet the hypotheses of [[DENSE_FEEDBACK_WITH_SITE_DATA]] on choosing $B$ large enough. Its theorem finishes the proof for (2). Combining the branches gives the claimed pairs.

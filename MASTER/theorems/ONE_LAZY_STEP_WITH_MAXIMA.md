# STATEMENT

**Lemma 48.** Let $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES]] have one training step. For every integer $k\ge0$ there is a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. This covers arbitrary maxima in the scalar-free loss and inference, including both orientations of a reused model matrix. It allows $\eta N^{-\sigma}\to0$ at an arbitrary rate.

This proves the one-step case of Theorem 32 and a subclass of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. It also proves the dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] for one step with maxima.

# PROOF

## Inhomogeneous initial data

This extends [[EMPIRICAL_STABILITY]] to include any fixed list of deterministic initial vectors $v$ with
$$
                   \max_i |v_i|\le \operatorname{poly}(b),\qquad
                   n^{-1}\sum_i |v_i|^p\le C_p
$$
for each required fixed moment. Only finitely many such bounds need be supplied for a fixed program and fixed requested moments. Constants and exceptional probability bounds are uniform given these bounds. In particular they work conditionally on data independent of the Gaussian inputs. All three conclusions of that lemma still hold. The perturbations in its last conclusion may vary the deterministic scalars by $o(1)$ with the deterministic vectors held fixed.

Use the proof of [[EMPIRICAL_STABILITY]], replacing the arguments invoking permutation symmetry by the estimates below. Start with smooth local functions with derivatives bounded by the same growth polynomial. For vectors use Euclidean norm and for scalars scale absolute value by $\sqrt n$.

For a vector $v$ already computed and an earlier vector node $u$, let $J(v,u)$ be the $n$ by $n$ matrix propagating an additive change at the output of that node to $v$ by the chain rule with all earlier nodes and the Gaussian inputs unchanged. This is a sum over the directed paths of the corresponding matrix products of derivatives. Include the identity path if $v=u$. For a matrix multiplication node $u=Ma$ this notation does not perturb $M$ elsewhere. These Jacobians have operator norms bounded by $\operatorname{poly}(b)$ on the inductive good event of the proof, by the operator bounds there. They have crude $n^{O(1)}$ bounds in all fixed moments, by polynomial growth.

Suppose the next node is $Mv$ with $M$ a normalized square Gaussian matrix in the indicated orientation. Gaussian integration by parts gives
$$
 \mathbb E(Mv)_i
   =\frac1n\sum_{u=Ma}\mathbb E\,[a^\top J(v,u)e_i]
      +\frac1n\sum_{u=M^\top a}\mathbb E\,[a_i\,\operatorname{tr} J(v,u)] .
                                                                    \tag{1}
$$
Both sums run over earlier occurrences of this same matrix. Indeed differentiating with respect to $\sqrt n M_{ij}$ at an occurrence contributes $e_i a_j/\sqrt n$ or $e_j a_i/\sqrt n$ at that node, before propagation. Take coordinate $j$ and sum. This works also with intervening scalar reductions.

At the stage of proving maximum bounds, (1) is $\widetilde O(1)$ uniformly in $i$ by the preceding event and crude bounds off it. For site operations the same mean bound follows directly. The Lipschitz extension of a coordinate from the preceding event has a mean differing by $\nu$ from the original one. To see the crude polynomial moment bound for the extension, take a point on that event of input norm bounded by a polynomial, use the polynomial output bound there, and apply the Lipschitz estimate. Thus concentration for the extension, with a union bound over sites, proves the maximum bound at the next node. The operator-norm and scalar arguments are as before.

Next prove the constant moment bounds. In place of a uniform bound for every individual coordinate use the average
$$
                  n^{-1}\sum_i\mathbb E|v_i|^p=O_p(1)
$$
throughout. At the same time, for each of the internal matrices $J(v,u)$, bound the expected normalized sum of $p$th powers of singular values by a constant, as for the input Jacobians in [[EMPIRICAL_STABILITY]]. Indeed a path through a scalar has rank at most one and polylogarithmic operator norm on the good event. The remaining paths are products of normalized matrices and diagonal local derivatives. Use the singular-value product bound in that lemma and higher moments at earlier nodes. Sums over finitely many paths preserve the estimate. The argument for full input Jacobians, including the derivative at a direct occurrence of a Gaussian matrix, also works with the averaged coordinate bounds by Jensen.

For a matrix output the first terms of (1) are $\widetilde O(1/\sqrt n)$ by the operator bound. The absolute normalized trace in the other terms has all required moments bounded by constants, since it is bounded by the mean singular value. Hölder in expectation and averaging over $i$ therefore bound the average of $|\mathbb E(Mv)_i|^p$ by a constant. For local operations use polynomial growth. The average of the centered moments follows from Gaussian inequality (1) of [[EMPIRICAL_STABILITY]] and the full Jacobian bounds there. This proves the induction. The smoothing, concentration of empirical moments and perturbation arguments of the lemma now apply unchanged.

## One gradient step

Use $n=N$, $c_n=\eta n^{-\sigma}=o(1)$ with the implemented learning rate, and the conventions of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]]. The only new issues are the public empirical bounds for an initialization followed by comparison derivatives, and the transfer of real training to finite computation. We establish both.

#### Public empirical bounds

First work on the exact real Gaussian initialization. Apply [[INITIAL_REVERSE_PASS]]. Condition on the initial site inputs and on the retained training queries, using the compressed list of the lemma. We use this conditioning only to prove bounds. By Gaussian projection, every normalized initial square matrix has conditional form
$$
             \bar M Q_U^\perp+ Q_V^\perp\bar M Q_U
                  +Q_V\bar G Q_U,                              \tag{1}
$$
where $Q_U,Q_V$ project off its forward and transpose input spans, $Q_U^\perp=I-Q_U$ and likewise for $V$. The first two terms are known. The matrices $G$ are independent standard Gaussian matrices independent of the conditioning. The conditional statement uses the retained algorithm as a fixed adaptive list. One can define arbitrary rank-safe continuations at a stop and only use the estimates on the histories that did not stop. No conditioning on success of the coupling with the rounded run is needed. The conditions on the training coordinates and Gram matrices in the lemma are tests of the history itself.

On the good histories choose empirical orthonormal bases of the spans by the retained Gram–Schmidt operations. All projections and the two known operators in (1) then use fixed sums of terms $a b^\top/n$ where both vectors have bounded empirical moments and polylogarithmic maximum coordinates. This follows directly from the input and answer bounds, including the lower bounds on the pivots. A product with any one of these operators uses site products and empirical means.

By the rescaled reverse equations a trained vector or row is the original one minus $c_n$ times its rescaled adjoint, and a trained normalized matrix is (1) minus $c_n$ times a fixed sum of outer products $a b^\top/n$ with the same bounds on the factors. All these extra vectors are fixed under the conditioning and independent of the choice of $c_n$ since the loss is evaluated only at initialization. The initial site inputs, adjoints and matrix correction factors are thus admissible deterministic inputs to [[ONE_LAZY_STEP_WITH_MAXIMA#Inhomogeneous initial data|Inhomogeneous initial data]]. If needed, cap the degrees of freedom at bad histories by replacing the deterministic data there by zero. On the good histories this conditional description is the actual real program.

Apply that result with the independent matrices $\bar G$ to the entire public reference calculation (4)–(5) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]], including its fixed lower caps on private pivots. As in that proof, sitewise Gaussian integrations are tame operations. Changing $c_n$ to zero on the same conditioning and the same matrices changes every scalar by $o(1)$ and every needed vector by $o(1)$ in each required normalized empirical $L^p$. All maximum coordinates are $\widetilde O(1)$ and all required moments bounded. These assertions fail with probability $\nu$, by the uniform bounds given the good histories and the unconditional success probability of [[INITIAL_REVERSE_PASS]]. At $c_n=0$ the actual initial matrices and site inputs have their original joint law after averaging over the histories. The untrained reference comparison and the proof of positive private pivots in [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] therefore apply. This supplies the same public estimates at the actual rate.

#### Rounded training and estimation

Apply the third assertion of [[INITIAL_REVERSE_PASS]] to transfer from discrete training to the real parameters at cost $\nu$ in each coordinate. Its proof concerns the whole gradient, which suffices even if the recorded rank-one factors in the two runs differ. With no live square product in inference, the initialized tuples of model vectors and rows have a fixed positive empirical fraction in any prescribed fixed open box with failure probability $\nu$, using a smaller box and independent Gaussian draws. The real trained vectors have changed by $o(1)$ in normalized $L^2$ with maximum coordinates bounded by $\operatorname{poly}(b)$, by the training bounds. The same is true under rounding. These are exactly the hypotheses used for the training application in [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Terminal sums|Terminal sums]], which gives every order including zero. The scalar-only cases there also apply.

In the dense case use the advice for the initial training draws and the few-surviving-bits branch in [[TRAINING_AND_FRESH_FACTORS]]. That branch acts directly on trained words, so no additional condition on the loss is needed. In the branch with draws available use the full public padding construction of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]], making the following change. Run the complete real training list with the tie threshold of [[INITIAL_REVERSE_PASS]], using the same threshold to reconstruct the public transcript in finite precision. The padded queries use fresh extra coordinates as there. In the forward pass the threshold can be used to specify only the backward mask, while computing the true maximum. The padded and unpadded real runs have identical canonical masks and negligibly different parameters on the good event, and the reconstruction uses the identical masks as well. Use the real padded factors of the update in the conditional matrix description. This ensures the bounds for those factors and permits the original padding precision estimates. All subsequent public computations have polynomial error amplification with their fixed positive lower caps.

This second conditioning uses the full padded history and the public inference queries. It is separate from the conditioning in (1). Forward masks are measurable from the history and the backward queries they determine are adaptive linear queries, so the independent Gaussian completion (7) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] is valid. No mask formed from the discrete tie bits is included in this conditioning. Good data tests use only this public information as in that proof, invoking the coupling only to estimate failure probabilities and transfer the final output.

The private simulation (8)–(13) of that proof uses only the public bounds, fixed positive private pivots, sitewise centered reference directions and the stated completion. Thus it satisfies [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]] here as well. Its approximation and printing estimates are unaffected, since the threshold is a single additional comparison per mask. This proves the order assertion.

Finally the public empirical argument with independent fresh inputs can instead be applied to just the continuous inference program on the two models, using fresh matrices directly. Its vector outputs change by $o(1)$ in empirical $L^2$ outside probability $\nu$. On rounding the change remains $o(1)$ by the training transfer and the inference bounds in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]]. The formal zero alternative on initial inputs in [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]] is an identity for all parameter values. Otherwise a positive fraction of entries are bounded away from zero with probability tending to one, and this persists after the change. The trained parameter vectors themselves have the latter property by direct comparison with their draws. This gives the claimed dichotomy.

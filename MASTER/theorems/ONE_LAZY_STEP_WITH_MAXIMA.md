# STATEMENT

**Lemma 48.** Let $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES]] have one training step. For every integer $k\ge0$ there is a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. This covers arbitrary maxima in the scalar-free loss and inference, including both orientations of a reused model matrix. It allows $\eta N^{-\sigma}\to0$ at an arbitrary rate.

This proves the one-step case of Theorem 32 and a subclass of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. It also proves the dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] for one step with maxima.

# PROOF

## Proof

Use $n=N$, $c_n=\eta n^{-\sigma}=o(1)$ with the implemented learning rate, and the conventions of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]]. The only new issues are the public empirical bounds for an initialization followed by comparison derivatives, and the transfer of real training to finite computation. We establish both.

### Public empirical bounds

First work on the exact real Gaussian initialization. Apply [[INITIAL_REVERSE_PASS]]. Condition on the initial site inputs and on the retained training queries, using the compressed list of the lemma. We use this conditioning only to prove bounds. By Gaussian projection, every normalized initial square matrix has conditional form
$$
             \bar M Q_U^\perp+ Q_V^\perp\bar M Q_U
                  +Q_V\bar G Q_U,                              \tag{1}
$$
where $Q_U,Q_V$ project off its forward and transpose input spans, $Q_U^\perp=I-Q_U$ and likewise for $V$. The first two terms are known. The matrices $G$ are independent standard Gaussian matrices independent of the conditioning. The conditional statement uses the retained algorithm as a fixed adaptive list. One can define arbitrary rank-safe continuations at a stop and only use the estimates on the histories that did not stop. No conditioning on success of the coupling with the rounded run is needed. The conditions on the training coordinates and Gram matrices in the lemma are tests of the history itself.

On the good histories choose empirical orthonormal bases of the spans by the retained Gram–Schmidt operations. All projections and the two known operators in (1) then use fixed sums of terms $a b^\top/n$ where both vectors have bounded empirical moments and polylogarithmic maximum coordinates. This follows directly from the input and answer bounds, including the lower bounds on the pivots. A product with any one of these operators uses site products and empirical means.

By the rescaled reverse equations a trained vector or row is the original one minus $c_n$ times its rescaled adjoint, and a trained normalized matrix is (1) minus $c_n$ times a fixed sum of outer products $a b^\top/n$ with the same bounds on the factors. All these extra vectors are fixed under the conditioning and independent of the choice of $c_n$ since the loss is evaluated only at initialization. The initial site inputs, adjoints and matrix correction factors are thus admissible deterministic inputs to [[INHOMOGENEOUS_EMPIRICAL_BOUNDS]]. If needed, cap the degrees of freedom at bad histories by replacing the deterministic data there by zero. On the good histories this conditional description is the actual real program.

Apply that result with the independent matrices $\bar G$ to the entire public reference calculation (4)–(5) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]], including its fixed lower caps on private pivots. As in that proof, sitewise Gaussian integrations are tame operations. Changing $c_n$ to zero on the same conditioning and the same matrices changes every scalar by $o(1)$ and every needed vector by $o(1)$ in each required normalized empirical $L^p$. All maximum coordinates are $\widetilde O(1)$ and all required moments bounded. These assertions fail with probability $\nu$, by the uniform bounds given the good histories and the unconditional success probability of [[INITIAL_REVERSE_PASS]]. At $c_n=0$ the actual initial matrices and site inputs have their original joint law after averaging over the histories. The untrained reference comparison and the proof of positive private pivots in [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] therefore apply. This supplies the same public estimates at the actual rate.

### Rounded training and estimation

Apply the third assertion of [[INITIAL_REVERSE_PASS]] to transfer from discrete training to the real parameters at cost $\nu$ in each coordinate. Its proof concerns the whole gradient, which suffices even if the recorded rank-one factors in the two runs differ. With no live square product in inference, the initialized tuples of model vectors and rows have a fixed positive empirical fraction in any prescribed fixed open box with failure probability $\nu$, using a smaller box and independent Gaussian draws. The real trained vectors have changed by $o(1)$ in normalized $L^2$ with maximum coordinates bounded by $\operatorname{poly}(b)$, by the training bounds. The same is true under rounding. These are exactly the hypotheses used for the training application in [[SCALAR_FREE_TERMINAL_SUMS]], which gives every order including zero. The scalar-only cases there also apply.

In the dense case use the advice for the initial training draws and the few-surviving-bits branch in [[TRAINING_AND_FRESH_FACTORS]]. That branch acts directly on trained words, so no additional condition on the loss is needed. In the branch with draws available use the full public padding construction of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]], making the following change. Run the complete real training list with the tie threshold of [[INITIAL_REVERSE_PASS]], using the same threshold to reconstruct the public transcript in finite precision. The padded queries use fresh extra coordinates as there. In the forward pass the threshold can be used to specify only the backward mask, while computing the true maximum. The padded and unpadded real runs have identical canonical masks and negligibly different parameters on the good event, and the reconstruction uses the identical masks as well. Use the real padded factors of the update in the conditional matrix description. This ensures the bounds for those factors and permits the original padding precision estimates. All subsequent public computations have polynomial error amplification with their fixed positive lower caps.

This second conditioning uses the full padded history and the public inference queries. It is separate from the conditioning in (1). Forward masks are measurable from the history and the backward queries they determine are adaptive linear queries, so the independent Gaussian completion (7) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] is valid. No mask formed from the discrete tie bits is included in this conditioning. Good data tests use only this public information as in that proof, invoking the coupling only to estimate failure probabilities and transfer the final output.

The private simulation (8)–(13) of that proof uses only the public bounds, fixed positive private pivots, sitewise centered reference directions and the stated completion. Thus it satisfies [[LOCAL_REFERENCE_DIRECTIONS]] here as well. Its approximation and printing estimates are unaffected, since the threshold is a single additional comparison per mask. This proves the order assertion.

Finally the public empirical argument with independent fresh inputs can instead be applied to just the continuous inference program on the two models, using fresh matrices directly. Its vector outputs change by $o(1)$ in empirical $L^2$ outside probability $\nu$. On rounding the change remains $o(1)$ by the training transfer and the inference bounds in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]]. The formal zero alternative on initial inputs in [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]] is an identity for all parameter values. Otherwise a positive fraction of entries are bounded away from zero with probability tending to one, and this persists after the change. The trained parameter vectors themselves have the latter property by direct comparison with their draws. This gives the claimed dichotomy.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

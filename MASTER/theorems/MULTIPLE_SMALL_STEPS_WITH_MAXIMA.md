# STATEMENT

**Lemma 56.** Suppose $A\in\mathcal A^\circ_{\rm gd}$ with any fixed positive number of training steps and
$$
                |\eta|N^{-\sigma}=O(N^{-1/4-\epsilon})               \tag{1}
$$
for some $\epsilon>0$, using [[CLASSES]] for $\sigma$. Allow arbitrary maxima. For every integer $k\ge0$ there is a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The vector dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] holds too.

This gives a subclass of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] and of Theorem 32. We first prove the accuracy of the coupling through the discrete reverse passes. This part requires just the training assumptions. Throughout put $n=N$, choose $1/4<a<\min(1/2,1/4+\epsilon)$ and write $\delta=n^{-a}$. Use the implemented rate in the real calculation, so $|c_n|=|\eta|n^{-\sigma}\le\delta$ for large $n$. Use the $\nu$ and tilde conventions of [[PERTURBING_SEVERAL_REVERSE_PASSES]].

# PROOF

## Microscopic gaps during training

Use real Gaussian variables. We claim that with failure probability $\nu$, throughout training every nonzero candidate polynomial of the forward maximum tests, evaluated in the formal site coordinates of its own pass, has absolute value greater than
$$
                        t=2^{-\lfloor b^{3/5}\rfloor+2}.            \tag{2}
$$
Use the retained forward answers as in [[INITIAL_REVERSE_PASS]]. The difficulty in using just the single-pass density estimate is that the same initial matrix can be queried many times in training, on nearly identical inputs.

### Derivative of the training map

Take the good event of [[PERTURBING_SEVERAL_REVERSE_PASSES]] for the training passes and impose the Gaussian boxes and the constant operator norm bounds on the normalized initial square matrices. The updated normalized matrices still have bounded operator norms by their outer product bounds. At any fixed width, apart from a set of Lebesgue measure zero in the initial and data variables, each decision is constant on an open neighborhood and each calculation is given by a polynomial of bounded degree there. Indeed each fixed decision list gives polynomials of degree bounded independently of width by the fixed program and step count. Remove the zero sets of all nonzero candidate polynomials in the original variables, a finite list at that width. This observation alone gives no uniform separation in (2).

Use ordinary Euclidean norms on all coordinates including the entries of **unnormalized** matrices. For a step at a good point freeze the realized decisions, and differentiate the resulting polynomial updates with respect to the parameters entering that step. The operator norm of the derivative of any forward vector or row before the loss readout is $\widetilde O(1)$. Site multipliers have polylogarithmic maxima and the derivative contribution of varying a matrix acting on $x$ has norm at most $\|dM\|_{\rm F}\|x\|_2$, using empirical $L^2$ for $x$ because the product is normalized. The derivative through the other argument uses the bounded matrix operator norm.

For each rescaled vector or row adjoint the derivative norm is $\widetilde O(1+\sqrt n\delta)$. In a site product the changed forward multiplier can act against an adjoint of maximum $\widetilde O(1+\sqrt n\delta)$, and all other propagation uses polylogarithmically bounded multipliers, frozen masks or bounded operators. Varying a matrix acting on an adjoint again costs its empirical $L^2$ norm, which is bounded.
For a square matrix the rescaled gradient is a fixed sum of $uv^\top/\sqrt n$. The derivative bound follows by taking an ordinary derivative norm on one factor and empirical $L^2$ norm on the other. Thus the derivative of the step has form
$$
                      I+D,\qquad
        \|D\|_{\rm op}\le\widetilde O(\delta+\sqrt n\delta^2)=o(1).
$$
By composing the frozen steps with previous data held fixed we obtain an invertible derivative, with inverse norm at most two for large $n$. The argument uses only the polynomial branches near the given original point.

### A right inverse at a single site

Let $g$ denote the fixed-dimensional list of original site inputs and retained forward answers in the loss at a particular step and site $i$, stopping at the coordinates required for a particular test. As a function of the current parameters and current data, with the decisions frozen, its derivative has a right inverse of norm $\widetilde O(1)$. We give explicit variations.

Use individual unit variations for the original entries. For a retained answer write $x$ for its vector input, $h$ for the empirical unit remainder of $x$ against earlier retained inputs in this matrix and orientation **of the same pass**, and $Q$ for projection off the earlier opposite inputs of that pass. In the orientation of the query vary the unnormalized matrix by
$$
                            (Q e_i)h^\top/\sqrt n
$$
where $e_i$ is the coordinate unit vector. This has Frobenius norm at most one and gives zero changes to all preceding answers, by both orthogonalities and the skipped input identities. The latter identities can be used for this differentiation by working directly with the forward program in which skipped answers are linear combinations. It agrees as a function with the full forward program everywhere. Its frozen choices on the original open neighborhood compute the same functions of the original variables.
The change of the intended answer at the site is
$$
                  \|Qe_i\|^2\,n^{-1} h^\top x.
$$
The second factor is bounded below by the Gram estimate of [[PERTURBING_SEVERAL_REVERSE_PASSES]]. The first is $1-\widetilde O(1/n)$, since the same estimate and the maximum bounds give orthonormal columns for the opposite span with entries $\widetilde O(n^{-1/2})$. Thus the matrix on the designated variations is triangular with diagonal bounded below and other entries $\widetilde O(1)$ by the forward estimates. Inverting this fixed-size matrix proves the claim.

Composing with the preceding training derivative, using only the initial parameters and the current data for variations, gives the same right inverse bound for $g$ as a function of all the original independent Gaussian variables. Higher derivatives through any fixed order of its branch polynomial have the crude bound $n^{O(1)}$ on this event, by polynomial propagation along the fixed operations on polynomial boxes. This argument works even if earlier decisions as functions of the original variables have genuine ties.

### Slicing

Fix a nonconstant candidate polynomial $P$ of degree $d$ in the formal coordinates. There is a constant $C$ such that at every point under consideration some derivative of $P(g)$ of order between one and $d$ has norm at least $n^{-C}$. Indeed the chain rule in order $s$ gives the order-$s$ derivative of $P$ on the first derivatives of $g$, plus terms involving lower positive orders of $P$ and polynomially bounded derivatives of $g$. Evaluate on the right inverse applied to unit vectors. If all derivatives of $P(g)$ up to order $d$ have norm below $n^{-C}$, induction bounds each positive order of $P$ by $n^{-C+O(1)}$ at $g$, with constants independent of $C$. This contradicts the fixed nonzero order-$d$ tensor for large enough $C$.

After increasing $C$ we may use pure directional derivatives along a list of polynomially many fixed unit directions. Take a large entry of the tensor and polarize on sums with signs of at most $d$ coordinate vectors, normalizing the nonzero directions. There are only polynomially many entries, since the Gaussian input dimension is $O(n^2)$.

On any line parallel to any such direction the computation is polynomial on at most $n^{O(1)}$ intervals, up to endpoints. Indeed each successive stage of comparisons consists of polynomially many tests of bounded degree on each previous interval. Nonzero univariate polynomials split that interval at boundedly many points per test and identical ties use the specified choice. The number of stages is fixed, including in the reverse program and across steps. At interior points of open branches the resulting polynomials give the directional derivatives used above.

On each interval with polynomial $p$ for $P(g)$ and for each $1\le s\le d$, the portion
$$
                   |p|\le t,\qquad |p^{(s)}|\ge n^{-C}
$$
has length $O((n^Ct)^{1/s})$. For a constant polynomial it is empty. Otherwise factor over the complex numbers as in the tube proof of [[JOINT_INITIALIZATION_QUERIES]]. Away from roots, $|p^{(s)}/p|$ is at most a fixed constant times the inverse $s$th power of the distance to the closest root, since the degree is bounded. This proves the length bound. Condition on the perpendicular Gaussian coordinates, so the scalar along the line has bounded density. Summing the bounds over intervals, directions, orders, tests, steps and sites still gives $\nu$ by (2). Nonzero constant candidate polynomials are immediate. This proves the microscopic gap claim.

## Training transfer

Now each tie is an identity on an open cell in the formal forward coordinates of its own pass. The retained answer convention gives a continuous map to those coordinates from the current real parameters and data, by the forward identities on the full space. Hence tied branches agree in a neighborhood of the current parameters and data, even with **independent changes of those parameters**. Choosing branches arbitrarily at all such ties there gives the same local loss and therefore the same aggregate gradient, by the argument of [[INITIAL_REVERSE_PASS]].

Use the Gaussian quantile coupling and reverse arithmetic argument of that lemma at each step. If the preceding parameters agree to $2^{-b+o(b)}$ per coordinate, the forward arithmetic at this step agrees to the same scale, so every nonzero gap decision agrees. Freeze all the discrete choices at ties. The aggregate gradient in exact arithmetic on the real arguments is unchanged, and errors in the frozen arithmetic amplify by only $n^{O(1)}$. This gives the induction for the updated parameters. For the padded public run of [[TRAINING_AND_FRESH_FACTORS]] use the full list of calls and declare a tie for backward purposes at gap of absolute size at most $2^{-\lfloor b^{3/5}\rfloor}$. The perturbations of size $2^{-\lfloor b^{3/4}\rfloor}$ in the calls incur only polynomial amplification, so these choices agree with the original canonical choices throughout, including in the guarded numerical reconstruction. As in [[ONE_LAZY_STEP_WITH_MAXIMA]] the choice for backward use can be recorded separately from the forward maximum.

This proves accuracy $\nu$ in every coordinate with failure probability $\nu$. The padded run with these masks uses the same bounds as the real canonical run up to negligible errors, including on the factors of its square updates. In particular the empirical $L^2$ bounds for the latter are by constants.

## Estimation

The no-live-square case follows from [[SCALAR_FREE_TERMINAL_SUMS]] as in [[ONE_LAZY_STEP_WITH_MAXIMA]]. Indeed the trained vectors and rows differ by $o(1)$ in empirical $L^2$ from initialization and have polylogarithmic maxima by [[PERTURBING_SEVERAL_REVERSE_PASSES]] and the transfer. For any required open box of the initialization variables a fixed positive fraction of sites in a strictly smaller box persist in the given box, outside probability $\nu$.

For a live square use the advice and few-surviving-bits arguments of [[TRAINING_AND_FRESH_FACTORS]]. In the branch with the training draws available, use the padded public run just proved valid, including the public inference calculation. All private pivot and empirical requirements for the latter are given by [[PERTURBING_SEVERAL_REVERSE_PASSES]] and persist under the padding by the positive caps. Apply the proof of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] from its public Gaussian conditioning onward with the tie convention just specified. Here are the checks for this application.

* All training queries are adaptive linear queries of the initial padded Gaussians with the rank corrections supplied by previously observed data. The declared mask choices use public data only. Thus (7) there applies with the entire padded history, including (4).
* The bounded Euclidean norms for the low-rank factors of $B$ in (8) there require only the constant empirical $L^2$ bounds for the training outer products. Individual coordinates of the **adjoints** need no polylogarithmic bound. All site data used in the private reference fields have polylogarithmic bounds by the last assertion of [[PERTURBING_SEVERAL_REVERSE_PASSES]].
* The proof of (9)–(13) there uses just these estimates and the formal query identities. The public numerical preparation adds a fixed number of threshold comparisons per site per step with the preceding accuracy guarantees. Neither the completed Gaussian matrices nor private variables enter those choices.

It follows by [[LOCAL_REFERENCE_DIRECTIONS]] with the same printing, transfer and small-budget arguments that every indicated order holds.

For the vector dichotomy use instead ordinary inference with the same fresh draws at the initial and trained parameters. Their vector quantities differ by $o(1)$ in empirical $L^2$ outside probability $\nu$ by the first assertion of [[PERTURBING_SEVERAL_REVERSE_PASSES]] and the Gaussian coupling and polynomial-box error bounds. The initial alternative of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]] thus persists if a positive fraction is bounded away from zero. The vanishing alternative is an identity at all parameter values. The vector parameters themselves have the positive-fraction property by the comparison to their draws. This proves the theorem.

**Additional application.** With the training assumptions alone and inference instead satisfying (1) of [[TRAINING_AND_FRESH_FACTORS]], every positive order holds under that theorem's other hypotheses, dropping the exclusion of maxima in the loss. Its only use of that exclusion is to transfer training and to prepare the padded public history. Both hold by the transfer above. This application also holds for one scalar-free training step at any polynomially bounded implemented rate by [[INITIAL_REVERSE_PASS]].

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

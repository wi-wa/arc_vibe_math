# STATEMENT

**Lemma 56.** Suppose $A\in\mathcal A^\circ_{\rm gd}$ with any fixed positive number of training steps and
$$
                |\eta|N^{-\sigma}=O(N^{-1/4-\epsilon})               \tag{1}
$$
for some $\epsilon>0$, using [[CLASSES]] for $\sigma$. Allow arbitrary maxima. For every integer $k\ge0$ there is a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The vector dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] holds too.

This gives a subclass of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] and of Theorem 32. We first prove the accuracy of the coupling through the discrete reverse passes. This part requires just the training assumptions. Throughout put $n=N$, choose $1/4<a<\min(1/2,1/4+\epsilon)$ and write $\delta=n^{-a}$. Use the implemented rate in the real calculation, so $|c_n|=|\eta|n^{-\sigma}\le\delta$ for large $n$. Use the $\nu$ and tilde conventions of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]].

# PROOF

## Perturbing reverse passes

Use the scalar-free programs of [[CLASSES]], allowing maxima anywhere, with an arbitrary fixed number of training steps. Let $n=N$, $c_n=\eta n^{-\sigma}$ at the implemented rate, and suppose
$$
                  |c_n|\le \delta=n^{-a},\qquad 1/4<a<1/2.          \tag{1}
$$
Use $\nu$ and $\widetilde O$ as in [[JOINT_INITIALIZATION_QUERIES]]. Write $\|\cdot\|_p$ for the empirical $L^p$ norm with the factor $1/n$ in the average. Use the real Gaussian draws and exact arithmetic. Use the canonical maximum choices of [[GRADIENT_ARCHITECTURE]] and the rescaling of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]].

Except on probability $\nu$ all the following bounds hold.

* In each training pass the forward vector and row quantities and retained answers differ from the same pass run at initialization by $\widetilde O(\delta)$ in empirical $L^2$ and have maximum coordinates $\widetilde O(1)$. The fractions of changed decisions at each maximum are $\widetilde O(\delta)$. The empirical Gram matrices of the retained forward inputs within each orientation of each matrix in this pass have eigenvalues bounded away from zero. The forward vector comparison and maximum bounds also apply to ordinary inference.
* The rescaled vector and row adjoints differ from the corresponding quantities at initialization by $\widetilde O(\sqrt\delta)$ in empirical $L^2$ and have maximum coordinates $\widetilde O(1+\sqrt n\delta)$. Each rescaled square update uses outer products of vectors with bounded empirical $L^2$.
* The public calculation (4)–(5) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] has its required bounds. In particular the retained private pivots are bounded away from zero with slack above the caps, every public site variable has polylogarithmic maximum coordinates and bounded empirical moments to every fixed required order, and its scalar coefficients differ from the untrained population values by $\widetilde O(\delta)$.

### Two bounds stable under products

Use the baseline history in [[JOINT_INITIALIZATION_QUERIES]], including all the indicated programs. On its good event use the known vectors of the programs, constants, their site functions specified below, and the corresponding diagonal matrices. Each has maximum coordinates $\widetilde O(1)$. Write $K$ for any product of these diagonal matrices and the initial normalized square matrices including data and fresh ones in either orientation. Include the empty product. All lists of functions and all product lengths can be taken fixed in advance. In bounds with further products on the left one can start with a length bound larger than the total program length and reduce it by one per added factor.

Call a vector $v$ regular here if it is a sum of boundedly many $Kw$ with $w$ known, allowing arbitrary $\widetilde O(1)$ scalar multipliers. Thus $Kv$ has maximum entries $\widetilde O(1)$. Consider two kinds of errors.

1. A forward error has the form
$$
                 r=\delta v+e,\quad v\text{ regular},\qquad
        \|e\|_2\le\widetilde O(\delta^{3/2}),\quad
              \|Ke\|_\infty\le\widetilde O(1) \quad\text{for all }K.
                                                                    \tag{2}
$$
2. An adjoint error $d$ satisfies
$$
        \|d\|_2\le\widetilde O(\sqrt\delta),\quad
          \|Kd\|_\infty\le\widetilde O(1+\sqrt n\delta)
                            \quad\text{for all }K.                  \tag{3}
$$

Both classes are preserved by any fixed number of sums, multiplication by $\widetilde O(1)$ scalars, and left application of the products, using their operator norm bounds. A forward error is an adjoint error. Multiplying an adjoint error by $\delta$ gives a forward error with $v=0$, since $\sqrt n\delta^2\le1$.

There are useful sufficient conditions requiring only ordinary norms. By the entry bounds for $K$ in [[JOINT_INITIALIZATION_QUERIES]],
$$
         \|Kx\|_\infty\le
                  \widetilde O(\|x\|_\infty+\sqrt n\|x\|_1).
$$
Thus for the $e$ term of (2) with the required $L^2$ bound, it is enough to have $\|e\|_\infty\le\widetilde O(1)$ and $\|e\|_1\le\widetilde O(\delta^2)$. For (3) with the required $L^2$ bound, it is enough to have $\|d\|_\infty\le\widetilde O(1+\sqrt n\delta)$ and $\|d\|_1\le\widetilde O(\delta)$.

Every forward error has maximum coordinates $\widetilde O(1)$ and empirical $L^2$ norm $\widetilde O(\delta)$. Except on a fraction $\widetilde O(\delta)$ of sites it has size $\widetilde O(\delta)$ by (2) and Chebyshev applied to $e$. On **any** set of that mass the $L^2$ norm of the error times the indicator is $\widetilde O(\delta^{3/2})$, by (2). These observations also hold on the joint space of sites and independent private $z$ if the error is simply extended constantly to $z$.

### Training and ordinary inference

We show that all forward errors satisfy (2) and all adjoint errors satisfy (3). At each step use the corresponding baseline pass. At initialization the errors vanish. In a sum of forward fields the bounds are immediate. In a site product use the two first-order terms with known baseline diagonals. The remaining product $r_1r_2$ has $L^1$ norm $\widetilde O(\delta^2)$ by Cauchy–Schwarz, and maximum $\widetilde O(1)$.
Its $L^2$ norm is $\widetilde O(\delta^{3/2})$ by splitting off the set where the first error exceeds $\delta$ times a sufficiently large power of $b$, and using the second error's restricted bound there. This gives a valid $e$ term by the sufficient conditions.

Use the formal retained forward coordinates in **this pass alone**. Skipped forward queries are identities on the whole space by continuity, so this convention is exact at the current parameters too. At a maximum, the preceding formal coordinates have already been compared. All their changes are $\widetilde O(\delta)$ outside a fraction $\widetilde O(\delta)$ of the sites. By the tube bound in [[JOINT_INITIALIZATION_QUERIES]] applied with a sufficiently large power of $b$ in the radius, outside a further fraction of this order the segment joining the formal coordinates avoids all the nonzero candidate test boundaries so far. Thus the choices are unchanged there, including at identically zero tests. Take the linear combination of the two errors given by the baseline mask. The extra error has support on the exceptional fraction and size bounded by twice the sum of the two absolute errors by the Lipschitz bound for maximum. Its $L^2$ norm is $\widetilde O(\delta^{3/2})$ by restriction and hence its $L^1$ norm is $\widetilde O(\delta^2)$. Its maximum is polylogarithmic. This is another valid $e$ term.

The reverse pass starts with zero, ones or forward fields as rescaled adjoints. In the reverse rules the site multipliers are forward fields or maximum masks. The part using a baseline multiplier acts by a known diagonal. Suppose the current adjoint $u$ is its baseline plus an adjoint error. It has $L^2$ norm $O(1)$, maximum $\widetilde O(1+\sqrt n\delta)$ and restricted $L^2$ norm $\widetilde O(\sqrt\delta)$ on every set of mass $\widetilde O(\delta)$. The last claim follows by bounding the baseline by its maximum and the change by (3).
Multiplying $u$ by a mask change therefore gives $L^2$ norm $\widetilde O(\sqrt\delta)$ and $L^1$ norm $\widetilde O(\delta)$. Multiplying $u$ by a forward error gives the same two bounds, using the exceptional-set split for $L^2$ and Cauchy–Schwarz for $L^1$. Both have maximum $\widetilde O(1+\sqrt n\delta)$, so they satisfy (3).

Vector and row updates subtract $c_n$ times rescaled adjoints. They give forward errors by (1)–(3) and regularity of the baseline adjoints. At a matrix call in either pass the initial part preserves the appropriate error class. Each correction of the matrix acts by
$$
                   x\ \longmapsto\ -c_n a_1\, n^{-1}a_2^\top x,
$$
with $a_1,a_2$ a previous forward field and rescaled adjoint in some order. This is the update formula of [[GRADIENT_ARCHITECTURE]]. The scalar inner product is bounded by the $L^2$ estimates. Both $\delta a_j$ satisfy (2) by their baseline representations and error bounds. The full correction thus satisfies (2), which also suffices for (3). This completes the simultaneous induction. The retained forward Gram matrices inherit their bounds by the $L^2$ comparison and the baseline lemma. The very same forward induction works for ordinary inference with its fresh draws.

### Public reference calculation

Use the untrained public program of [[JOINT_INITIALIZATION_QUERIES]]. For the baseline take the untrained population formulas evaluated on its actual $c_i$ and reference private normals $z$, keeping the population scalar coefficients fixed. In particular (4) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] is exact for these fields using the initial matrices, by the public basis identities there. Every baseline empirical scalar reduction integrating over $z$ agrees with the corresponding population value to $\widetilde O(n^{-1/2})$ by the public coupling and the exponential bound for the fixed list of integrated tests. This error fits in $\widetilde O(\delta)$.

Inductively compare the public calculation with the baseline, claiming (2) for the public vectors and $\widetilde O(\delta)$ error for the scalars. A scalar difference broadcast to a vector satisfies (2). Scalar averages follow by the empirical $L^2$ bound including the baseline discrepancy just discussed. The fixed scalar operations are locally Lipschitz with fixed bounds at the population arguments, including the positive private pivots and their caps. At a public matrix call apply the preceding correction proof. It remains to justify the vector bound at a Gaussian integration.

At a site write the integrand as a function of the current public arguments and of $z$, expanding all needed local field formulas. Here the arguments include the public vectors at the site, the matrix answers available so far and the scalar coefficients. The formulas consist of the original raw forward operations, linear combinations for the input and answer expansions, products and smooth scalar operations on denominators bounded away from zero. All site maxima are the forward tests of the formal inference program. Work first with $|z|_\infty\le b$. The integrand and all its fixed-branch first and second derivatives are $\widetilde O(1)$ there. The absolute change in the integrand and in all the formal raw coordinates used is bounded by an envelope
$$
                     L_i=\operatorname{poly}(b)
                    \left(\delta+\sum_j |e_{j,i}|\right)
$$
using (2) for the public arguments, by Lipschitz continuity. Its $L^2$ norm is $\widetilde O(\delta)$, with the same exceptional and restricted bounds as for a forward error. Its maximum is $\widetilde O(1)$. The tails in $z$ contribute $\nu$ uniformly in $i$ to the integrals, by polynomial growth and the polylogarithmic bounds on public parameters.

Outside joint mass $\widetilde O(\delta)$ under the uniform site and Gaussian $z$ law, the maximum choices are unchanged by the formal-coordinate tube assertion in [[JOINT_INITIALIZATION_QUERIES]] and the exceptional bound for $L_i$. This uses the same candidate tests as in the ordinary forward argument, applied to the retained formal inference coordinates.
Take the linear term in the public arguments using the baseline choices. Its Gaussian integral is a sum of known diagonals times argument errors, since the integrated coefficients at the baseline are functions of the known $c_i$ and the population constants. These are among the fixed known vectors allowed in the first part. On the unchanged portion the Taylor remainder is at most $\operatorname{poly}(b)L_i^2$, by evaluating both endpoints with the same fixed formula. On the exceptional portion it is at most $\operatorname{poly}(b)L_i$. The joint $L^1$ and $L^2$ norms of this remainder are $\widetilde O(\delta^2)$ and $\widetilde O(\delta^{3/2})$ respectively by the same product and restriction estimates. Integrating over $z$ preserves those bounds by Jensen, and leaves polylogarithmic maximum coordinates. The integrated remainder thus satisfies (2). This argument uses no differentiation across the maximum boundaries.

The induction proves the asserted scalar and vector comparisons. The inverse-power $L^2$ errors and polylogarithmic maxima give bounded empirical moments at every fixed needed order by comparison with the baseline. The proof also applies to moments on the joint site and $z$ law by the local envelopes and Gaussian tail bounds. This proves the lemma.

## Combining the steps

### Microscopic gaps during training

Use real Gaussian variables. We claim that with failure probability $\nu$, throughout training every nonzero candidate polynomial of the forward maximum tests, evaluated in the formal site coordinates of its own pass, has absolute value greater than
$$
                        t=2^{-\lfloor b^{3/5}\rfloor+2}.            \tag{2}
$$
Use the retained forward answers as in [[INITIAL_REVERSE_PASS]]. The difficulty in using just the single-pass density estimate is that the same initial matrix can be queried many times in training, on nearly identical inputs.

#### Derivative of the training map

Take the good event of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]] for the training passes and impose the Gaussian boxes and the constant operator norm bounds on the normalized initial square matrices. The updated normalized matrices still have bounded operator norms by their outer product bounds. At any fixed width, apart from a set of Lebesgue measure zero in the initial and data variables, each decision is constant on an open neighborhood and each calculation is given by a polynomial of bounded degree there. Indeed each fixed decision list gives polynomials of degree bounded independently of width by the fixed program and step count. Remove the zero sets of all nonzero candidate polynomials in the original variables, a finite list at that width. This observation alone gives no uniform separation in (2).

Use ordinary Euclidean norms on all coordinates including the entries of **unnormalized** matrices. For a step at a good point freeze the realized decisions, and differentiate the resulting polynomial updates with respect to the parameters entering that step. The operator norm of the derivative of any forward vector or row before the loss readout is $\widetilde O(1)$. Site multipliers have polylogarithmic maxima and the derivative contribution of varying a matrix acting on $x$ has norm at most $\|dM\|_{\rm F}\|x\|_2$, using empirical $L^2$ for $x$ because the product is normalized. The derivative through the other argument uses the bounded matrix operator norm.

For each rescaled vector or row adjoint the derivative norm is $\widetilde O(1+\sqrt n\delta)$. In a site product the changed forward multiplier can act against an adjoint of maximum $\widetilde O(1+\sqrt n\delta)$, and all other propagation uses polylogarithmically bounded multipliers, frozen masks or bounded operators. Varying a matrix acting on an adjoint again costs its empirical $L^2$ norm, which is bounded.
For a square matrix the rescaled gradient is a fixed sum of $uv^\top/\sqrt n$. The derivative bound follows by taking an ordinary derivative norm on one factor and empirical $L^2$ norm on the other. Thus the derivative of the step has form
$$
                      I+D,\qquad
        \|D\|_{\rm op}\le\widetilde O(\delta+\sqrt n\delta^2)=o(1).
$$
By composing the frozen steps with previous data held fixed we obtain an invertible derivative, with inverse norm at most two for large $n$. The argument uses only the polynomial branches near the given original point.

#### A right inverse at a single site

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
The second factor is bounded below by the Gram estimate of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]]. The first is $1-\widetilde O(1/n)$, since the same estimate and the maximum bounds give orthonormal columns for the opposite span with entries $\widetilde O(n^{-1/2})$. Thus the matrix on the designated variations is triangular with diagonal bounded below and other entries $\widetilde O(1)$ by the forward estimates. Inverting this fixed-size matrix proves the claim.

Composing with the preceding training derivative, using only the initial parameters and the current data for variations, gives the same right inverse bound for $g$ as a function of all the original independent Gaussian variables. Higher derivatives through any fixed order of its branch polynomial have the crude bound $n^{O(1)}$ on this event, by polynomial propagation along the fixed operations on polynomial boxes. This argument works even if earlier decisions as functions of the original variables have genuine ties.

#### Slicing

Fix a nonconstant candidate polynomial $P$ of degree $d$ in the formal coordinates. There is a constant $C$ such that at every point under consideration some derivative of $P(g)$ of order between one and $d$ has norm at least $n^{-C}$. Indeed the chain rule in order $s$ gives the order-$s$ derivative of $P$ on the first derivatives of $g$, plus terms involving lower positive orders of $P$ and polynomially bounded derivatives of $g$. Evaluate on the right inverse applied to unit vectors. If all derivatives of $P(g)$ up to order $d$ have norm below $n^{-C}$, induction bounds each positive order of $P$ by $n^{-C+O(1)}$ at $g$, with constants independent of $C$. This contradicts the fixed nonzero order-$d$ tensor for large enough $C$.

After increasing $C$ we may use pure directional derivatives along a list of polynomially many fixed unit directions. Take a large entry of the tensor and polarize on sums with signs of at most $d$ coordinate vectors, normalizing the nonzero directions. There are only polynomially many entries, since the Gaussian input dimension is $O(n^2)$.

On any line parallel to any such direction the computation is polynomial on at most $n^{O(1)}$ intervals, up to endpoints. Indeed each successive stage of comparisons consists of polynomially many tests of bounded degree on each previous interval. Nonzero univariate polynomials split that interval at boundedly many points per test and identical ties use the specified choice. The number of stages is fixed, including in the reverse program and across steps. At interior points of open branches the resulting polynomials give the directional derivatives used above.

On each interval with polynomial $p$ for $P(g)$ and for each $1\le s\le d$, the portion
$$
                   |p|\le t,\qquad |p^{(s)}|\ge n^{-C}
$$
has length $O((n^Ct)^{1/s})$. For a constant polynomial it is empty. Otherwise factor over the complex numbers as in the tube proof of [[JOINT_INITIALIZATION_QUERIES]]. Away from roots, $|p^{(s)}/p|$ is at most a fixed constant times the inverse $s$th power of the distance to the closest root, since the degree is bounded. This proves the length bound. Condition on the perpendicular Gaussian coordinates, so the scalar along the line has bounded density. Summing the bounds over intervals, directions, orders, tests, steps and sites still gives $\nu$ by (2). Nonzero constant candidate polynomials are immediate. This proves the microscopic gap claim.

### Training transfer

Now each tie is an identity on an open cell in the formal forward coordinates of its own pass. The retained answer convention gives a continuous map to those coordinates from the current real parameters and data, by the forward identities on the full space. Hence tied branches agree in a neighborhood of the current parameters and data, even with **independent changes of those parameters**. Choosing branches arbitrarily at all such ties there gives the same local loss and therefore the same aggregate gradient, by the argument of [[INITIAL_REVERSE_PASS]].

Use the Gaussian quantile coupling and reverse arithmetic argument of that lemma at each step. If the preceding parameters agree to $2^{-b+o(b)}$ per coordinate, the forward arithmetic at this step agrees to the same scale, so every nonzero gap decision agrees. Freeze all the discrete choices at ties. The aggregate gradient in exact arithmetic on the real arguments is unchanged, and errors in the frozen arithmetic amplify by only $n^{O(1)}$. This gives the induction for the updated parameters. For the padded public run of [[TRAINING_AND_FRESH_FACTORS]] use the full list of calls and declare a tie for backward purposes at gap of absolute size at most $2^{-\lfloor b^{3/5}\rfloor}$. The perturbations of size $2^{-\lfloor b^{3/4}\rfloor}$ in the calls incur only polynomial amplification, so these choices agree with the original canonical choices throughout, including in the guarded numerical reconstruction. As in [[ONE_LAZY_STEP_WITH_MAXIMA]] the choice for backward use can be recorded separately from the forward maximum.

This proves accuracy $\nu$ in every coordinate with failure probability $\nu$. The padded run with these masks uses the same bounds as the real canonical run up to negligible errors, including on the factors of its square updates. In particular the empirical $L^2$ bounds for the latter are by constants.

### Estimation

The no-live-square case follows from [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Terminal sums|Terminal sums]] as in [[ONE_LAZY_STEP_WITH_MAXIMA]]. Indeed the trained vectors and rows differ by $o(1)$ in empirical $L^2$ from initialization and have polylogarithmic maxima by [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]] and the transfer. For any required open box of the initialization variables a fixed positive fraction of sites in a strictly smaller box persist in the given box, outside probability $\nu$.

For a live square use the advice and few-surviving-bits arguments of [[TRAINING_AND_FRESH_FACTORS]]. In the branch with the training draws available, use the padded public run just proved valid, including the public inference calculation. All private pivot and empirical requirements for the latter are given by [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]] and persist under the padding by the positive caps. Apply the proof of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] from its public Gaussian conditioning onward with the tie convention just specified. Here are the checks for this application.

* All training queries are adaptive linear queries of the initial padded Gaussians with the rank corrections supplied by previously observed data. The declared mask choices use public data only. Thus (7) there applies with the entire padded history, including (4).
* The bounded Euclidean norms for the low-rank factors of $B$ in (8) there require only the constant empirical $L^2$ bounds for the training outer products. Individual coordinates of the **adjoints** need no polylogarithmic bound. All site data used in the private reference fields have polylogarithmic bounds by the last assertion of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]].
* The proof of (9)–(13) there uses just these estimates and the formal query identities. The public numerical preparation adds a fixed number of threshold comparisons per site per step with the preceding accuracy guarantees. Neither the completed Gaussian matrices nor private variables enter those choices.

It follows by [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]] with the same printing, transfer and small-budget arguments that every indicated order holds.

For the vector dichotomy use instead ordinary inference with the same fresh draws at the initial and trained parameters. Their vector quantities differ by $o(1)$ in empirical $L^2$ outside probability $\nu$ by the first assertion of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]] and the Gaussian coupling and polynomial-box error bounds. The initial alternative of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]] thus persists if a positive fraction is bounded away from zero. The vanishing alternative is an identity at all parameter values. The vector parameters themselves have the positive-fraction property by the comparison to their draws. This proves the theorem.

**Additional application.** With the training assumptions alone and inference instead satisfying (1) of [[TRAINING_AND_FRESH_FACTORS]], every positive order holds under that theorem's other hypotheses, dropping the exclusion of maxima in the loss. Its only use of that exclusion is to transfer training and to prepare the padded public history. Both hold by the transfer above. This application also holds for one scalar-free training step at any polynomially bounded implemented rate by [[INITIAL_REVERSE_PASS]].

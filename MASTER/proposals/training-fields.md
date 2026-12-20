# Gaussian fields across training steps

[Master](../../MASTER.md) · **Proposed proof**

The final section treats the lower bound for the joint input Gram matrix. The first three construct the space and the coordinates used to state it.

1. [A norm-two site model for Gaussian tensor programs](#hilbert-site-operator)
2. [A variational reduction for scalar-free loss evaluation](#variational-reduction)
3. [Uniform site fields and first variations at slowly vanishing rates](#lazy-gaussian-fields)
4. [Polynomial lower bounds for joint population training Grams](#lazy-transversality)

Section and equation numbers are local to each argument.

<a id="hilbert-site-operator"></a>

## A norm-two site model for Gaussian tensor programs

### Scope

Use one empirical site, real scalar fields, and normalized matrix entries of variance $1/n$. The ordinary transpose correction in [Tensor Programs III](../../resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md), Box 1 and Remark 2.12, is an adjoint of a Gaussian isometry. Realizing all programs on **one** probability space lets us use a bounded linear operator on arbitrary differences, including divided differences in the learning rate. It also gives a simultaneous notion of support of the Gaussian data in several passes. We give all details needed for these uses. Finite-width approximation is a separate step. There is no assertion that a normalized finite matrix has norm exactly two.

Let $o$ run over a countable family of orientations, with a fixed-point-free involution $o\mapsto\bar o$ exchanging the two orientations of each matrix name. Start with a countably generated probability space for the local seeds, which may include independent standard normal variables. Write $\mathcal F_0$ for the initial sigma-field. At each level $j\ge0$ form
$$
   E_j=L^2(\mathcal F_j)\ominus L^2(\mathcal F_{j-1}),
$$
using the zero subspace for the subtracted space at $j=0$. For each orientation add an independent isonormal Gaussian process $A_{o,j}$ on $E_j$, independent of $\mathcal F_j$ and the other newly added processes. Thus it is a linear map of real Hilbert spaces taking an orthonormal basis to independent standard normals. These spaces are separable, so a countable product suffices. Let $\mathcal F_{j+1}$ include all these variables and the past, with no other new variables. Write $\mathcal H=L^2(\bigvee_j\mathcal F_j)$, using the uncentered inner product $\langle f,g\rangle=\mathbb E fg$. The increasing union of the level spaces is dense by approximation on cylinder events. On the resulting orthogonal sum define
$$
              A_o=\bigoplus_j A_{o,j},\qquad
              W_o=A_o+A_{\bar o}^*.                               \tag{1}
$$
Here the direct sum uses orthogonal images in $\mathcal H$. Each $A_o$ is an isometry, with centered jointly Gaussian values, independent across orientations and independent of the initial seeds. This independence concerns the family of values on deterministic *elements of* $\mathcal H$, which can themselves be complicated random variables. For instance the value $A_o x$ for a fixed $x\in\mathcal H$ is part of this Gaussian family even when $x$ is a function of earlier Gaussian responses. We have
$$
                  W_o^*=W_{\bar o},\qquad \|W_o\|\le2 .             \tag{2}
$$

### Exact chronological formulas

A program forms site functions by measurable local operations with finite moments, by scalar expectations, and by $W_o$ in any fixed chronological order. For a query $i$ write $x_i$ for its input and $g_i=A_{o_i}x_i$ for its Gaussian part, called a hat. All inputs are fixed elements of $\mathcal H$, determined by the program including any population parameters. Finite lists may be concatenated, and expectations used in the program are deterministic scalars.

**Local proposition 1.** In any such schedule, all outputs through a given query are measurable in the seeds and hats through that query. Conditioned on all preceding hats and seeds, the current hat $g=A_o x$ is given by regression on preceding same-orientation hats, plus an independent normal with variance the squared norm of $x$ off the same-orientation input span. The full answer is
$$
              W_o x=g+\sum_{l<i,\ o_l=\bar o}\beta_l x_l,
 \qquad \sum_{l<i,\ o_l=\bar o}\langle x_j,x_l\rangle\beta_l
                        =\mathbb E[g_j x]\quad(o_j=\bar o,\ j<i).
                                                                    \tag{3}
$$
Only the linear combination in (3) is required to be unique. All preceding inputs, outputs and hats then have the same joint law as the reference recursion of [initial reverse pass](../theorems/INITIAL_REVERSE_PASS.md) or its extension with deterministic translations and empirical brackets replaced by expectations.

**Proof.** Inductively $x$ is measurable in seeds and preceding hats. Any $f$ orthogonal to the preceding opposite inputs has $A_{\bar o} f$ orthogonal to every preceding hat. Joint Gaussianity and independence of seeds make it independent of all the arguments of $x$. Therefore $\langle f,A_{\bar o}^*x\rangle=0$. This proves the span statement for the adjoint, and its inner products with the opposite inputs are exactly the right-hand side of (3). The assertion on the new hat follows by splitting $x$ into its two perpendicular parts and applying $A_o$. All previous hats can be reconstructed from their answers and previous fields by (3). To check the customary query formula, write $x=p+q$ for its projection on preceding same-side inputs and the residual. Then
$$
            W_o x=W_o p+\Pi_{\rm opp} W_o q + A_o q .
$$
Here $A_o q$ is independent of the history and centered, so orthogonal to the opposite input span. The coefficients of the middle term are obtained from the prescribed inner products $\langle W_{\bar o}x_j,q\rangle$ by (2). This is exactly the population conditioning formula, including with skipped and dependent queries. $\square$

In particular, if all lists of preceding same-name, same-orientation inputs have positive definite Gram matrices, the raw vector $g_{\rm past}$ of all preceding hats has positive definite block covariance $C$. When $x=F(e,g_{\rm past})$ for initial seed $e$, (3) gives
$$
            \beta_l=\mathbb E[(C^{-1}g_{\rm past})_l F(e,g_{\rm past})]
                     =\mathbb E\,\partial_{g_l}F(e,g_{\rm past}).
                                                                    \tag{4}
$$
The last expression denotes pairing the distributional derivative with the Gaussian density at fixed seed, then integrating the seed. It includes jump contributions. Coordinates in the derivative on the right are the *raw* hats, before any whitening. Polynomial growth suffices for this pairing, by exhaustion with smooth cutoffs. This observation is useful for estimates uniform in poorly conditioned input Grams.

We also record the following independence principle. If $x$ is measurable with respect to seeds and a finite family of hats, the adjoint in (1) belongs to the span of their corresponding opposite inputs, whether or not the family arose in a single chronological schedule. The orthogonality proof above only used this measurability. Similarly if a field uses only a subset of the initial coordinates, the hat construction adds no other initial coordinates to its description.

### Coupling, exchangeability and the time diagonal

**Local proposition 2.** The simultaneous laws defined by (1) are equivariant under permutations of independent seed copies and of identically used matrix names (permutations commuting with the orientation involution). In particular, suppose we use any number of repetitions of a single finite program at the *same* initial model, with independent fresh data and fresh names. Group the seeds and hats of one repetition into one vector, including a copy of the common coordinates in each vector. Suppose this is a centered standard-seed Gaussian construction and one repetition has positive definite covariance. Then for any finite number $r$ of repetitions, the support of the joint Gaussian includes the diagonal of **every** assignment of the single vector. Moreover, with $G_i$ the vectors of hats and seeds, $\bar G=r^{-1}\sum_i G_i$ is independent of the contrasts $G_i-\bar G$, and its covariance is at least $1/r$ times the single covariance.

**Proof.** One proof of equivariance extends the relabelling on seeds at each level by transporting the Gaussian coordinate with index $(o,f)$ to the one with the relabelled orientation and transported index $f$. The level map is an isometry preserving joint distributions and local functions. Indeed orthonormal systems on each new level give standard independent normal coordinates independent of the earlier level. An orthogonal change to another complete basis preserves this construction on cylinder functions and extends by $L^2$ continuity. This yields a law-preserving isometry on $\mathcal H$ intertwining the $A_o$ and hence the adjoints, and commuting with ordinary measurable site formulas by joint law and approximation. In particular all required deterministic scalar moments are preserved.

Thus the Gaussian vectors are exchangeable, extendibly to arbitrarily many repetitions, since using another data set does not change previous fields. With $B$ the covariance of one vector and $D$ the cross covariance for two different repetitions, $D$ is symmetric. The covariance $D+(B-D)/r$ of the average is positive semidefinite for arbitrarily large $r$, giving $D\succeq0$. Also $B-D\succeq0$ by subtracting two copies. The average therefore has covariance at least $B/r$, and its covariance with each contrast is zero. The joint Gaussian law splits. Zero belongs to the support of the contrasts and the average has full support, proving the diagonal assertion. $\square$

This statement applies also to a finite set of additional hats transforming equivariantly under permutations of the repetitions. For the orthogonality of averages and contrasts in any two such lists only permutation symmetry of that fixed finite family is needed. For example one can project a new symmetric family average off **all** earlier hats. The projection is still invariant under permutations, by uniqueness. Therefore its residual is orthogonal to all contrast variables from any of the Gaussian lists. For jointly Gaussian variables this is independence. This remains valid if the older covariance is singular.

If a single-pass field list consists of piecewise continuous functions of its raw hats and seeds, an almost-sure joint identity valid for the repetitions extends to any point on the diagonal where the same open pieces apply. Indeed every neighborhood has positive measure in the joint support, and the identity is continuous in a neighborhood relative to that support. This fact allows differentiation *along* the time diagonal even when that diagonal has zero probability.

<a id="variational-reduction"></a>

## A variational reduction for scalar-free loss evaluation

Use [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md), [classes](../definitions/CLASSES.md) and the notation of [initial reverse pass](../theorems/INITIAL_REVERSE_PASS.md). All reductions here are in real arithmetic. They preserve the loss as a function for **every** assignment and width. A separate finite-width argument will address the derivative at branch boundaries and the actual grid implementation. Write $n=N$, $c=\eta n^{-\sigma}$, $\sigma=1$ for a mean loss and $1/2$ for a row product, and use $W=M/\sqrt n$ for a normalized square parameter. A scalar draw or constant loss has zero gradient. Variables unused in the loss can be left fixed. An independent fresh matrix used in a training pass has a distinct name at each step. A matrix and its transpose have opposite orientations $o,\bar o$.

### Loss coordinates

For every trained matrix keep two local state vectors
$$
                   u=W\mathbf1,\qquad v=W^\top\mathbf1.
$$
They are evaluated on the current matrix. Together with the trained vector and row entries they form the state $s$. If convenient include unused vector or row entries as well. Use $d$ for the fresh data vectors and rows and the corresponding two constant-input responses of fresh square matrices in this step. The initial law of $(s,d)$ in [hilbert site operator](training-fields.md#hilbert-site-operator) is a product of standard normals. This is a statement about a single site in the population, compatible with the exact transposition identity between sums of entries of $u,v$ at finite width. Constant-input queries will be carried separately from the list below.

All other square queries of one step can be written
$$
     h_j=h_j(s,d,a_{<j}),\qquad
     a_j=W_{o_j}h_j,\qquad
     \ell=n^{1-\sigma}\operatorname{mean}\Phi(s,d,a).
                                                                    \tag{1}
$$
In a row product include the row entry in the summand. The local maps are continuous piecewise polynomials given by sums, products and maxima of rational-coefficient expressions. A row can only appear at a final reduction in this grammar, as in §1 of [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion). All gradients below treat $s,d,a$ as distinct arguments of the local maps. Use the open cells obtained by writing the finitely many candidate test polynomials on every branch and omitting the zero sets of nonidentically zero polynomials. On an open cell all indicated partial derivatives are classical. Write
$$
 \delta_j=\Phi_{a_j}+\sum_{l>j} h_{l,a_j}z_l,\qquad
 z_j=W_{\bar o_j}\delta_j,\qquad
 g_s=\Phi_s+\sum_l h_{l,s}z_l .                                   \tag{2}
$$
Here $z$ denotes formal reverse replies, included even if some are unused. Use column gradients for the local state. The primitive site variables are $s,d,a,z$ with no constraints when testing identities.

The change in an ordinary local parameter is $-c$ times its component of $g_s$. For a trained square matrix, orient its stored version forward. Its change is $-c\mathcal D$, with
$$
 \mathcal D=\frac{g_u\mathbf1^\top+\mathbf1 g_v^\top}{n}
      +\frac1n\sum_{j\text{ forward}}\delta_j h_j^\top
      +\frac1n\sum_{j\text{ transpose}}h_j\delta_j^\top .           \tag{3}
$$
Indeed one factor of $1/\sqrt n$ comes from differentiation in $M$ and the other from rescaling the change back to $W$. Thus write the state update as $s^+=s+cS$. For a vector or row $S=-g$ in its own coordinates, and
$$
                    S_u=-\mathcal D\mathbf1,\qquad
                    S_v=-\mathcal D^\top\mathbf1 .                  \tag{4}
$$
In particular $S_u$ equals $-g_u$ plus a scalar multiple of $\mathbf1$ and a linear combination of $h,\delta$, and similarly for $S_v$. At the population level interpret $xy^\top/n$ throughout as $f\mapsto x\langle y,f\rangle$ under the site inner product. These multiplier brackets are numbers held fixed when varying primitive variables.

### Eliminating redundant forward and reverse queries

**Local proposition 1.** There exists a representation (1) for which, for each oriented name $o$, the functions
$$
       1,\qquad h_j\ (o_j=o),\qquad \delta_i\ (o_i=\bar o)           \tag{5}
$$
are linearly independent modulo Lebesgue-null sets in the full formal variables. This includes the two orientations of each fresh square matrix. The list may reduce to 1. The representation uses only fixed rational operations and choices.

**Proof.** First remove any forward input which is a linear combination of earlier inputs in its orientation and 1. The identity holds everywhere by continuity, and its answer can be replaced by the same combination of earlier answers and the relevant state or data coordinate.

Otherwise suppose there is a dependence in (5). It must involve a reverse input. With $j$ the earliest forward index involved through such an input, normalize its coefficient to one, write $B=\sum_l b_l\partial_{a_l}$ with $b_j=1$ and $b_l=0$ except at those reverse positions, and write the identity
$$
       B\Phi+\sum_l (B h_l) z_l
                    =b_0+\sum_{m:o_m=\bar o_j}d_m h_m .             \tag{6}
$$

Since the $z_l$ are free, $B h_l=0$ on all open pieces, for every $l$. Thus each $h_l$ is invariant under translation of $a$ along $b=(b_l)$. For justification integrate a locally Lipschitz continuous function on almost every line in this direction and use continuity to pass to every line. The right side of (6) is also invariant. Hence $\Phi$ is affine along this direction with slope the right side of (6), by the same argument.

Remove $a_j$ and use $a_l'=a_l-b_l a_j$ for $l\ne j$, leaving all earlier arguments unchanged. The corresponding inputs are $h_l-b_l h_j$, evaluated at $a_j=0$ and the new remaining coordinates by invariance. This is chronological since nonzero $b_l$ at $l\ne j$ use the same oriented matrix as $j$ and occur later. Use $\Phi$ at $a_j=0$ plus, in its mean, the contribution
$$
                h_j\left(b_0 W_{\bar o_j}\mathbf1
                       +\sum_{m:o_m=\bar o_j}d_m a_m'\right)
$$
in place of $a_j$ times (6). Their sums agree by transposition. The input $h_j$ is itself available locally from earlier coordinates. Thus we have removed a call without changing the scalar. The elimination is valid even when the other positions use the identical matrix repeatedly. Recompute the test on the shorter program and repeat. All choices can be made rational by matching coefficients of polynomials on nonempty open cells, which are decidable by fixed-dimensional polynomial sign tests as in [local computation](../theorems/LOCAL_COMPUTATION.md). Each operation strictly reduces the list, proving the result. $\square$

The resulting program may use the auxiliary state coordinates even when the original loss did not query them explicitly. Equations (2)–(4) differentiate this resulting program. The preservation assertion concerns the scalar for all matrices and draws. Wherever both the original and the new real computation are differentiable in a neighborhood, the gradients of their scalars agree. No identity between their individual intermediate adjoints is required.

### Separating the data-independent forward part

Continue to use (5). Mark as *common* a sublist of the forward calls on trained matrices, arranged as an initial segment, whose inputs depend only on the state and earlier common replies. Their values at initialization are the same for all training samples. All other forward calls are called *data calls*, including every call on a fresh matrix. We can achieve the following stronger property for each data call on a trained matrix:
$$
 \begin{gathered}
 h_j-\sum_{l<j,\ o_l=o_j}d_l h_l
 \text{ cannot be a function of the state and the common replies alone}\\
 \text{for any fixed real }(d_l),\quad\text{as a formal identity}.   \tag{7}
 \end{gathered}
$$
All earlier matrix calls in the sum are in the new ordering.

Indeed work in chronological order initially. If a proposed input on a trained matrix admits such a subtraction with only the earlier common replies on the right, replace it by this difference and mark it common. The residual may be evaluated with $d$ and all data reply coordinates set to zero by the functional identity. Reassemble the later expressions by inserting the known linear combination for the old answer. This is an invertible triangular basis change within each oriented name. For the full change of basis $h'=Lh$ with $a'=La$, equations (2) give
$$
             \delta'=L^{-\top}\delta,\qquad z=L^\top z' ,
$$
where the old fields are evaluated at $a=L^{-1}a'$. This follows by differentiating $Lh(s,d,L^{-1}a')$ and $\Phi(s,d,L^{-1}a')$. The substitutions for common inputs preserve their formal functions on the entire real space. Hence (5) persists. Nonzero coefficients may again be taken rational by comparing cells. Calls marked common can now be moved before the other calls. No new subtraction involving a later common input can make a data call common, since such terms already depend only on state and common coordinates, and the original data expression cannot acquire a dependence on additional free coordinates. This proves (7). All reordering preserves the local scalar and chronological dependence.

For notation below let $a_{\rm c}$ be the common answers. In a single evaluation at initialization on [hilbert site operator](training-fields.md#hilbert-site-operator), all hats of constant inputs, forward and reverse queries have nonsingular joint covariance. Indeed at each new call (5) and the induction hypothesis that preceding primitive coordinates have positive density on the formal space imply a strictly positive residual norm, exactly as in [initial reverse pass](../theorems/INITIAL_REVERSE_PASS.md). The new raw response is therefore a translated normal of fixed positive conditional variance. Its translation may depend discontinuously on the past. Triangularity gives the full density claim including every unused reverse answer. The input $1$ has one hat per oriented name, and is counted once.

**Local proposition 2.** Run any fixed number of loss evaluations with independent data on the same initial model, including all their reverse replies. Conditional on all the preceding evaluations, on the state and on the common replies, the next data coordinates and data forward replies have a law equivalent to Lebesgue measure on their product space. More precisely their initial fresh coordinates and successive new forward hats have strictly positive Gaussian residual variances given the preceding seeds and hats, excluding the still unused new seeds. The covariance of the whole baseline family can be singular.

**Proof.** Use (3) of [hilbert site operator](training-fields.md#hilbert-site-operator) with all the preceding evaluations in the history. The common calculations at initialization are literally unchanged. The data coordinates are independent of the past, including the constant hats for fresh names. For a data call on a fresh name the single-pass proof gives positive pivot since no other repetition uses this name. For a trained name, if its input were in the span of earlier same-side inputs, subtract the terms from this pass as in (7). What remains would be determined by the past and the common coordinates. By full conditional support through earlier data replies it would take one value for every setting of the fresh variables and the earlier data answers, using continuity of the forward expressions. Thus one could set these variables to zero. The resulting identity extends by continuity from the almost-everywhere common coordinates to every value by their full support. This contradicts (7). Every data call therefore adds a new normal of fixed positive conditional variance. The triangular shifts give the asserted equivalence. $\square$

In these conclusions, conditioning may be implemented by using the finite list of raw hats and Gaussian seeds. In particular the conditional support in Proposition 2 can be used to vary current data and forward answers while all old hats and seeds are fixed. At the same initialization any single-pass primitive assignment in a prescribed open piece may also be realized on the time diagonal of the support of all repeated seeds and hats, by Proposition 2 of [hilbert site operator](training-fields.md#hilbert-site-operator) and triangular inversion of the one-pass formulas.

<a id="lazy-gaussian-fields"></a>

## Uniform site fields and first variations at slowly vanishing rates

Work in [hilbert site operator](training-fields.md#hilbert-site-operator) with [variational reduction](training-fields.md#variational-reduction) including (5) and (7). Use any fixed number $r$ of steps with independent data at each step. Let $c\ne0$ tend to zero. All estimates are deterministic statements about the population recursion. We need no lower bound uniform all the way to $c=0$. The point of this result is to close the induction **up to the next input** before proving the pivot of that input.

### The schedule

Start with all initial site seeds and all constant-input queries, once per oriented name. In each step $t=0,\ldots,r-1$ issue the remaining forward calls in order and the reverse calls in reverse order. In every such call query the initial $W_o$ of (1) in [hilbert site operator](training-fields.md#hilbert-site-operator) and add the prescribed rank terms $-c\sum_{l<t}\mathcal D_{l,o}$ on this input. In each term $\mathcal D_{l,o}$ is (3) of [variational reduction](training-fields.md#variational-reduction) or its transpose in step $l$. Treat the corresponding operator for a fresh matrix as zero. The state at the start of step $t$ is $s_t=s_0+c\sum_{l<t}S_l(c)$ from (4) there. The hats $g_i$ are on the initial matrices. In particular $u_0,v_0$ from each trained name are exactly its two constant-input hats. The scalar coefficients from brackets are always evaluated in the actual population law for that $c$.

Call the single-pass evaluation at zero rate on these same seeds and operators the baseline of each step. Each uses only the initial model. Its constant inputs and state have the same meaning. A hat is called old at step $t$ if it was issued in a prior loss evaluation, **excluding** any of the initial constant-input hats. Extra hats of fresh matrices in other evaluations are independent of the current name and are allowed in this terminology.

**Prefix lemma.** Suppose that for each orientation the Gram matrix of **all inputs in the prefix before a proposed next call**, including the constant input, has least eigenvalue $\ge |c|^D$ for some fixed $D$ and all sufficiently small nonzero $c$. The empty prefix is allowed. Then:
* All local formulas through the next input, with decisions frozen on any candidate branches, are polynomials of fixed degree with uniformly bounded coefficients in initial seeds and raw hats. All site fields have uniformly bounded moments of every fixed order.
* In (3) of [hilbert site operator](training-fields.md#hilbert-site-operator), the coefficients $\beta_l$ for each past call and for the proposed call are uniformly bounded. For any forward call a coefficient on an old opposite input is $O(|c|)$. The same moment assertion holds through the proposed answer.

* All these fields, including hats, converge to their respective baselines in every fixed finite $L^p$ on the common space. All one-step forward Gram submatrices (including the constant input) have uniform positive lower bounds through the proposed input, individually in each orientation. The conclusion includes subsequent purely local operations before another call.

**Proof.** We induct on the prefix. The induction before the next response supplies all preceding coefficient and moment bounds. Local operations satisfy the polynomial bounds immediately by fixed depth, including the bounded bracket coefficients. All available site formulas have uniform polynomial envelopes in standard Gaussian coordinates: the map from these coordinates to raw hats has bounded norm since its rows have lengths given by the input norms. Convergence of a local continuous operation follows by continuity, uniform high moments and truncation. A first disagreement of a mask with its baseline has probability tending to zero. Indeed a nonzero candidate polynomial in the one-step formal coordinates has no atom at zero by the single-pass density, whereas an identically zero polynomial uses a fixed choice. This proves the same convergence for discontinuous operations by higher moments, including every incoming reverse vector. The Gram lower bound *within* the step now follows through the next input from (5) of [variational reduction](training-fields.md#variational-reduction) and the baseline full law. Constant hats satisfy the assertions immediately.

Here is the main coefficient estimate. Write $g=Lz_1$ for all raw hats before the current call using a square root of the Gram matrix blockwise in orientation. The vector $z=(z_0,z_1)$ consists of independent standard normals, $z_0$ giving all initial vector and row seeds. The prefix hypothesis gives
$$
                 \|L\|\le C,\qquad \|L^{-1}\|\le C|c|^{-D/2}.
                                                                    \tag{1}
$$
All arguments below are deterministic in the frozen coefficients. For any preceding training decision let $R$ denote the tuple of formal coordinates $(s_l,d_l,a_{l,<j})$ available up to that test in its individual step, including that step's local data and state. On each candidate branch
$$
                         T(R(z))=Bz+b+c E(z).                       \tag{2}
$$
Here $Bz$ consists of the original state and data entries and the raw forward hats of that step up to the test. The term $b$ is a bounded constant vector. The map $T$ is unit triangular and $E$ is polynomial, both of bounded degree and coefficients. Indeed subtract from each forward answer the coefficients of earlier opposite **same-step** inputs in (3) of [hilbert site operator](training-fields.md#hilbert-site-operator), as polynomials of earlier formal coordinates. Place the constant-input prediction in $b$. All old-step contributions have coefficients $O(|c|)$ by induction, the old rank corrections contain $c$, and the change of state has that factor too. This proves (2) even for inconsistent frozen choices.

The within-pass lower bounds and independence of seed variables give a uniformly bounded right inverse for $B$, also for step coordinates including the constant hats of its trained and data matrices. For sufficiently small fixed $\tau>0$, on $\|z\|\le |c|^{-\tau}$ the norm of $c\,DE(z)$ is small enough for the right side of (2) to have a derivative with uniformly bounded right inverse. Hence $DR(z)$ has a right inverse bounded by $C(1+\|z\|)^C$ there. This uses bounded polynomial growth of $DT$ on those values, with no closeness of the derivative of any two different branches.

Let $\mathcal B(z)$ denote the list of preceding decisions. For each fixed $p$ and $\eta=(0,v)$ with $|t|\|v\|\le1$ we have
$$
 \mathbb E\left[(1+\|z\|)^p
   \mathbf1_{\mathcal B(z+t\eta)\ne\mathcal B(z)}\right]
                       \le C_p |t|\|Lv\|.                           \tag{3}
$$
At a first different decision the preceding choices coincide. The *same* polynomial formula on the two inputs gives a change in the formal tuple of at most $C(1+\|z\|)^C|t|\|Lv\|$ because the dependence on innovation coordinates is only through the raw hats. The segment between the two formal tuples must meet a nonzero candidate's zero set. On the shell $j\le\|z\|<j+1$ in the preceding ball, the volume of this event is at most $C(1+j)^C |t|\|Lv\|$. Indeed some maximal minor of $DR$ is at least $C^{-1}(1+j)^{-C}$ in absolute value by the right inverse and Cauchy–Binet. Append the unused coordinates for that minor. This gives a square polynomial map with bounded multiplicity on nonsingular preimages in fixed degree and dimension, by the argument in [rescaled training queries](../theorems/RESCALED_TRAINING_QUERIES.md). Apply change of variables and the polynomial tube estimate of [joint initialization queries](../theorems/JOINT_INITIALIZATION_QUERIES.md) in a polynomial box in $j+1$, summing over the bounded lists of minors, candidate branches and tests. For tube radius above one the volume of the whole box suffices. Gaussian density is at most $C e^{-j^2/2}$ on this shell, so the weighted estimates sum.

Outside the ball, slice parallel to $\eta$ if nonzero. The vector of decisions can change only at a bounded number of roots on each line, since restricted candidate polynomials are either identically zero or have fixed degree. The set where translation gives a different decision has length at most $C |t|\|v\|$. Bound the weighted density there by $C_p e^{-|c|^{-2\tau}/8}e^{-\|z_\perp\|^2/8}$ with $z_\perp$ the transverse coordinates. Now (1) absorbs $\|v\|$ into $\|Lv\|$ at polynomial cost in $1/|c|$, dominated by the exponential. This proves (3). A fold or a singular threshold far in the tail requires no submersion bound.

For the proposed input $x(z)$, (3), the fixed-branch Lipschitz estimates in the raw variables and the polynomial envelope on changed choices give
$$
               \mathbb E|x(z+t\eta)-x(z)|\le C |t|\|Lv\|.           \tag{4}
$$
When the proposed call is forward and $Lv$ is supported on the old hats, the right side can be multiplied by $|c|$ with a changed constant. In fact the current initial seeds, initial constant hats and current raw forward hats are fixed. Only the state changes, old-step predictions and earlier rank corrections depend directly on the old variables. These terms have size of change at most
$$
 C |c|(1+\|z\|)^C\left(|t|\|Lv\|+
      \mathbf1_{\text{an old decision differs}}\right)
$$
by the old-step gain already known for preceding forward replies and the explicit update factor. The same-step forward functions through $x$ are continuous tame, so the same bound holds with increased constants even at current mask changes. Apply (3) to obtain the gain.

Choose $v=L^{-1}e_l$. The derivative at zero of $\mathbb E x(z+t\eta)$ is $\mathbb E[(v^\top z_1)x(z)]$ by shifting the density, exactly $\beta_l$ for an opposite position $l$ by (4) of [hilbert site operator](training-fields.md#hilbert-site-operator). Thus (4) gives both required coefficient bounds. They give the polynomial and moment bounds at the new reply. Its convergence in $L^2$ follows from (2) of [hilbert site operator](training-fields.md#hilbert-site-operator) on the input difference, with the rank corrections tending to zero by their factor $c$. Uniform higher moments give convergence in all fixed finite $L^p$. This completes the induction. $\square$

In particular this proof never estimates the inverse of the Gram **including** the proposed input. The prefix loss (1) is spent only on the tail. See also the weighted empirical version in [Weighted transfer](transfer.md#weighted-transfer).

### Velocities of the common forward part

Write $a_j^0,h_j^0$ for the common forward coordinates and inputs at initialization, independent of the choice of training datum. For each datum $q$ individually, at the original parameters, let $S_q^0$ and $\mathcal D_{q,o}^0$ be (3)–(4) of [variational reduction](training-fields.md#variational-reduction) with the indicated orientation. On the common forward list define
$$
 \begin{split}
    H_{q,j}&=\nabla_s h_j\cdot S_q^0+
                \sum_{l<j}h_{j,a_l} A_{q,l},\\
    A_{q,j}&=W_{o_j} H_{q,j}-\mathcal D_{q,o_j}^0 h_j^0 .           \tag{5}
 \end{split}
$$
The derivatives are on the baseline open pieces at $(s_0,a_{\rm c}^0)$. The $A_{q,j}$ with two indices here denote velocity fields. We continue to write $A_o$ with a single orientation for the Gaussian isometry. The equations in (5) constitute a finite additional program after all baseline evaluations.

**First-variation lemma.** Under the prefix hypothesis, at any step $t$ through the available common forward answers,
$$
 \frac{s_t-s_0}{c}\longrightarrow\sum_{q<t}S_q^0,\qquad
 \frac{h_{t,j}-h_j^0}{c}\longrightarrow\sum_{q<t}H_{q,j},\qquad
 \frac{a_{t,j}-a_j^0}{c}\longrightarrow\sum_{q<t}A_{q,j}             \tag{6}
$$
in every fixed finite $L^p$. This also holds for the Gaussian parts of the answers by applying the isometries to the corresponding input derivatives.

**Proof.** The first assertion follows from the updates and prefix convergence. Given (6) for the earlier arguments, the difference quotient of the continuous piecewise polynomial $h_j$ converges in probability to its ordinary differential on the almost-sure baseline open pieces. The tame difference inequality bounds all its fixed moments, giving the stated convergence. By (2) of [hilbert site operator](training-fields.md#hilbert-site-operator), the response difference quotient converges in $L^2$ to (5) summed over $q<t$, using also the convergence of the old update factors and scalar brackets. The Gaussian part converges in $L^2$ by isometry and thus in all fixed finite $L^p$.

For the remaining moment estimate, use (3) of [hilbert site operator](training-fields.md#hilbert-site-operator) for the current and baseline forward calls separately. Remove terms on old inputs, whose coefficients are $O(|c|)$ by the prefix lemma, and remove the rank corrections. The difference of the two linear combinations on the constant and earlier same-step opposite inputs has $L^2$ norm $O(|c|)$ by the response and Gaussian estimates. The input differences themselves have this bound by the induction. The coefficients on these inputs therefore differ by $O(|c|)$, by the within-pass Gram lower bound and uniform boundedness of both sets of coefficients. Every field in the two combinations has bounded fixed moments, and the input differences divided by $c$ have those bounds as well. Thus the full answer difference divided by $c$ has bounded fixed moments, proving the remaining convergence by interpolation. $\square$

### Steering all common velocities by a single Gaussian block

The following statement involves baseline variables only. It uses the **joint** forward and reverse independence in (5) of [variational reduction](training-fields.md#variational-reduction), rather than only the forward independence. Include all $r$ baseline repetitions, also those beyond the current prefix. Use overlines for their averages, for example $\bar H_j=r^{-1}\sum_q H_{q,j}$. Let $\mathcal G$ be the complete finite list of baseline seeds and hats. Let $\mathcal C$ consist of the Gaussian hats $A_{o_j}(H_{q,j}-\bar H_j)$ of all velocity contrasts.

**Proposition.** Conditional on $\mathcal G,\mathcal C$ the vectors $(A_{q,j})_{j\ {\rm common}}$ for the different $q$ have fixed differences. Their average has full Gaussian support in its entire coordinate space. More precisely it is an affine triangular function of a common Gaussian block with a constant nonsingular diagonal, independent Gaussian innovations and coefficients piecewise polynomial in $\mathcal G$. On a fixed open piece of the baseline formulas the same assertion about the triangular diagonal holds on taking one-sided polynomial extensions to its closure, within the joint support. All $S_q^0$ are fixed by $\mathcal G$.

**Proof.** The equations for the averages and contrasts separate. Indeed the derivatives in (5) are common for all $q$ and $W_o$ is linear. The contrast velocities are measurable in $\mathcal G,\mathcal C$ by applying the adjoint span statement after (4) of [hilbert site operator](training-fields.md#hilbert-site-operator) inductively to the contrast equations. In the mean equations use just $\mathcal G$ and the successive $A_{o_j}\bar H_j$. Project each such mean hat off all baseline hats and preceding mean hats. Its residual is orthogonal to all contrast hats by permutation symmetry of (5) and invariance of the projection spaces, as in Proposition 2 there. In particular the consecutive residuals are jointly Gaussian and independent of $\mathcal G,\mathcal C$. The conditional mean-velocity calculation is triangular affine in these innovations, because the adjoint contributions are fixed linear combinations of baseline inputs and earlier mean inputs. The coefficient of the current *unnormalized* residual is one. It remains to prove strict positivity of its variance at each step.

Assume the earlier variances are positive. If the new variance vanishes, there is a linear combination of mean input velocities in this orientation, with current coefficient one, belonging to the span of the baseline inputs of the same orientation across all repetitions. This is exactly the assertion on Gaussian hat projection by the isometry. Put $H=\sum_j d_j h_j$ for the corresponding combination of common inputs. Then
$$
         \nabla_s H\cdot\bar S^0+\sum_l H_{a_l}\bar A_l             \tag{7}
$$
belongs to that baseline span. The earlier average velocities have full conditional support given $\mathcal G$ by the positive triangular variances already proved. Their coefficients in (7) must vanish. The full law in one baseline pass and continuity of $H$ imply that $H$ depends only on $s$, by integrating its vanishing partials along lines as in [variational reduction](training-fields.md#variational-reduction). It is nonconstant by (5) there, so its gradient is nonzero on some open ball.

On the time diagonal of the baseline support choose any single-pass primitive assignment with $s$ in this ball and all tests in open pieces. By Proposition 2 of [hilbert site operator](training-fields.md#hilbert-site-operator), (7) equals the indicated combination of baseline inputs there. Vary the common assignment of the $z_l$ coordinates by $\lambda d_l$ for all $l$ while keeping $s,d,a$ fixed. Triangular inversion of the single-pass formulas realizes this variation on the time diagonal. The $h_j$ remain fixed, and the changes in $\delta_i$ vanish since they are $\lambda H_{a_i}$. The change in the state gradient $g_s$ is $\lambda\nabla_s H$. Consequently every $S_q^0$ changes by $-\lambda\nabla_s H$ by (4) of [variational reduction](training-fields.md#variational-reduction), with all population scalar brackets held fixed. The right side of the putative relation is unchanged while (7) changes by $-\lambda|\nabla_s H|^2$. This contradiction establishes the required positive variance and completes the induction.

All the triangular formulas have constant coefficients in the adjoint combinations. Their dependence on baseline variables on an open piece is polynomial. On taking limits of that piece in the Gaussian support the same affine formulas remain valid there, with the same nonsingular constant diagonal and freely variable innovations. This proves the assertion about polynomial extensions just described. $\square$

<a id="lazy-transversality"></a>

## Polynomial lower bounds for joint population training Grams

Fix a scalar-free loss and number of steps. Apply [variational reduction](training-fields.md#variational-reduction) including (5) and (7). Run the schedule in [lazy gaussian fields](training-fields.md#lazy-gaussian-fields) on [hilbert site operator](training-fields.md#hilbert-site-operator). In this note $c$ is the effective learning rate and tends to zero through nonzero real values of either sign. The data and fresh matrix names are renewed in each step, with a fixed common loss rule.

**Theorem.** There are finite $D,c_0>0$ depending only on the reduced program and step count such that for $0<|c|\le c_0$ the Gram matrix of the complete input list in **each** orientation has least eigenvalue at least $|c|^D$. The lists include the input $1$ exactly once per oriented name, and include all forward and reverse queries, with the same trained name across steps. In particular all the conclusions of [lazy gaussian fields](training-fields.md#lazy-gaussian-fields) hold through the entire training.

All Grams here are uncentered. The conclusion can fail at $c=0$ itself because repeated state queries can then be identical. Two ingredients will be important. We use the variational structure of the state update to rule out a small pivot for a continuous input difference. We also prove that a gradient jump can be reached in the current step with the earlier steps a polynomial distance from every test.

### 1. Near relations and primitive coordinates

Proceed by chronological induction, starting with the constant inputs. Assume the Gram bound through the prefix preceding the proposed call. The prefix lemma in [lazy gaussian fields](training-fields.md#lazy-gaussian-fields) gives the moment, polynomial and convergence assertions through this input. For a fresh name, and also in the first step, the new bound follows already by convergence to the positive single-pass Gram in [variational reduction](training-fields.md#variational-reduction). Thus fix a trained name and orientation, at step $t\ge1$, with steps numbered from zero. Write $h_{q,l},\delta_{q,i}$ for the inputs of step $q$, and $(s_q,d_q,a_q,z_q)$ for its state, fresh coordinates and formal forward and reverse replies as in (1)–(2) of [variational reduction](training-fields.md#variational-reduction). The replies are actual answers on the current model, formed by adding the rank corrections to the answers on the initial operator.

If the bound fails for the new Gram, along a sequence $c\to0$ one can find a linear combination
$$
       R_c=U_c + \sum_l p_l(c)h_{t,l}+\sum_i b_i(c)\delta_{t,i},
       \qquad \|R_c\|_2=o(|c|^K)\quad\text{for every fixed }K.       \tag{1}
$$
Here $U_c$ is a combination of $1$ and the preceding steps' inputs in that orientation. Only current terms available through the proposed input and in that orientation are used, missing terms having zero coefficients. The current coefficient vector has norm one and converges to $(p,b)$ of norm one. The coefficients of $U_c$ are bounded by a power of $1/|c|$. Indeed take unit eigenvectors with norms of the input combination smaller than successively higher powers, passing to a subsequence of fixed sign of $c$. Their current coefficient norms cannot be smaller than some fixed power by the preceding Gram lower bound applied to the old terms and the uniform bounds on the current norms. Normalize by that current coefficient norm and pass to a further subsequence.

The **primitive coordinates of the prefix** are the initial state, all fresh local data, and all $a_q,z_q$ issued before the proposed call, omitting missing coordinates at step $t$. The constant hats are already included as entries of initial state or data. Unused initial Gaussian seeds can be included too. Equivalently use the seeds and the raw Gaussian hats on the initial matrices through this prefix. The change between the two descriptions is triangular with unit diagonal, after ordering the seeds and constant hats first. Indeed each reply adds to its own hat only terms in earlier fields with fixed scalar coefficients. The coefficients, including the expectations entering state changes and rank updates, are never varied with the site variables. On every fixed choice of test branches both changes of coordinates are polynomial with uniform bounds on coefficients and degrees by [lazy gaussian fields](training-fields.md#lazy-gaussian-fields). The inverse here is a polynomial substitution in a fixed number of earlier variables. This property in raw coordinates holds even when the covariance in the Gaussian description approaches singularity.

Write $y=L_c \xi$ for the Gaussian description in independent standard coordinates, including seeds. The prefix hypothesis gives $\|L_c\|\le C$ and a right inverse of norm $\le |c|^{-D_1}$ for fixed $D_1$. We allow extra independent standard coordinates. For test polynomials use the finite list of all nonzero candidate gaps as formal polynomials in the arguments $(s,d,a)$ available through each test, over every choice of pieces. An identically zero formal gap imposes no restriction.

**Observation.** At any sequence of points with a lift $\|\xi\|\le C'$ and absolute values of all these gaps at least $|c|^M$ for fixed $C',M$, the value and every fixed primitive-coordinate derivative of $R_c$ are $o(|c|^K)$ for every $K$.

Indeed a ball in $\xi$ of radius $|c|^{M+2}$ about such a point stays on the same branches for sufficiently small $|c|$, by the polynomial bounds and a first changed decision. On it the density is bounded below by a positive constant. The restriction of (1) is a polynomial of fixed degree. After rescaling the ball to unit size all its coefficients are smaller than every power, by the positive definite Gram of the finitely many monomials on that ball. Returning to the original coordinates and using the right inverse costs at most a fixed power, and the polynomial inverse from primitive to raw coordinates has bounded derivatives there. This proves the observation.

### 2. The current limit on open pieces

In the formal variables of one pass write
$$
 H=\sum_l p_l h_l,\qquad B=\sum_i b_i\partial_{a_i},\qquad
 D=H+B\Phi+\sum_l(Bh_l)z_l.                                       \tag{2}
$$
This is the limiting current combination in (1). All missing coordinates at the current prefix drop out by chronological order. On every open cell,
$$
                  \partial_{(d,a,z)}D=0.                           \tag{3}
$$
In fact differentiation in the available current primitive coordinates holds $s_t$ and every term of $U_c$ fixed. Any open subset of a current cell can be reached with positive limiting probability by single-pass full support and the prefix convergence. At the baseline the gaps of every earlier test and all nonzero candidate gaps vanish with probability zero by the corresponding individual full laws. Thus we may restrict to a fixed ball in standardized coordinates and to a fixed positive lower bound on all those gaps, chosen sufficiently large and sufficiently small respectively, while retaining points in the desired open subset for all sufficiently small $|c|$. The observation applied to derivatives of (1) now proves (3), since a nonzero polynomial derivative would be bounded away from zero on some smaller open subset. The argument applies to every available coordinate. In particular $Bh_l=0$ for **all** $l$.

Consequently on each sign cell of the formal gap polynomials, $D$ is a polynomial in $s$ alone. This follows by polynomial identity on any open set of that sign, and holds independently of $z$. It remains possible at this stage that the polynomial in $s$ differs between cells reached at the same $s$. If there are no current reverse terms, $D=H$ is continuous, and integration on lines gives independence from $d,a$ everywhere. Otherwise the complete current forward list is available in the prefix. We next prove equality across the required faces in this case.

### 3. Which faces need testing

Take the finite set $\mathcal P$ of distinct nonconstant irreducible real factors, up to scalar multiples, of all candidate formal gaps. We say a point $x_*=(s_*,d_*,a_*)$ is a regular crossing for $P\in\mathcal P$ when
$$
        P(x_*)=0,\qquad \nabla_{d,a}P(x_*)\ne0,\qquad
        Q(x_*)\ne0\quad(Q\in\mathcal P,\ Q\ne P).                   \tag{4}
$$
If $P$ depends on a data coordinate or a data answer, impose in addition $\nabla_{d,a_{\rm data}}P(x_*)\ne0$. Call these the data crossings. The other crossings involve only the state and common answers, with $\nabla_{a_{\rm c}}P(x_*)\ne0$.

Equality of the two limiting values of $D$ at each such crossing suffices for $D=D(s)$ almost everywhere. To see this take generic $s$ and two generic assignments of $d,a$, joining the assignments by changing one coordinate at a time. For each axis line, the other coordinates are generic by Fubini applied to the pair of endpoints and $s$. A factor constant in this coordinate is nonzero on the line. Each varying factor has simple roots with no common roots with any other factor, by coprimality over the rational function field in the remaining variables and clearing denominators in Bézout identities. This uses primitivity and irreducibility for a varying factor, in characteristic zero. Likewise a nonzero partial derivative of $P$ in any one data variable, when such a variable occurs, is coprime to $P$ and nonzero at each root on a generic varying line. Thus the finitely many crossings along the path meet (4) and the extra condition. Between them the value depends on $s$ alone by (3). This proves the sufficiency, including when there are no such crossings.

Here is the precise access property we shall use. For a fixed crossing (4), after a subsequence there are points with bounded standardized lift at which the current $(s_t,d_t,a_t)$ tends to $x_*$ and satisfies **exactly**
$$
                           P(s_t,d_t,a_t)=0.                       \tag{5}
$$
At those points all prior steps' nonzero candidate gaps have absolute values at least a fixed power of $|c|$. In the current step each factor other than $P$ stays separated from zero. Only the current forward evaluation is required in (5). Evaluation on a tied forward branch gives the same continuous answer.

**Why access suffices.** Hold the entire raw past fixed at a point in (5), together with the initial state. Vary the current $d_t,a_t$ by $\pm |c|^L$ in a direction of nonzero derivative of $P$, keeping $s_t$ fixed, for a sufficiently large fixed $L$. This is done by successive inversion in the current **forward** raw hats and fresh seeds. The forward translations are continuous tame in the current variables, so this costs $O(|c|^L)$ in raw coordinates. Hold every current reverse **hat** in the prefix fixed, allowing the resulting reverse replies to jump. All these replies remain bounded by the polynomial bounds. The right inverse for the full prefix gives bounded lifts of both points, for $L>D_1+1$. All gaps on both sides have size at least a fixed power by factorization and the transverse variation. The observation after (1) gives a superpolynomially small value of $R_c$ on each side. Subtraction cancels $U_c$ exactly, however large its coefficients. The current terms on each side tend to the respective polynomial values of $D$, since the limiting $z$ coefficients vanish separately on both open cells. This proves equality. Changing reverse replies while holding their hats fixed avoids any assumption of continuity at a gradient jump.

### 4. A fixed finite Gaussian realization

Use the finite list of all baseline seeds and raw hats and the Gaussian hats for all the one-datum common velocities in (5) of [lazy gaussian fields](training-fields.md#lazy-gaussian-fields). These form a fixed joint Gaussian vector, allowing singularity. Realize it as a **fixed** linear map of independent standard coordinates onto its support. Adjoin enough independent standard coordinates to realize all the varying raw hats of the prefix, by projecting them in [hilbert site operator](training-fields.md#hilbert-site-operator) onto the fixed list and taking a square root of the residual covariance. Thus all the variables used at each $c$ have their correct joint law on one Euclidean standard Gaussian space. By the prefix convergence, the varying raw hats tend in linear coefficients to their respective baseline hats. The right inverse bound for the raw prefix itself continues to hold by its marginal covariance. Assignments in the support of the fixed Gaussian list or any sublist lift continuously by a linear right inverse on that support.

We record two consequences for this realization.

* On open sets of fixed strict baseline choices the unscaled earlier formulas converge locally uniformly to the baseline formulas. The current forward formulas converge also on compact subsets where current tests may tie, provided preceding steps are strict. Indeed on the first strict pieces polynomial bounds give local equicontinuity, so convergence in probability to the continuous baseline formulas gives uniform convergence on compact subsets there. Proceed chronologically, taking a neighborhood where preceding strict branches are stable. At a current forward tie, the forward formulas are continuous tame in the argument tuple, with a uniform local Lipschitz bound as long as earlier steps are fixed. Thus the same reasoning extends through the whole current forward evaluation. These statements refer to values, including for candidates evaluated on those tuples. Discontinuous earlier replies only occur after their own strict forward choices in this argument.
* Fix one simultaneous strict sign pattern of all baseline steps realized on a nonempty open subset in standard coordinates. Evaluate the program for $c\ne0$ on the polynomial extensions specified by **these** choices, regardless of whether they are consistent at a given point. All unscaled prefix fields converge as polynomials on that piece to the corresponding baseline polynomials. The scaled differences in (6) of [lazy gaussian fields](training-fields.md#lazy-gaussian-fields) likewise converge as polynomials to the sums of the indicated velocity polynomials. In fact choose a small closed ball inside the open set. On it the actual choices eventually agree by the preceding paragraph. Convergence in $L^2$ on the ball holds by the joint-law construction and the first-variation lemma. Each expression is a polynomial of bounded degree on that ball, including the velocity expressions obtained by the fixed adjoint formulas there. Thus all coefficients converge by the finite monomial Gram argument. Consequently these **extensions** and the stated first-order expansions hold uniformly on arbitrary bounded sets in the ambient standard coordinates, in particular up to the boundary of that piece. This argument imposes no bound on the divided differences on unrelated branches.

The baseline list need not be generated by applying all the chronological prediction coefficients at their limits. It can be evaluated one replay at a time using the single-pass formulas on the common initial model, by the adjoint characterization in [hilbert site operator](training-fields.md#hilbert-site-operator). The raw hats realize the joint dependence of those replays. This distinction matters when the joint baseline Gram is singular.

### 5. Data crossings

Suppose first that the derivative in a data coordinate or data answer is nonzero. At initialization prescribe the state and common forward values of $x_*$. Choose all older data and data answers away from every factor in $\mathcal P$. Such choices exist. For a factor other than $P$, the current assignment at $x_*$ already witnesses nonvanishing for this fixed state and common tuple. For $P$ use its nonzero data derivative. Take older passes for example all equal to one such generic assignment with any reverse values, on the time diagonal of those older passes. This lies in the baseline support by [hilbert site operator](training-fields.md#hilbert-site-operator). At the current pass vary the separating data coordinate or data answer across its target value, keeping all the other forward coordinates fixed at the target.

This supplies a continuous path in the support of the baseline Gaussian list, lifted to a compact path in standard coordinates. More explicitly, by Proposition 2 of [variational reduction](training-fields.md#variational-reduction), conditional on all earlier hats and seeds the consecutive new data coordinates and data forward hats have full Gaussian support. The linear support projection therefore allows any such assignments over **every** supported older tuple. Invert the continuous triangular forward formulas to obtain the desired path of raw data hats. Lift linearly on the support of this sublist, leaving unrestricted coordinates free. The older tests are strict along the path. The current $P$ changes sign and has an isolated simple zero on this path, taking the interval sufficiently short. By §4 the actual current forward values converge uniformly along the path, and the older choices stay strict. They are continuous along the path for small $|c|$. The intermediate value theorem gives (5), and any such roots tend to the chosen crossing by isolation. All prior factors remain separated. This proves access at data crossings.

### 6. Common crossings

Suppose $P$ uses only $s$ and common answers and varies in at least one common answer at $x_*$. Let $j$ be the **largest** common answer index occurring in $P$ as a polynomial. Every choice for computing the common forward list through $a_j$ uses earlier variables only. None of its nonzero candidate factors can be $P$.

First approach $x_*$ from $P>0$ by varying a common answer with nonzero partial derivative, holding $s$ and every other formal forward coordinate fixed. The other factors are separated. Fix any vector of single-pass reverse replies and use this assignment in every baseline repetition. Along this one-sided arc, triangular inversion in the single-pass raw hats gives points on the time diagonal of the Gaussian support with the same strict sign pattern for all steps. The arc extends continuously to its endpoint using the polynomials from that side. All the relevant calculations here and below at the endpoint are **one-sided extensions**. At an actual reverse tie there would be no reason for all the chosen reverse formulas to apply.

At the endpoint choose a supported assignment of the velocity contrast hats given the baseline hats and seeds. Now use the steering proposition of [lazy gaussian fields](training-fields.md#lazy-gaussian-fields) to vary the mean innovations, keeping the baseline and the contrasts fixed. Each $S_q^0$ stays fixed, and every common vector $A_q=(A_{q,l})_{l\ {\rm common}}$ changes by the same arbitrary vector. Indeed the triangular affine map is invertible also on the one-sided boundary. Write $e=\operatorname{sgn}(c)$, fixed on the chosen subsequence. We can make all of the numbers
$$
       \lambda_q=-e\,\left(\nabla_s P(x_*)\cdot S_q^0+
                    \nabla_{a_{\rm c}}P(x_*)\cdot A_q\right)
                    > 1\qquad(0\le q<t)                           \tag{6}
$$
by a sufficiently large fixed common displacement. This uses $\nabla_{a_{\rm c}}P(x_*)\ne0$. The resulting point lifts to a finite standard-coordinate vector $\xi_*$. It lies in the closure of the strict simultaneous pattern just used. Indeed the one-sided arc in the baseline list can be lifted starting at this very point, by adding a linear lift of its baseline differences. There are no extra constraints on the standard coordinates of the extension beyond these baseline choices.

Set $L_m=\sum_{q<m}\lambda_q$, with $L_0=0$. Take a fixed small closed interval $I$ about $L_t$ with left endpoint strictly above $L_{t-1}$. Parametrize the arc near the endpoint by positive $\rho=P(s_0,a_{\rm c}^0)$, using the nonzero derivative in the chosen coordinate. Lift it as above to $\xi(\rho)$ with $\xi(0)=\xi_*$. Put $\rho=|c|u$, $u\in I$. These bounded points approach $\xi_*$ uniformly. On the strict pattern's polynomial extensions, §4 gives
$$
        P(s_m,a_{m,{\rm c}})=|c|(u-L_m)+o(|c|)
                     \qquad(0\le m\le t),                          \tag{7}
$$
uniformly on the interval. Only common answers through $j$ are used on the left. In fact the zeroth-order tuple is the stationary baseline tuple at $\xi(|c|u)$, with $P=|c|u$ exactly. The first-order change is $c$ times the sum of the earlier velocities applied to the gradient at that tuple, whose evaluations converge to the endpoint values in (6). All earlier steps' other factors on the extensions remain separated from zero with unchanged signs.

For every $m<t$ the right side of (7) is positive with margin $\Omega(|c|)$. By induction on the steps the extensions are the actual choices and replies in those earlier steps. To check consistency within a step, every comparison polynomial on the prescribed branches has the prescribed sign by factorization, or is identically zero with its fixed choice. Thus all earlier nonzero gaps have a lower bound by a power of $|c|$, including gaps with repeated factors. In step $t$ the same argument applies through common answer $j$, since no choice in this part uses $P$ as a factor. Consequently the **actual** value of $P$ in this step satisfies (7) and changes sign between the two endpoints. All remaining current forward answers converge to their prescribed target values, uniformly on this interval, by continuity of the forward functions. In detail, the earlier steps converge to their one-sided extension values. Through each subsequent current forward answer the argument tuple and the raw terms converge, and the forward functions at that tuple have their common continuous value even if a choice differs from the extension. The bounded coefficients in the triangular formulas therefore give an $o(1)$ difference from the extended values, successively. Hence every current factor other than $P$ stays separated as well. Apply the intermediate value theorem on $I$ to the current $P$ to obtain (5). This proves access at common crossings, and completes the proof that (2) is a function of $s$ alone almost everywhere.

### 7. Varying the immediately preceding step

We have $Bh_l=0$ on all open cells. Every $h_l$, hence $H$, is invariant under translations along $b$ by continuity and integration along lines. Since $B\Phi=D(s)-H$ almost everywhere, (2) has a continuous representative
$$
           F(s)=H(s,d,a)+\Phi(s,d,a+b)-\Phi(s,d,a).                 \tag{8}
$$
Indeed integrate the identity for $B\Phi$ on almost every unit segment parallel to $b$ and use continuity on the right to remove all dependence on $d,a$. This also includes $b=0$ with $F=H$. Set $d,a$ to fixed constants to see that $F$ is continuous piecewise polynomial. By (5) of [variational reduction](training-fields.md#variational-reduction), it is nonconstant since $(p,b)$ has unit norm and (2) would otherwise be a formal dependence including 1. On some ball $F$ is a polynomial with its gradient bounded away from zero. For example a locally Lipschitz piecewise polynomial with gradient zero on every open piece would be constant by integration on generic lines.

Work at points of uniformly bounded standard norm with every nonzero gap bounded away from zero, and $s_{t-1},s_t$ in a smaller such ball. These exist for all small $|c|$ by convergence of both states to the same initial state, single-pass full support and the argument of §2. Their state difference is $O(|c|)$ there by the uniform polynomial bounds on the update. In the primitive coordinates vary **only**
$$
           a_{t-1}\mapsto a_{t-1}+\lambda b,\qquad
           z_{t-1}\mapsto z_{t-1}+\lambda p .                      \tag{9}
$$
This is allowed since the preceding step has been completed in full, with all its reverse answers. On the given pieces the derivatives at zero of $h_l$ in that step are $Bh_l=0$. Those of $\delta_i$ are
$$
 \partial_{a_i}\left(B\Phi+\sum_l(Bh_l)z_l+\sum_l p_l h_l\right)
                     =\partial_{a_i} F(s_{t-1})=0
$$
as formal derivatives. Likewise the derivative of $g_s$ equals $\nabla F(s_{t-1})$. Here the polynomial identities hold on the indicated open pieces by (8). By (3)–(4) of [variational reduction](training-fields.md#variational-reduction), all the additional terms in the state update involve fixed scalar brackets and constant or unchanged fields. Thus
$$
            \frac{d s_t}{d\lambda}\Big|_0=-c\nabla F(s_{t-1}).
$$
Every older input in $U_c$ has derivative **exactly zero**. The current $d_t,a_t,z_t$ already issued stay fixed in primitive coordinates. Differentiating (1) along (9) and dividing by $-c$ now gives, by the observation of §1,
$$
            o(1)=\big(\nabla F(s_t)+o(1)\big)\cdot\nabla F(s_{t-1}).
$$
The inner error tends to zero by convergence of the current coefficients, bounded polynomial derivatives and (2), (8). The right side is bounded away from zero, a contradiction.

This proves the induction step. Taking the maximum required exponent and shortening the interval for the finitely many steps proves the theorem. $\square$

The power bound need not be sharp. Its use for slowly vanishing rates is that a fixed power of $1/|c|$ costs only a fixed power of the logarithm in the complementary range to [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md).

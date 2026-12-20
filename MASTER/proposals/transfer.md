# From population fields to finite samples

[Master](../../MASTER.md) · **Proposed proof**

These estimates control directions with small Gram pivots and observations supported on few sites.

1. [Weighted transfer](#weighted-transfer)
2. [A lower covariance bound after deleting sparse sites](#sparse-gaussian-observability)

Section and equation numbers are local to each argument.

<a id="weighted-transfer"></a>

## Weighted transfer

Use the reduced program and Gram estimate in [lazy transversality](training-fields.md#lazy-transversality). Repeated names, correlated steps and either sign of the effective rate are allowed. No Gram bound on appended public queries is required.

1. The formal coordinates of a later pass may fold outside a growing core. A Gaussian finite-difference calculation bounds all their comparison terms, with tails controlled using the **training part only** of a direction.
2. A nonzero formal polynomial in a trained pass need not have a bounded-density argument. A uniform coefficient bound on each polynomial after freezing that pass gives sufficient empirical sublevel estimates.
3. At each fixed large width the finite training map has an absolutely continuous law. This identifies the exact gradients of equivalent loss formulas before doing any quantitative comparison to the original grid. It does not require a prior high-probability assertion about ranks at either representation.

### 1. One operator for all rates and programs

Use the standard Gaussian family construction, with normalization one. Begin with the countably generated initial site sigma-field $\mathcal F_0$ containing all initial vector inputs, data draws and auxiliary independent Gaussians needed in the population problem. Take $H_{-1}=\{0\}$, $H_j=L^2(\mathcal F_j)$. At stage $j$ adjoin for each oriented name $o$ independent standard normal coordinates indexed by an orthonormal basis of $H_j\ominus H_{j-1}$, independent of the entire past. Countably many oriented names suffice. Let the enlarged field be $\mathcal F_{j+1}$. On $H=L^2(\bigvee_j\mathcal F_j)$ define $A_o$ as the continuous extension of the linear map sending that basis vector to its associated normal. Orthogonality and density give $A_o^* A_o=I$. Every finite list of $A_o x$ is Gaussian, with covariance $\langle x,x'\rangle_H$ within each orientation. These Gaussian spans are independent of each other and of $\mathcal F_0$. In particular the opposite orientation has a separate independent span. Here and below $x\in H$ is a deterministic element of the space of site variables. Its dependence on site randomness is already represented inside that element.

Define
$$
                  W_o=A_o+A_{\bar o}^*,\qquad
                  W_o^*=W_{\bar o},\qquad \|W_o\|\le2.
$$
Consider a chronological list of site inputs $F_j$, where the next input $x$ is measurable in $\mathcal F_0$ and the earlier Gaussian variables $\widehat g_j=A_{o_j}F_j$. Earlier observed responses and scalar expectation coefficients are allowed. If $y$ is orthogonal to all $F_j$ with $o_j=\bar o$, then $A_{\bar o}y$ is independent of that entire sigma-field and centered. Therefore
$$
 W_o x=A_o x+\sum_{j:o_j=\bar o}\beta_j F_j,\qquad
  \Gamma\beta=(\mathbb E \widehat g_j x)_j,\qquad
  \Gamma_{jk}=\mathbb E F_j F_k                                      \tag{1}
$$
on the earlier opposite list. The adjoint term is unique, also when the coefficients are redundant. The analogous same-side projection of $A_o x$ supplies its correlated Gaussian part and its independent innovation. Formula (1) is precisely Box 1 and Remarks 2.11–12 of [Tensor Programs III](../../resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md) at unit variance. Theorem E.11 there assumes rank stability and supplies no uniform statement for moving small pivots. The proof here uses the population construction itself and a separate finite estimate.

The construction applies also to a joint list of rates and programs sharing initial data and operators, each with its own site recursion. Formula (1) remains unchanged if unused other-program inputs are omitted from its right side, since the orthogonality argument uses only the sigma-field actually generating $x$. The estimate
$$
                        \|W_o(x-x')\|_2\le2\|x-x'\|_2              \tag{2}
$$
is an operator estimate on this same probability space. No pathwise norm for an infinite matrix of independent entries is involved. Permutations of iid repetitions of the data at initialization lift to the full construction. On a stage with a unitary action on $H_j\ominus H_{j-1}$ use the same orthogonal change of Gaussian coordinates in every isonormal family. This preserves the joint law, intertwines $A_o$ and hence its adjoint, and extends the previous action. Permutations of independent fresh matrix names simply permute their families as well. This justifies exchangeability and infinite extendibility at baseline whenever the deterministic rules are the same for each repetition.

### 2. A deterministic estimate on a frozen prefix

Let $0<|c|<c_0$. Use independent standard Gaussian coordinates $z=(z_0,z_{\rm tr},z_{\rm new})$ in fixed dimension, with initial site data $z_0$. The training innovations are $z_{\rm tr}$. The final block is optional. Use a fixed chronological prefix of training with raw Gaussian terms $L z_{\rm tr}$, whose oriented blocks are square, invertible, bounded in norm and satisfy
$$
                 \|L^{-1}\|\le C|c|^{-D}.                          \tag{3}
$$
The initial constant-input calls for trained $W\mathbf1,W^\top\mathbf1$ are among these rows and used only once. The corresponding data calls are included as well. Treat the empirical coefficients as frozen numbers in the deterministic version. At any new continuous query the full list of preceding raw terms will be $A z_{\rm inn}$, $z_{\rm inn}=(z_{\rm tr},z_{\rm new})$, with the training prefix rows $L z_{\rm tr}$. The additional rows can be singular. All row norms and all coefficients in the site recursion are bounded by fixed constants. At a training forward call the coefficients of **previous-step** opposite inputs in (1) are $O(|c|)$, apart from the constant input $\mathbf1$. Contributions of previous updates to a trained multiplication have a factor $c$. In proving the bound for a new input we use these requirements only for preceding responses. The state at the start of a pass equals the initial state plus $c$ times a bounded list of earlier update fields with bounded coefficients.

For a previous training test let $R$ be its tuple of formal forward coordinates $(s,d,a_{<j})$, using the unknowns of that pass only. As a hypothesis, the linear map
$$
                Bz=(s_0,d,\widehat g_{<j}^{\rm pass})
$$
has a right inverse of norm $\le C$. The last entries are the raw **forward** terms in the same pass. Here $s_0$ and $d$ include their appropriate constant-input hats, so a duplicate row must not be included again. At population level this follows from the positive augmented within-pass input Gram at initialization and convergence of the prefix. The initial coordinates in $z_0$ are independent of all the hats. At finite width it follows from convergence of these same Gram submatrices. No right inverse of the full prefix with constant bound is supposed.

Freeze any candidate choices at training maxima on the path to this test, including inconsistent choices. The formal coordinate map then has bounded polynomial degree and bounded coefficients, uniformly in $c$. In particular on these polynomial extensions
$$
                       T(R(z))=Bz+b+cE(z),                          \tag{4}
$$
where $b$ is bounded and constant, $E$ is polynomial with bounded coefficients, and $T$ is unit triangular in its formal coordinates with the same polynomial bounds. Indeed subtract each same-pass opposite prediction $\beta_{kl}h_l$ from the response coordinate $a_k$ using the formal input polynomial in earlier coordinates. Constant input predictions go into $b$. All remaining earlier-step terms carry the factor $c$, including the finite-rank corrections. At the first coordinates $s,d$ only $s$ changes by updates. Hence both $DT(R(z))$ and its inverse have bounds $C(1+\|z\|)^C$. For fixed sufficiently small $\tau>0$, throughout $\|z\|\le |c|^{-\tau}$ the derivative of $Bz+cE(z)$ has a right inverse bounded by a constant, by composing with the right inverse of $B$ and perturbing the identity by less than $1/2$. Thus
$$
  DR(z)\text{ has a right inverse bounded by }C(1+\|z\|)^C
    \quad\text{on }\|z\|\le |c|^{-\tau}.                           \tag{5}
$$
This includes the origin even if it lies outside the chosen piece. Moreover the candidate maps are polynomials with bounded coefficients in the initial variables and the *raw* terms, so changing only $z_{\rm inn}$ by $t v$ changes them by at most
$$
          C |t| (1+\|z\|)^C\|A v\|,\qquad |t|\|v\|\le1 .             \tag{6}
$$
The claim here is for a fixed branch polynomial evaluated at both points, whether or not its whole segment belongs to the branch.

#### The weighted change estimate

Write $\mathcal D$ for the vector of actual training decisions through the available prefix. For every fixed $m$,
$$
 \mathbb E\!\left[(1+\|z\|)^m
        {\bf1}_{\mathcal D(z+t v)\ne\mathcal D(z)}\right]
       \le C_m |t| \|A v\|,\qquad |t|\|v\|\le 1 .                  \tag{7}
$$
In this formula $v$ has zero initial component. Only training coordinates can change the decisions. We can first integrate out $z_{\rm new}$ in the polynomial envelope and work with the initial and training coordinates. In fact the right side can use $\|L v_{\rm tr}\|$ throughout.

For the core, take shells $j\le\|z\|<j+1$ up to the radius in (5), intersecting that ball on the last shell. A first differing decision has the same earlier choices at both endpoints. The corresponding gap is the same polynomial $P$ in the two formal tuples from a common frozen branch. An identically zero $P$ cannot be the first difference. The segment **between the formal tuples** meets $\{P=0\}$, so by (6) the first tuple is in the tube of radius
$$
               C(1+j)^C |t|\|L v_{\rm tr}\|
$$
about this set. The volume of the preimage on the shell is at most $C(1+j)^C |t|\|L v_{\rm tr}\|$. To check this bound, (5) and Cauchy–Binet give a maximal square minor of size at least $C^{-1}(1+j)^{-C}$ at every core point. For a chosen minor append all unused input coordinates to $R$, so its determinant is that minor up to sign. On the set where the determinant bound holds, the multiplicity of this fixed-degree polynomial map is bounded in fixed dimension, as in [rescaled training queries](../theorems/RESCALED_TRAINING_QUERIES.md). One can use the bound on isolated nonsingular roots of each polynomial fiber. The image lies in a polynomial box in $j+1$. Integrate by change of variables using the determinant lower bound and the tube bound of [joint initialization queries](../theorems/JOINT_INITIALIZATION_QUERIES.md) there. For radii exceeding one the whole box estimate suffices. Sum over finitely many minors, branches and tests. Weight by the polynomial envelope and Gaussian density bounded by $C e^{-j^2/2}$, and sum the shells. This gives (7) on the core.

For the tail no submersion or lower density estimate is needed. If $v_{\rm tr}=0$ the decisions cannot change. Otherwise slice in its unit direction with $z_0$ among the perpendicular coordinates. Every candidate comparison restricted to a line is a polynomial of bounded degree or vanishes identically. Thus on the line there are at most a fixed number of partition endpoints where any of the decisions could change. The set of line parameters whose endpoints a distance $|t|\|v_{\rm tr}\|$ apart give different decisions has length at most $C |t|\|v_{\rm tr}\|$. Isolated choices at roots have zero line measure. On the tail $\|z\|\ge |c|^{-\tau}$ the Gaussian density times the envelope is bounded by
$$
            C_m e^{-|c|^{-2\tau}/8} e^{-\|z_\perp\|^2/8}.
$$
Integrate that length bound over the perpendicular coordinates and apply (3). This tail contribution is at most
$$
           C_m |t|\|L v_{\rm tr}\||c|^{-D}e^{-|c|^{-2\tau}/8},
$$
which yields (7). The distinction between $v$ and $v_{\rm tr}$ is needed here. An inverse bound for the full $A$ is unavailable once singular public probes are added.

#### Stein prediction without a nonsingular public Gram

Let $X$ be the next input, either from training or from a finite subsequent sequence of continuous tame site computations and queries. In the latter case evaluate the raw site representations without errors, with all scalar coefficients fixed. Tame functions have polynomial growth and polynomial Lipschitz bounds on balls. These properties persist under fixed-dimensional independent Gaussian integration by integrating a polynomial envelope. On one common training branch all these functions have a Lipschitz bound in the initial and raw variables growing polynomially on balls, as does each candidate training polynomial. On changing branches the values on either side stay bounded by such envelopes. Thus (6)–(7) imply
$$
              \mathbb E|X(z+t v)-X(z)|\le C |t|\|A v\|.             \tag{8}
$$
Changing variables in the Gaussian integral gives
$$
 \left|\mathbb E[(z_{\rm inn}\cdot v)X(z)]\right|
   =\left|\lim_{t\to0}\frac{\mathbb E X(z+t v)-\mathbb E X(z)}{t}\right|
   \le C\|A v\|.                                                    \tag{9}
$$
For each fixed $v$, differentiation of the translated density is justified by the polynomial envelope and Gaussian tails. No differentiation of masks is needed.

There is a further factor $|c|$ in (8)–(9) for a training **forward** input where the raw change is supported on earlier-step hats, excluding the constant hats used as initial state. Indeed the initial state, current fresh data and current raw hats then remain fixed. A prior branch change can alter a current starting state only through its factor $c$. It can alter a previous-step term in the current forward formula only through its prediction coefficient $O(|c|)$ or through the update factor $c$. Within the current pass every local forward operation is continuous tame, even across a maximum. Consequently a direct induction through the current forward formulas bounds the pointwise difference by
$$
 C |c|(1+\|z\|)^C
 \left(|t|\|L v_{\rm tr}\|
      +{\bf1}_{\text{some earlier-step decision differs}}\right).
$$
Integrate using (7). This argument does not assign a small jump to a reverse input, for which (9) alone is used.

### 3. Closing the population coefficient induction

Before computing the current response assume the earlier raw hat Gram lower bound $|c|^{D'}$, allowing the power to grow with the fixed prefix. Write $L$ for the chronological square root of that Gram, respecting orientations, including single constant-input hats where appropriate. It obeys (3). In (1) select one earlier opposite coefficient $l$. Use $v=L^{-1} e_l$. The left side of (9) is the absolute value of that coefficient, since $v^\top z_{\rm tr}=e_l^\top(LL^\top)^{-1}\widehat g$. This gives a uniform bound, and at a forward call the stated $O(|c|)$ bound for earlier-step hats. This calculation needs the **previous** full Gram only. Bounds (4)–(5) for the tests preceding the new input involve only the previous forward response coefficients, so no estimate is circular.

The candidate site formulas have uniform polynomial envelopes in the raw terms and initial variables at each finite step. Hence all fixed moments are bounded. The within-pass hypothesis on $B$ used in (4) follows inductively by comparison to a single pass at zero rate. There the formal independence of retained inputs including the constant gives positive raw Gram pivots as in [initial reverse pass](../theorems/INITIAL_REVERSE_PASS.md), since each new raw coordinate has a fresh Gaussian component at a positive pivot and the new preactivation law has full density on the formal space. Earlier passes can be ignored in analyzing a single pass at zero rate by §1. In the joint construction the $L^2$ estimate (2) passes convergence of an input to the response, since old update factors have bounded moments and are multiplied by $c$. Interpolate with higher moment bounds for convergence in every finite $L^p$. Products and maxima transfer convergence by polynomial bounds. A first difference in a mask has probability tending to zero because the limiting candidate gap is either a formal identity with a fixed decision on that branch or nonzero almost surely under the full single-pass law. Hölder and bounded moments then transfer every finite $L^p$ convergence for reverse fields too. This proves convergence of the within-pass Gram submatrices through each available input, including the current one before its response is evaluated. Quantitative rates are unnecessary for this part.

For locked forward difference quotients the following extra observation is useful. Suppose corresponding earlier within-pass inputs have $L^2$ differences $O(|c|)$ from baseline, with differences divided by $c$ bounded in all fixed moments. The answer and raw hat differ from their baselines by $O(|c|)$ in $L^2$ by (2) and the isometry. The raw difference is Gaussian and therefore has this bound in every fixed $L^p$. Remove prior-step coefficients of size $O(|c|)$ and the finite-rank corrections from the answer. All coefficient differences on the within-pass opposite input list, including its constant, are then $O(|c|)$ by the uniform within-pass Gram inverse and subtraction of the two representations (1). Thus the full answer difference has every fixed $L^p$ bound $O(|c|)$. For a continuous piecewise polynomial next input the difference quotient converges in $L^2$ to the branchwise differential once the preceding differences do. Indeed off small neighborhoods of the candidate zero sets use polynomial differentiation and convergence, and on the neighborhoods use bounded higher moments of the Lipschitz difference quotient and probabilities tending to zero. The update terms use mere convergence of the possibly discontinuous gradients. This verifies the first-variation estimates for the joint Gram estimate, separately from the existence of the claimed transverse velocity directions.

### 4. Uniform sublevels for the finite training induction

Now assume all retained training population Grams have the required power lower bounds, and work in the range $|c|>b^{-C_*}$, where $b=\lceil\log_2(n+1)\rceil^2$. A sublevel issue arises because at later passes the trained state need not have a globally bounded density. One can avoid that assumption.

For every nonzero formal comparison polynomial $P$ and every frozen prefix branch, $P\circ R$ as a polynomial in the independent Gaussian coordinates has some coefficient bounded below in absolute value by a **uniform positive constant**. Indeed the degrees are fixed and the coefficients of $R$ uniformly bounded. The right inverse for $DR(0)$ is uniformly bounded by (5) on every frozen extension, including inconsistent ones. Were the assertion false, a subsequence would converge coefficientwise to a polynomial $R_*$ submersive at zero with $P\circ R_*\equiv0$. Its image contains an open set, impossible. This argument applies separately to each fixed nonzero $P$.

For completeness, a real polynomial of degree at most $D\ge1$ in fixed dimension $d$ with a coefficient of absolute value at least $\kappa>0$ satisfies
$$
 \operatorname{vol}\{z\in[-B,B]^d:|P(z)|\le t\}
      \le C_{D,d}(2B)^d (t/\kappa)^{1/(dD)},\qquad B\ge1 .          \tag{10}
$$
Rescale to the unit box, which retains the coefficient lower bound. In one dimension a set of relative length $p>0$ supplies $D+1$ points separated by at least $p/(2D+2)$, by greedy deletion of intervals. Interpolation bounds every coefficient by $C_D p^{-D}$ times the supremum on the set. In dimension $d$, a set of relative volume $p$ has base measure at least $p/2$ in relative units of fibers with relative length at least $p/2$. Bound each coefficient in the last variable along these fibers by the univariate result, and use the induction result on those coefficients in the other variables. This bounds every coefficient by $C_{D,d} p^{-dD}$ times the supremum on the set and gives (10). Thus the probability of a small candidate gap at a reference site on the Gaussian box is bounded by a fixed power of the tolerance times a polynomial in $b$. Identically zero formal tests are always assigned their prescribed canonical choices.

#### The empirical training recursion

Use the Gaussian exposure (1) in [adaptive queries with comparisons](../theorems/ADAPTIVE_QUERIES_WITH_COMPARISONS.md), with normalized inner product $[x,y]=x^\top y/n$. Use the same iid standard Gaussian columns $g_l^0$ for the finite and population recursions. The population reference is evaluated independently at the sites using the rate $c$ at this width. For each retained call $l$, $H_l$ denotes the empirical unit input remainder. Let $x_t=\sum_{r\le t,r\parallel t}\alpha_{tr}H_r$, using the convention for orientations in that lemma. Set $s_{rl}=[g_r^0,H_l]$ for $l<r$ opposite, of size $\widetilde O(n^{-1/2})$ by conditional Gaussian tails. Use $g_r=g_r^0$ without empirical shifts. The exact representation of a training response is
$$
 Y_t=\sum_{r\le t,r\parallel t}\alpha_{tr}g_r^0
                   +\sum_{r<t,r\perp t}\beta_{tr}x_r,
$$
where by (4) of that lemma the coefficients solve
$$
 \sum_{r<t,r\perp t}\beta_{tr}\alpha_{rl}
     =[g_l^\perp,x_t]-\sum_{l<r\le t,r\parallel t}\alpha_{tr}s_{rl}
     =[g_l^0,x_t]+\widetilde O(n^{-1/2})                            \tag{11}
$$
for each earlier retained opposite $l$. Here $g_l^\perp$ removes the earlier opposite projections. The last error estimate uses bounded empirical second moments. Throughout the training prefix the square triangular system is invertible on the good sets with inverse bounded by a fixed power of $|c|^{-1}$. The same holds for the population system, with $\alpha$ replaced by the chronological Gram square root and right side $\mathbb E[z_l X_t(z)]$. This last assertion is exactly (1) in standardized coordinates.

The induction gives empirical $L^2$ errors $O(n^{-\gamma})$ for some positive $\gamma$ permitted to decrease at each stage, uniform polynomial envelopes at the sites in their iid Gaussian vectors, and the same inverse-power comparison on all scalar coefficients. Indeed for the reference fields any fixed list of moments, comparisons and inner products concentrates on the Gaussian boxes of radius $b$ with error $\widetilde O(n^{-1/2})$ by bounded-variable concentration, with failure smaller than every fixed inverse power using sufficiently large fixed logarithmic factors. The omitted Gaussian tails have the same negligible size. When a comparison is needed, previously compared coordinates with empirical $L^2$ errors at most $n^{-\gamma}$ have pointwise errors at most $n^{-\gamma/2}$ except on a fraction $O(n^{-\gamma})$. On the boxes a first differing choice therefore requires a nonzero candidate with reference absolute gap $\le n^{-\gamma/3}$ for large $n$. By (10) and concentration of the iid indicators, all such gaps occupy an inverse-power fraction of the sites. Multiplying by the polylogarithmic maxima still gives inverse-power empirical $L^2$ errors. This covers finitely many masks and arithmetic stages. Current input errors and bounded moments yield inverse-power Gram errors. The Cholesky factors and the solves in (11) incur at most polylogarithmic amplification, since the current population pivots are bounded below by powers of $|c|$ and the schedule is fixed. Thus the current training query is retained and its representation coefficients have the claimed comparison. All stopping checks can use the estimates for the preceding data, intersecting success events only after the sequential coupling. This proves the induction. It also proves bounded empirical moments of every required fixed order.

In particular the accuracy of $\beta$ is much smaller than $|c|$, since we are in $|c|>b^{-C_*}$. Therefore the empirical training prefix satisfies all the hypotheses for the weighted estimate of §2 with fixed constants, including the gain on earlier-step coefficients, the bound (3), and the within-pass bound for $B$. The raw terms of this empirical representation are based on the original iid innovations. Freezing empirical coefficients after realization is harmless for the deterministic estimate (9).

### 5. Appending public calls with arbitrary pivots

Here is a weighted version of [Continuous queries after comparisons](../theorems/ADAPTIVE_QUERIES_WITH_COMPARISONS.md#continuous-queries-after-comparisons). Append any fixed number of actual queries on the original normalized matrices, allowing continuous tame site functions and bounded global scalars between them. Arbitrary fixed empirical averages of fields may be used. Scalar coefficients of averages that appear in the site functions must stay bounded on bounded empirical moments, including the positive pivot caps in (4)–(5) of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md). Trained products are included by using their finite list of rank corrections. No new discontinuous tests are introduced. Continuous maxima, products, sums and the indicated private reference integrations are allowed.

Use all the iid innovation columns unchanged. An appended call is retained when its input is actually independent of the earlier same-side inputs. The sought answer representation through appended calls is
$$
 Y_t=\sum_{r\le t,r\parallel t}\alpha_{tr}g_r^0
              +\sum_{r<t,r\perp t}\beta_{tr}x_r+e_t,\qquad
 |\beta_{tr}|\le C,\qquad \|e_t\|_{2,\mathrm{emp}}\le\widetilde O(n^{-1/2}).
                                                                    \tag{12}
$$
Allow skipped rows in the second sum. Earlier $\beta$ values need not be changed. Suppose this has been shown through the preceding response. Dropping errors recursively and freezing actual scalars in all site functions gives a representative $X$ of the next input. It has a polynomial envelope in the iid site coordinates with constant coefficients, since the frozen scalars and previous prediction coefficients are bounded. In particular the representative has bounded empirical moments by concentration of fixed powers of these iid variables. All propagated errors have empirical $L^2$ size $\widetilde O(n^{-1/2})$, hence maximum size at most polylogarithmic by the elementary $\sqrt n$ inequality. This justifies the tame Lipschitz propagation and gives bounded higher empirical moments for actual fields as well, by multiplying the squared errors by powers of their maximum. Consequently each current $\alpha$ is bounded because the actual input norm is bounded. Scalar averages entering subsequent representatives are bounded for the same reason.

Let $w_l=[g_l^0,x_t]$ for earlier retained $l\perp t$. Uniformly in all choices of the frozen coefficients and any retention pattern one has
$$
                  w_l=\mathbb E[z_l X(z)]+\widetilde O(n^{-1/2}).     \tag{13}
$$
The representative error gives the first replacement by Cauchy–Schwarz. For the empirical estimate use the fixed-function corollary of [empirical laws with predictable shifts](../theorems/EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS.md) with zero shifts, on the iid Gaussian site boxes. On the finitely many training branch regions the frozen training values are polynomials with bounded coefficients. The rest comprises tame site functions, Lipschitz with polynomial bounds in the arguments and all bounded parameters on those boxes. Multiplication by $z_l$ has the same property. Every training branch region is a fixed-format set, allowed as an arbitrary multiplier in the corollary. The expectation outside the box is negligible by polynomial growth. This argument handles the fact that choices of $\beta$ in earlier approximate representations can depend on the full sample.

For vectors $v$ supported on earlier retained opposite innovation columns, let $A$ be the preceding coefficient matrix $\alpha$ restricted to these columns. Only the rows $r<t,r\perp t$ contribute, including skipped rows. The training block of this full map is the same as in §4. By (9) and (13),
$$
                    |v^\top w|\le C\|A v\|+\widetilde O(n^{-1/2})\|v\|.
                                                                    \tag{14}
$$
Separate $w$ from the compact convex sum $A^\top B_C+B_{\widetilde O(n^{-1/2})}$ of images of Euclidean balls. The support inequality (14) proves membership, giving a coefficient vector of norm at most $C$ such that $w=A^\top\beta$ up to Euclidean error $\widetilde O(n^{-1/2})$. As in (11), replacing $w$ by the exact expression with $g_l^\perp$ and the $s_{rl}$ corrections costs only that much more. By the exposure identity the remaining discrepancy in $Y_t$ is a combination of the earlier retained $H_l$ with those error coefficients. Their empirical orthonormality gives precisely (12). This works also when the current query is skipped. Thus the induction uses no lower bound on a public pivot.

The conclusion gives polylogarithmic maxima, **constant** bounds on any prescribed fixed empirical moments, and the needed bounded scalar averages on events with superpolynomially small failure. The bound in (14) has a constant multiplying $\|A v\|$, which is stronger than the unweighted ball bound from “Continuous queries after comparisons”. There is no factor growing like a power of $b$ in this term.

### 6. Exact fixed-width gradient equivalence

Suppose the compressed and original objectives agree for **all** current numerical parameters and data at each width. This means the actual scalar, restoring the known fixed normalization for a row product. Each is a finite composition of polynomial operations and maxima after expanding the real matrix operations. The constant-input state coordinates $u=W\mathbf1,v=W^\top\mathbf1$ of any compressed representation must be substituted as functions of the original parameters here.

At every fixed sufficiently large $n$ the current parameter and full data list of the original real trajectory has a law absolutely continuous with respect to Lebesgue measure. Indeed freeze every earlier maximum, including every site. The resulting map from the original parameter and data space to the current such space is polynomial. By the quantitative invertibility at zero of [Freezing the training comparisons](../theorems/RESCALED_TRAINING_QUERIES.md#freezing-the-training-comparisons), for each such freezing the Jacobian determinant is a nonzero polynomial for all sufficiently large $n$. Hence the critical set is null. Off that set the local inverse theorem and a countable patch covering imply that the preimage of a null set is null. The actual map agrees on each choice region with the corresponding polynomial map. A finite union at this width proves the claim. No estimate on the number of these regions or rank condition on the compressed trajectory is needed.

At every parameter point off a finite union of zero sets of nonzero **full-variable** candidate polynomials, both scalar formulas are locally polynomial and every admissible freezing at a tie gives their common derivative. Earlier strict choices persist near the point. Any tied gap there vanishes identically on its candidate polynomial extension after the full substitutions. Thus either choice on that branch persists as a valid expression for the scalar in a neighborhood, inductively. The reverse procedure with a chosen tie rule differentiates exactly such a polynomial, including the chain rule through $u,v$ in the compressed version. The two scalar functions agree on a neighborhood, so their derivatives in the **original** variables agree. Applying this along the original trajectory by absolute continuity at each step proves equality of the two real parameter trajectories almost surely. This precedes all microscopic rank or grid analysis. It does not assert equality of individual adjoints or of the two rounded programs.

#### Returning to the original branches

On the compressed exact trajectory each normalized trained matrix is its initial operator plus a fixed list of $c\,a b^\top/n$ terms whose factors have bounded empirical moments and polylogarithmic maxima. Thus the spectral change is $O(|c|)$, and vector and row changes are $O(|c|)$ in every required empirical norm. Append **all original individual forward passes** at their respective saved parameters, and any ordinary inference and public reference calculations needed. These are allowed by §5, since the forward expressions use continuous maxima and the same initial matrices plus known rank corrections. Original reverse calls are unnecessary for this extension.

At $c=0$ each separate original forward pass has its individual retained Gram bounds and empirical moments by [initial reverse pass](../theorems/INITIAL_REVERSE_PASS.md), applied as a separate event on the original initial matrices. For public calculations use the untrained public basis and concentration of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md). On the appended actual calls §5 gives bounded empirical moments of any prescribed fixed order. Compare each call to its own initialization baseline on the same underlying matrices. Tame site operations transfer $o(1)$ differences in the required empirical norms by Hölder and bounded higher moments. Matrix products transfer $o(1)$ empirical $L^2$ errors by the initial spectral bound and the $O(|c|)$ rank corrections. Interpolate with higher bounded moments to obtain $o(1)$ for each fixed power. Scalar averages transfer by the same estimates. For integrated fields use the joint empirical and independent Gaussian norms and Jensen. This is a finite induction requiring a sufficiently long finite list of powers from the start. It avoids the invalid estimate $|c|\operatorname{poly}(b)=o(1)$ at arbitrary slow rates.

Thus all original retained **individual** forward Grams retain a fixed lower bound. No such span contains a coordinate vector, since the bounded inverse Grams and polylogarithmic maxima give projection diagonals at most $\operatorname{poly}(b)/n$. The positive caps in the private reference construction are inactive with slack by the same comparison. Apply [Freezing the training comparisons](../theorems/RESCALED_TRAINING_QUERIES.md#freezing-the-training-comparisons) to the original trajectory for microscopic gaps and discrete transfer. This supplies the negligible probabilities at the specified precision which mere absolute continuity does not give.

#### Padding and bounded known rank factors

The moment bounds from compressed training refer to **compressed** rank factors. Those estimates alone need not bound uncompressed reverse adjoints. One can avoid relying on such an inference.

Use the original gradient computation and its microscopic estimate just proved for transfer from the actual discrete architecture to the original real trajectory. For Gaussian conditioning and replay use the mathematically equivalent **compressed** real training schedule with protected ties and public padding. The same microscopic estimate applies to compressed forward tests. Indeed use the slicing proof of [Freezing the training comparisons](../theorems/RESCALED_TRAINING_QUERIES.md#freezing-the-training-comparisons) with the preceding frozen training maps of the **original** computation and the current compressed forward pass. By exact trajectory equivalence this tests the relevant numerical points. In the current formal coordinates include $u,v$ as the initial pair of constant-input calls of their matrix. At each fixed site $i$ the same triangular variations as in that proof apply to them and to all retained compressed forward calls. Their inputs in each orientation have Gram least eigenvalue bounded below by a power of $|c|$ and polylogarithmic maxima by §4, so their projection diagonals are at most $\operatorname{poly}(b)/n$. For this formal test these are instantaneous products in the current parameters, even if in the simulation they are computed as initial products plus known corrections. A variation proportional to $(Qe_i)H^\top$ in the oriented matrix changes the current coordinate nontrivially and leaves all earlier answers unchanged to first order, with $H$ the same-side input residual and $Q$ projecting off earlier opposite inputs. This handles the apparent overlap of $W\mathbf1$ and $W^\top\mathbf1$ at one site.

Hence for a nonzero compressed formal comparison the polynomial in current parameters on each realized freezing is nonzero. The coefficients retain the fixed rational and $\sqrt n$ height bound of that lemma if the compressed formulas use fixed rational identities, sums, products and the stated normalizations. The preceding original frozen map retains its invertibility at zero. On any line the preceding original decisions and current compressed candidate decisions split into only polynomially many intervals, since the number of stages is fixed and the tests have bounded degree. The same microscopic estimate follows by that proof. The a.s. identification of the current point is done **before** the sublevel argument. The sliced program can always be original past followed by compressed current, even at exceptional points on a line.

Run the padded simulation of the compressed public schedule as in [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md). On good exact data the comparison gaps stay on the same side of the tie threshold, because padding errors amplify by at most a polynomial in $n$ at fixed stages, and the scale $2^{-\lfloor b^{3/4}\rfloor}$ times any polynomial is much smaller than $2^{-\lfloor b^{3/5}\rfloor}$. The protected choice is the canonical real tie. The same reasoning applies to the guarded numerical runs as in [initial reverse pass](../theorems/INITIAL_REVERSE_PASS.md). The public rank factors retain their moment bounds with slack, and the estimator obtains these factors by replay. For $c\,a b^\top/n$ use bounded Euclidean factors $\sqrt{|c|/n}\,a$ and $\operatorname{sgn}(c)\sqrt{|c|/n}\,b$. The known term of the initial conditional operator also has bounded factors by the spectral estimate of (7)–(8) in [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md). The number of appended calls and padding coordinates is fixed and their pivots in the enlarged space have the usual explicit padding bound.

Only the **analysis** needs to append the complete original forward schedules to establish the original rank assertions. The estimator can expose just compressed training and the required public inference calls. A high-probability assertion on the larger analytic coupling remains valid for the corresponding marginal. For an implementation using training-draw advice, the advice and completion of pruned inputs concern the original finite circuit. Replaying a different fixed real calculation on the reconstructed draws is legitimate by the Gaussian coupling and terminal model comparisons just proved. The resulting known terms, site bounds, private pivot estimates and guarded computation are the training data needed in the final stages of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md) and [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md). These transfer estimates alone make no claim about a stronger advice-free or half-budget bound.

### Scope

The uniform comparison, finite transfer and real equivalence arguments above assume the stated algebraic compression and the power lower bounds on the training prefix Grams. They do not supply the missing new pivots. No rank-stable master theorem has been applied to a rate-dependent sequence of degenerating Gram matrices.

<a id="sparse-gaussian-observability"></a>

## A lower covariance bound after deleting sparse sites

We consider a single inference run after arbitrary scalar-free lazy training, including maxima and use of either orientation of every square matrix. Conditioning on the training and public observations can produce normalized frame vectors concentrated on one site. The covariance bound below holds for such frames. It also allows the deleted sites to be chosen using the whole model.

The main inputs for training are [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md) and §§1–4 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation). We use the training and public estimates proved there, independently of their coefficient algorithm. Section 4 conditions on the training history alone in the slow range.

### 1. Statement

Write $n=N$, $\epsilon=n^{-1/2}$, $b=\lceil\log_2(n+1)\rceil^2$, $\widetilde O$ for fixed powers of $b$, and $\nu$ for negligible quantities $O_A(n^{-A})$ for every fixed $A$. Work on the ideal Gaussian coupling with the public calculation of (4)–(8) in [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md), using the actual trained parameters with the padded queries specified in the training results above. The model matrices act on $n'=n+O(1)$ coordinates, independent extra Gaussian rows and columns at initialization, and zero extension of the corrections. Keep the normalization by $n$. Use $W_o$ for the actual trained normalized operator in orientation $o$, so $W_{\bar o}=W_o^\top$. Write
$$
        [u,v]=n^{-1}u^\top v,\qquad \|u\|_2^2=[u,u].
$$
For a site field $g_i$ also depending on independent private arguments $z$, let $P_i$ integrate over those standard normal arguments, $g^\circ_i=g_i-P_i g_i$, and set
$$
        \|g\|^2=n^{-1}\sum_i P_i|g_i|^2 .
$$
Use one list of **private basis** queries, indexed chronologically by $j$, model and fresh. On ordinary sites their reference inputs and answers are
$$
 h_j,\qquad R_j=r_j+y_j,\qquad
 r_j=\sum_{\ell<j,\ o_\ell=\bar o_j}m_{j\ell}h_\ell,\qquad
 m_{j\ell}=n^{-1}\sum_i P_i(h_j y_\ell).                         \tag{1}
$$
Here $y_j$ is a new independent private normal, $h_j$ depends only on the earlier private arguments and public data, and the inputs have unit Gram in the above site norm within each oriented name. For model calls $P_i h_j=P_i R_j=0$. The private pivot caps are inactive with slack on the good events. On extra sites put $h_j=0$, $R_j=y_j$ for model queries and use no fresh queries. Write $o_{\rm out}$ for the summand giving the inference scalar, including the row entry in a row product, with zero extension. This note concerns mean and row outputs. Direct scalar terminal cases can be treated separately.

Let $I$ index the private model calls, let $J$ index pairs $j>\ell$ with $o_j=\bar o_\ell$, including private fresh pairs, and write
$$
        C_{j\ell}=(h_\ell R_j-R_\ell h_j)^\circ .
$$
For fresh pairs this is zero on the extra sites. For any real $\alpha$, real $q\in\mathbb R^J$ and **arbitrary** arrays $p_j\in\mathbb R^{n'}$ for $j\in I$, set
$$
 \mathcal E(\alpha,q,p)
 =\alpha o_{\rm out}^\circ+\sum_{(j,\ell)\in J}q_{j\ell}C_{j\ell}
                 +\sum_{j\in I}\big(p_j R_j-(W_{\bar o_j}p_j)h_j\big).
                                                                    \tag{2}
$$
Products of site arrays and fields are pointwise. For a subset $D$ of sites use $P_D$ for the coordinate projection, distinguished from private integration by its set subscript.

**Theorem.** For any fixed $0<\tau<1$, outside probability $\nu$ on the public Gaussian construction of a regular scalar-free lazy architecture, there is a simultaneous bound
$$
      \|P_D\mathcal E(\alpha,q,p)\|
       \ \ge\ b^{-C}\left(|\alpha|+|q|+\sum_{j\in I}\|p_j\|_2\right)    \tag{3}
$$
for every deletion $B=[n']\setminus D$ containing the extra sites and of size $\le n^{1-\tau}$, and all coefficients above. Constants and the sufficiently large width need only depend on the architecture, its rate sequence and $\tau$. If a private list is empty omit its terms. The probability statement is about all the underlying model variables. When $p_j$ is restricted to the publicly exposed opposite input frame, $W_{\bar o_j}p_j$ is known and (3) on these subspaces is a condition on the public record alone.

In particular with an empirically orthonormal opposite frame in each model call, take one score for each public constraint, one for each $C_{j\ell}$ and one for $o_{\rm out}^\circ$, each scaled by $\epsilon$ in the site sum. Their covariance **from the sites of $D$ alone** has least eigenvalue at least $b^{-2C}$ under the independent reference law. No incoherence bound or lower bound on the nontrivial training pivots is required at fast rates.

### 2. Backward elimination and the regular readout

On a field supported on $D$, for $j\in I$ descending compute
$$
       d_j=(P_i(g_i y_j))_i,\qquad
       g\longleftarrow g-d_j R_j+(P_D W_{\bar o_j}d_j)h_j .        \tag{4}
$$
All $d_j$ are supported on $D$. Let $\mathcal L_D$ be the resulting linear map. Each step and each intermediate $d_j$ have operator norms $\widetilde O(1)$ on the good events, by Cauchy-Schwarz, the uniform conditional moment bounds at each site and bounded matrix operator norms. The whole map and its recorded coefficients have the same bound. We have measured $d_j$ in empirical norm. This applies also to the auxiliary calculations below with capped site data.

If $p_j$ are supported on $D$, then $\mathcal L_D P_D\mathcal E(0,0,p)=0$, and the recorded $d_j$ are precisely $p_j$. Indeed $P_i(R_j y_j)=1$, $P_i(h_j y_j)=0$, and all preceding queries use no $y_j$. Subtracting the latest term leaves the earlier ones unchanged. Hence it suffices first to show
$$
 \|\mathcal L_D P_D\mathcal E(\alpha,q,p)\|^2
     \ge c_0\left(|\alpha|^2+|q|^2+\sum_{j\in I}\|p_j\|_2^2\right),
                 \qquad p_j=P_B p_j,                              \tag{5}
$$
for a constant $c_0>0$. The general conclusion follows by applying the operator and the coefficient bounds to (2), decomposing $p=P_B p+P_D p$. In particular the $P_D p$ part is bounded by the recorded coefficients of (2) minus those recorded from the $P_B p,\alpha,q$ part. In bounding the latter before (4), use (2) only on $D$ and the spectral bound.

First consider $p=0$ at the untrained population. Use the fixed untrained public and private basis construction of [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md) for (1), and the Hilbert space population operator of [the Hilbert site operator](training-fields.md#hilbert-site-operator) for the public calls. Denote by $g_0(\alpha,q)$ the result of (4) starting from $\mathcal E(\alpha,q,0)$ at this population, without deleting any sites. All public calls in (4) are continuous tame site expressions in the available public data, including fixed private integrations. A new public call can be orthogonalized against the preceding public inputs of its orientation. Zero residuals are pointwise identities by the continuity and full support in the public independent innovations, so use exact reassembly. Nonzero remainders have fixed positive pivots. New independent public innovations arise for the retained calls by the adjoint formula of the Hilbert site operator. This construction is valid jointly for all finitely many coordinate choices of $(\alpha,q)$, thereby also for all linear combinations. The reference map from all independent public and private innovations to all basis answers is triangular with unit diagonal, including private answers computed with (1) using their own earlier private list. The added public calculations do not change any earlier marginal laws.

We claim $g_0(\alpha,q)=0$ implies $\alpha=q=0$. If the residual vanishes, the starting field equals a linear combination of public terms in (2) with coefficients the already calculated $d_j$. Every function is continuous in the independent site normals, so this identity holds on the whole formal space. For every numerical choice of the model and fresh variables at any width, run the untrained **fixed-coefficient** public and private calculations, including the extra public answers in (4). For a retained basis answer use the actual matrix result, defining its formal innovation as that result minus its translation. Skipped combinations remain identities at these arguments. Therefore the scalar summand at each site is the prescribed inference summand, and each transposition difference $h_\ell R_j-R_\ell h_j$ has zero sum, as does each public difference $d_j R_j-(W_{\bar o_j}d_j)h_j$. The $P_i$ terms subtracted in centering are functions of the public data alone. Consequently if $\alpha\ne0$ the actual scalar is independent of the fresh variables for **all** numerical model inputs. This contradicts [regular](../definitions/REGULAR.md). Indeed on the coupled polynomial boxes the clipped grid inference differs negligibly from its continuous real counterpart on the same trained model inputs by the fixed-depth continuous arithmetic bound, giving $V_n=\nu$ under this identity.

Now $\alpha=0$. In the relation with the public coefficients, take the latest remaining call $j$ and extract the coefficient of its independent $y_j$ before any site integrations. This gives
$$
          \sum_{\ell<j,\ o_\ell=\bar o_j} q_{j\ell}h_\ell
                               -\mathbf1_{j\in I}d_j=0 .
$$
For model calls the $h_\ell$ are privately centered and $d_j$ is public, so the public coefficient is zero. In either case the $h_\ell$ are orthonormal for the oriented name. All indicated coefficients vanish, and iteration proves the claim. In particular
$$
              \|g_0(\alpha,q)\|^2\ge c_1(|\alpha|^2+|q|^2)          \tag{6}
$$
for some fixed $c_1>0$.

### 3. An isometry for the extra Gaussian inputs

Here is a second population computation on the same space. Append initial centered jointly Gaussian public site variables $a_j$ for $j\in I$, independent of the baseline seeds and all Gaussian hats, with covariance $\Lambda_{ij}$ zero unless $o_i=o_j$. Singular covariance is allowed. Use the Hilbert operator $W_o=A_o+A_{\bar o}^*$ with the enlarged seed space. In the baseline calculations all hats and inputs can still be taken as before, since their joint law remains unchanged. All private arguments are integrated independently of this enlarged site.

Apply (4) in this population to the initial field $g=\sum_{j\in I}a_j h_j$. Let
$$
  f_{ij}=P(h_i y_j),\qquad
  \eta_j=W_{\bar o_j}d_j,\qquad
  \widehat\eta_j=A_{\bar o_j}d_j
                   \quad(i,j\in I).
$$
Here $P$ denotes private integration, and $f_{ij}=0$ for $i\le j$. We assert that
$$
 \begin{split}
 d_j&=\sum_{i>j,\ i\in I}(a_i+\widehat\eta_i) f_{ij},\\
 \eta_j&=\widehat\eta_j+
            \sum_{i>j,\ o_i=\bar o_j}m_{ij}d_i .                    \tag{7}
 \end{split}
$$
The hats $\widehat\eta_j$ form a centered jointly Gaussian family independent of the baseline public site variables and of $a$. They have covariance $\langle d_i,d_j\rangle$ within an oriented name and zero otherwise.

For the induction suppose these facts proved for the later calls. In the current expression for $g$, terms $m_{ki}d_k h_i$ from $\eta_i h_i$ for $k>i>j$ opposite cancel those from $-d_k r_k$. Terms in the translations involving only $h_i$ with $i\le j$ make no contribution to $P(g y_j)$. The subtractions $-d_k y_k$ with $k>j$ also make none. This proves the first line. In particular $d_j$ has conditional mean zero given the baseline public site data, hence is orthogonal to every baseline public input. Therefore its new hat is independent of all baseline hats and seeds and of $a$, with the asserted joint Gaussian covariances by isometry. For the adjoint term test against an arbitrary public Hilbert vector $x$ and use
$$
 \big\langle x,A_{o_j}^* d_j\big\rangle
       =\sum_{i>j,\ o_i=\bar o_j}\mathbb E[f_{ij}]\,\langle x,d_i\rangle .
$$
Indeed $A_{o_j}x$ is jointly Gaussian with the baseline hats and the later new hats, independent of the initial seeds including $a$. Project it on the span of the baseline hats first. That part contributes zero by the first line of (7). The orthogonal remainder is jointly independent of the baseline data together with the later new hats, in the sense that the joint vector consisting of this remainder and the later new hats is independent of the baseline data. Its covariance with $\widehat\eta_i$ is $\langle x,d_i\rangle$ precisely for the matching orientation, and zero otherwise. For these matching pairs $\mathbb E[f_{ij}]=m_{ij}$. This proves (7), starting also the induction when the later lists are empty.

All translation terms cancel in the final expression
$$
 g_{\rm end}=\sum_{j\in I}(a_j+\widehat\eta_j)h_j-\sum_{j\in I}d_j y_j .
$$
The second sum is the orthogonal projection of the first onto the mutually orthogonal spaces of public coefficients times $y_j$, by (7). The first sum has squared norm $\sum_{j\in I}(\Lambda_{jj}+\|d_j\|_2^2)$, by independence of the new Gaussian family from baseline and private fields, vanishing cross covariances between different orientations, and the unit Gram of the $h_j$ within each orientation. We obtain the exact identity
$$
      \|g_{\rm end}\|^2=\operatorname{tr}\Lambda,\qquad
      \langle g_{\rm end},g_0(\alpha,q)\rangle=0 .                 \tag{8}
$$
The cross term vanishes by centering conditional on all baseline and private arguments. In particular late transpose predictions do not diminish the norm coming from a sparse perturbation of an earlier public constraint.

### 4. Isolating the Gaussian blocks

Fix $\tau$. We first work with the unpadded training computation, leaving all model matrices enlarged by independent Gaussian entries. The unpadded corrections are extended by zero. In the public calculations of (4)–(5) of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md) one may first omit the extra padding on the inputs and then restore it at the end. The estimates cited below give negligible perturbations of all local public data, empirical coefficients and operator norms under this change. The assertion (3) on all directional arrays is insensitive to these perturbations, as specified in §6.

Denote the enlarged initial matrix by $W^0$ and the trained one by $W$. We use two ranges, with $C_*$ chosen sufficiently large. Throughout, all exceptional events have probability $\nu$.

* If $|c|\le b^{-C_*}$, use the initial pair of operators $W^\flat=W^0=\epsilon G$ for computing the independent blocks. Here $c$ is the implemented effective learning rate. The actual trained operators differ by at most $b^{C_2}|c|$ in operator norm, by [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md). In this range below, we will also use the untrained fixed-coefficient public calculation of §2 for the comparison with sparse blocks.
* If $|c|>b^{-C_*}$, condition just on the **training history**, before all inference public queries. Use $W^\flat=W$. The Gaussian conditioning formula and §§1–3 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) give
$$
               W^\flat=K+\epsilon Q_L G Q_R,                        \tag{9}
$$
independent residual standard Gaussian matrices $G$ across names, $Q_L,Q_R$ projections off fixed-rank empirical orthonormal frames. The frames, $K$ and all trained local data are fixed given this history. Every frame has polylogarithmic coordinate maxima in the normalization with columns of norm $\sqrt n$, and $K$ is a fixed sum of $u v^\top/n$ terms with the same coordinate bounds and bounded empirical second norms. Indeed the unpadded training input Grams in the reduced schedule have inverse polylogarithmic lower bounds and the raw inputs and answers have polylogarithmic maxima. Orthogonalize each Gram and use the known initial products on these bases for the two deterministic blocks of (9). Answers in the extra coordinates are independent Gaussian evaluations at these unpadded inputs, giving polylogarithmic maxima as well. On the event of a bounded initial spectral norm the basis answers have bounded empirical second norms. The rank corrections also have these properties by the training moment estimates. These conclusions on the factors are conditions on the training history, including the exposed extensions. No spectral event on the residual $G$ is conditioned upon. The public site calculation now uses the current trained data and true capped empirical private coefficients. No bound on any Gram obtained by adding these public inputs to the training list is used.

For the first range take (9) with zero $K$ and empty frames, conditioning only on the initial model vectors and rows. In both ranges $G$ can be realized by filling the unobserved orthogonal blocks with independent normals. The same $G$ is used for both orientations of a name.

We list the comparison estimates needed in each range. Include any fixed list of extra continuous public products and integrations, in particular (4) with initial coefficients $\alpha,q$ and $p=0$. Use these calls directly on the matrices, without normalizing any new empirical pivot. The public inputs at untrained population are represented as in §2 by exact reassembly of a fixed positive-pivot basis. At finite untrained width the resulting calculation has polylogarithmic maxima, bounded prescribed empirical moments and convergence of all fixed tame empirical tests to the population values outside probability $\nu$. For precision, use the single untrained basis argument of [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md) with its independent innovations truncated at $b$ and test discrepancy $\widetilde O(n^{-1/2})$. All new fields are continuous tame, and their private integrals inherit those bounds. Exact zero reassembly is justified on all arguments by continuity and full support. A fixed list of independent auxiliary Gaussian input vectors can also be included, even if their joint covariance after deterministic linear mixing is singular. One can start with independent coordinates and apply the prescribed mixing as local arithmetic.

For the fast range, the comparison between the true capped calculation and this untrained fixed-coefficient calculation has empirical second norm and scalar errors at most $b^{C_3}(|c|+n^{-1/2})$, with polylogarithmic maxima independent in exponent of the chosen large $C_*$. This is the return-to-initialization argument of [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md), applied also to the fixed extra continuous operations. The actual appended maxima follow from [Continuous queries after comparisons](../theorems/ADAPTIVE_QUERIES_WITH_COMPARISONS.md#continuous-queries-after-comparisons) as there. In the fixed-coefficient untrained calculation one can use the untrained private normalization and a raw public call on $P_i f$ at each retained model position, exactly reproducing the public basis answers used in the raw private formulas. Consequently all the finitely many pointwise coefficients used by (4), including products and private integrals of its site functions, have the same empirical second norm comparison with a possibly larger fixed exponent. Their maxima are polylogarithmic. The operator norm comparison already noted is enough for the matrices.

For the slow range, the actual public calculation and all these extra continuous products have polylogarithmic maxima and bounded empirical moments at every required fixed exponent. Differences from the untrained fixed-coefficient calculation are $o(1)$ in every required fixed empirical norm. These are exactly the appended continuous calculations of §3 of the slow lazy result, with the following detail concerning untrained coefficients. At zero rate, the capped empirical private constants converge to the untrained ones by the comparison after (6) of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md). The same argument propagates through any extra fixed list of continuous public products and tame tests by spectral comparison in empirical second norm, interpolation with bounded higher moments, and Hölder for local operations. This compares to the untrained fixed-coefficient calculation described in the preceding paragraph. Also $\|W-W^0\|_{\rm op}=O(|c|)=o(1)$. The convergence here need not be faster than any specified inverse polylogarithm.

In the rest of the proof call the untrained fixed-coefficient site data in the fast range, and the actual capped empirical site data in the slow range, the *comparison data*. Denote the arrays in (1)–(2) and the map (4) evaluated with these data and $W^\flat$ by the same symbols with superscript $\flat$ where needed.

### 5. Uniform comparison after removing sparse coordinates

For $B,D$ as in (3), put $\beta=|B|/n$. Define
$$
           W^{(D)}=K+\epsilon Q_L P_D G P_D Q_R .                    \tag{10}
$$
On the event of bounded $\epsilon\|G\|_{\rm op}$ the norms of (9),(10) are bounded, simultaneously for every $D$. The **training-only** frames of (9) give
$$
       \|P_D(W^\flat-W^{(D)})P_D\|_{\rm op}
                        =\widetilde O(\sqrt\beta).                   \tag{11}
$$
Indeed expand $G-P_D G P_D=P_B G+P_D G P_B$. The first term contains $P_D Q_L P_B$ on the left, the second $P_B Q_R P_D$ on the right, of norms $\widetilde O(\sqrt\beta)$ by the frame coordinate bounds. This covers both orientations and is exact with zero error for empty frames.

In the comparison public calculation keep the local seed data from §4 fixed. Replace the matrices by $P_D W^{(D)} P_D$, zero all site fields outside $D$, retain the normalization by $n$ in empirical means, and cap every computed public coordinate at a fixed polylogarithmic bound with slack for the full comparison data. Keep the same fixed coefficients in the fast range or recompute the empirical private coefficients with the original positive caps in the slow range. Call this the *restricted calculation*. Its public arrays are independent of the off-diagonal Gaussian blocks conditional on the history of §4 and $P_D G P_D$. No private argument is capped. The site fields in those arguments have polynomial growth and Lipschitz bounds with polylogarithmic constants from the capped public data. Private Gaussian integrations preserve these bounds.

All public arrays and fixed private-integrated site tests in this calculation differ from their full comparison counterparts by $\widetilde O(\sqrt\beta)$ in empirical second norm, extending by zero. Indeed removing $B$ from a full site field costs its polylogarithmic maximum times $\sqrt\beta$. A matrix product propagates existing errors by its spectral norm with additional cost (11). Removing output coordinates costs the same by comparison to the full product. Local maps on the public boxes cost polylogarithmic Lipschitz factors, with polynomial envelopes in the private arguments. The fixed positive caps give the same assertion for the empirical normalizations. Capping cannot increase discrepancy from an uncapped comparison value on its good event. This proves the assertion simultaneously for every $B$. In the slow range this and the maximum bounds give convergence of restricted and full arrays to one another in any prescribed fixed empirical norm.

Use $P_D W^{(D)}_{\bar o_j} P_D$ and the restricted data in (4). Starting from $(\alpha,q,0)$ let the output be $g_D^0(\alpha,q)$. Uniformly for bounded $\alpha,q$ this differs from the full comparison output by $\widetilde O(\sqrt\beta)$ in site norm, by the same propagation argument using the full backward coefficients and products with polylogarithmic maxima. The restricted backward calculation (4) here and below uses no extra capping after its site data have been determined, preserving linearity. In both ranges the full comparison output norm squared converges to $\|g_0(\alpha,q)\|^2$ by §4. Uniformity follows by polarization at a finite basis.

For $p_j$ supported on $B$ put
$$
             a_j=-\epsilon P_D G_{\bar o_j}p_j,\qquad
             \Lambda_{ij}=\mathbf1_{o_i=o_j}[p_i,p_j],\qquad
             \sum_{j\in I}\|p_j\|_2^2\le1 .                       \tag{12}
$$
Here $G_o$ denotes the standard unnormalized matrix in orientation $o$. Given the history and all $P_D G P_D$, for each fixed tuple $p_j$ these $a_j$ are independent from site to site on $D$, centered Gaussian of covariance $\Lambda$. Opposite orientations use disjoint rectangular blocks even for the same name. Uniformly in all $B,p$,
$$
       \|P_D W^\flat_{\bar o_j}p_j+a_j\|_2=\widetilde O(\sqrt\beta).  \tag{13}
$$
Indeed $K$ and the input projection correction give this error by their coordinate bounds. The output projection correction on the unrestricted Gaussian product does too. Pair it against each normalized frame vector $v$ and use the maximum of $\epsilon G_{o_j}v$, polylogarithmic with failure $\nu$ by conditional Gaussian bounds, then use support of $p_j$ on $B$. The input correction is already controlled by the spectral bound.

Apply (4) with restricted data to the initial field $\sum_j a_j h_j^{(D)}$, and write $g_D^1$ for its output. Conditional on the same history and internal blocks, it is a linear transformation of the $a_j$ of operator norm $\widetilde O(1)$ from product empirical norm to the site norm, and so are all intermediate coefficient and answer transformations between the corresponding spaces. These estimates are needed only on the internal-block spectral bounds and good conditioning data, with the imposed public caps. For bounded coefficients, fixed $B,p$,
$$
 \begin{split}
   \|g_D^1\|^2
     &=\operatorname{Tr}_D(\Lambda)+O(n^{-\tau/8}),\\
   \langle g_D^1,g_D^0(\alpha,q)\rangle
     &=O(n^{-\tau/8}),                                             \tag{14}
 \end{split}
$$
outside conditional probability $O(\exp(-n^{1-\tau/4}/b^{C_4}))$. Here $\operatorname{Tr}_D(\Lambda)$ denotes the conditional expectation of the squared norm over the independent $a$ columns, a linear function of $\Lambda$. The first estimate follows by diagonalizing a Gaussian quadratic form with $O(n)$ eigenvalues of magnitude $\le b^C/n$. The identity $\mathbb E e^{t(Z^2-1)}=e^{-t}(1-2t)^{-1/2}$ for standard $Z$ gives a log moment bound $O(t^2)$ for $|t|\le1/4$. Multiplying over eigenvalues gives the assertion by Markov with parameter proportional to $n^{1-\tau/8}/b^{2C}$. The cross term uses a Gaussian tail with variance $\le b^C/n$.

Use a $1/8$-net of the unit ball of supported tuples $p$ of cardinality $\exp(O(|B|+1))$ by the volume bound, and a fixed basis for $\alpha,q$. The errors in (14) are quadratic and linear forms in $p$. Passing to the whole unit ball costs only a constant factor by bounding their norms by their maximum on the net plus at most one quarter of their norms. Union over $B$ costs $\exp(O(n^{1-\tau}\log n))$. The conditional estimates apply for each fixed $B$ on the appropriate internal-block event. Restricting finally to the simultaneous full spectral and public good events proves (14) uniformly with negligible unconditional failure. Thus $B,p$ may ultimately depend on all the hidden data.

For every intermediate array $v$ linear in $a$ used in the restricted sparse calculation, including $a$ itself, we also have simultaneously for every $E\subseteq D$
$$
         \|P_E v\|_2^2\le b^{C_5}\big(|E|/n+n^{-\tau/2}\big).        \tag{15}
$$
For fixed $B,p,E$, conditional on the history and internal blocks, the covariance of this restriction has operator norm at most $b^{C}$ and rank at most $|E|$ for a scalar column. A chi-square moment at parameter $1/4$ bounds the tail beyond $b^{C_5}(|E|+n^{1-\tau/2})$ in ordinary norm squared by $\exp(-c' b^2(|E|+n^{1-\tau/2}))$ on increasing $C_5$. The same net and union bound work, since at a fixed size the count of $E$ is at most $n^{|E|}$. This proves (15). Consequently for every scalar site discrepancy array $u$ we have
$$
         \|uv\|_2^2\le b^{C_5}\left(\|u\|_2^2+
                                  n^{-\tau/2}\|u\|_\infty^2\right)
                                                                    \tag{16}
$$
by integrating (15) on the superlevel sets of $|u|^2$. This also applies with $u_i$ the private second norm of a site function. No independence between $u$ and $v$ is needed.

### 6. The trace limit and transfer to the actual observations

We prove uniformly for the covariance matrices (12)
$$
               \operatorname{Tr}_D(\Lambda)
                      =\operatorname{tr}\Lambda+o(1).              \tag{17}
$$
The trace on the right is the ordinary one on the fixed query list. Expand (4) as a linear transform of the $a_j$ with private integration at each step computing $d_j$. Every term of the conditional expectation of its final squared norm is a constant entry of $\Lambda$ times a normalized trace $n^{-1}\operatorname{tr}(M_1\cdots M_s)$ of a fixed-length product. The factors are the compressed operators and their transposes, diagonal matrices of site integrals and masks $P_D$. To check this, each $d_j$ is a combination of products of operators and diagonals applied to the $a_i$, since private integration with $y_j$ acts pointwise. The final field is a sum of such vectors multiplied by local private functions. Its squared norm uses an additional diagonal of the integrated pairwise products of those functions. For deterministic matrices $M$, $\mathbb E[a_i^\top M a_j]=\Lambda_{ij}\operatorname{tr}(M P_D)$ under (12). All products and lists here have sizes depending only on the architecture.

In each such trace first replace the restricted site coefficients by their full comparison versions, remove the masks and restore $W^\flat$. This changes the normalized trace by $\widetilde O(\sqrt\beta)$ by telescoping and normalized Frobenius Cauchy-Schwarz with all other operator norms bounded by polylogarithms. For a matrix factor use (11) and the fact that restoring removed rows and columns has normalized Frobenius cost $O(\sqrt\beta)$ by the bounded operator norm and rank at most $2|B|$. For the diagonal factors use §5.

Next in the slow range replace the full comparison calculation by the untrained fixed-coefficient one and $W^\flat$ by $W^0$. Each change now costs $o(1)$ by §4 and normalized Schatten Hölder. More explicitly, for a product of length $s$ use
$$
   n^{-1}|\operatorname{tr} M_1\cdots M_s|
        \le \prod_{\ell=1}^s
             \left(n^{-1}\sum_a \sigma_a(M_\ell)^s\right)^{1/s},   \tag{18}
$$
where the $\sigma_a$ are decreasing singular values. This follows by bounding the trace by the sum of the singular values. Products of the first $k$ singular values are submultiplicative by taking the operator norm on the $k$th exterior power. Taking logarithms gives weak majorization of the log singular values of the product by the sums of the corresponding log singular values. Summing positive parts above each threshold preserves this inequality by maximizing over prefixes. Integrating those inequalities against $e^t\,dt$ gives the inequality for the sums of singular values, since $\int_{-\infty}^x (x-t)e^t\,dt=e^x$. Singular cases follow by approximation. Scalar Hölder gives (18). Thus each diagonal factor uses only the prescribed bounded empirical moments or the small difference at power $s$. The operator factors use the bounded spectral norms or the $O(|c|)$ differences. No multiplicative polylogarithmic loss on an $o(1)$ discrepancy occurs. In the fast range the comparison calculation is already the required untrained one.

It remains to evaluate the resulting full untrained trace. This is the conditional expectation of the full untrained squared norm under independent Gaussian seed columns of prescribed covariance $\Lambda$ on all sites. Only the original $n$ sites need be used, since the $O(1)$ extra coordinates in an enlargement alter each trace by $\widetilde O(n^{-1/2})$ by the first telescoping argument. Use a finite list of positive semidefinite covariance matrices spanning the symmetric matrices in each orientation block, for example the outer products of single basis vectors and of pairwise sums. Each such seed calculation is an untrained continuous public program allowed by §4, including the independent extra Gaussian arguments. Its empirical squared norm tends to the squared population norm in (8) with negligible failure. Its conditional expectation over those extra Gaussian arguments has the same limit. Indeed the conditional Gaussian concentration proof of (14) applies with full operators and the full untrained capped site data, which on their good event agree with the actual data. Intersect the two high-probability events and use that the conditional expectation is a function of only the initial model. This proves the assertion for a basis, thus uniformly for bounded $\Lambda$ by linearity. This is (17).

We now compare the two restricted calculations to $\mathcal L_D P_D\mathcal E$ at the actual data, for $p$ supported on $B$. For $\alpha,q$ alone we already have the restricted-to-full estimate in §5. The actual undeleted backward calculation differs from the full comparison one by $o(1)$ in the fast range by §4, and is the same in the slow range. Deleting $B$ in the actual calculation changes the result by $\widetilde O(\sqrt\beta)$ by the same propagation, using the actual full backward maxima.

For $p$ alone, the starting field on $D$ consists of $-P_D W_{\bar o_j}p_j$ times $h_j$ summed over calls. The coefficient vectors may be replaced by the $a_j$ of (12) up to $\widetilde O(\sqrt\beta)$ by (13), and in the fast range another $b^{C_2}|c|$ from $W-W^\flat$. The compressed operators between steps can be replaced with the same bounds using (11). In changing each site coefficient or field from the restricted calculation to the actual one, use (16) multiplied by the restricted intermediate array. More precisely, the difference of an operation on actual and restricted vectors is its application at the actual coefficients to the earlier difference, plus the coefficient difference acting on the restricted vector. The former costs at most a polylogarithm times the earlier error. In the latter use (16) with the pointwise private second norm of the difference of the multipliers, or with the difference of the private-integrated coefficient where relevant. Such empirical second norms are $\widetilde O(\sqrt\beta)$ plus, in the fast range, at most $b^{C_3'}(|c|+n^{-1/2})$ by §4. The maxima are polylogarithmic. Induction through the fixed list gives total error
$$
       \widetilde O(\sqrt\beta+n^{-\tau/4})+
          \mathbf1_{\rm fast} b^{C_6}(|c|+n^{-1/2})=o(1).          \tag{19}
$$
The needed exponents for the fast-range bounds are independent of the choice of sufficiently large $C_*$ by [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md), and one takes $C_*>C_6+1$. The extra polynomial weights in the Gaussian tails of §5 are fixed first. Slow-range polylogarithmic exponents may be larger and do not enter the fast estimates.

All uses of the unpadded training and public data persist on returning to the padded calculation. The negligible operator and coordinate perturbations from the training results are multiplied only by the polylogarithmic operator norms in (4), the conditional polynomial envelopes and the unit empirical norm bounds on the coefficients. In particular we never compare inverses of padded public Grams to unpadded ones. We prove the statement for **every** $p$ on the same event, and only then restrict to an actual padded frame.

Combining (14), (17), (19) and the full $\alpha,q$ comparison, the left side of (5) equals
$$
           \|g_0(\alpha,q)\|^2+\sum_{j\in I}\|p_j\|_2^2+o(1)
$$
uniformly on the unit coefficient ball. In passing from norms to squares use (14), (17) and the bounded full $\alpha,q$ output norm. By homogeneity and (6) this proves (5), hence (3). All final frame-restricted covariance bounds are deterministic conditions on the exposed public information. The proof uses spectral and concentration events only to bound their probability of failure. $\square$

### 7. A fixed interval of critical rates and the independent margin checks

The theorem above holds also when $|c|\le c_0$ eventually, for some $c_0>0$ depending only on the architecture templates and step count, under the same regularity assumption. This interval may be smaller than the interval of [critical rates](lazy-training.md#interval-of-critical-rates). Its endpoint does not depend on the desired accuracy order. The exponent $\tau$ only determines how large $n$ must be and the probability estimates.

For the finite Gaussian transfer on $b^{-C_*}<|c|\le c_0$, the joint lower bounds of [lazy transversality](training-fields.md#lazy-transversality) give polylogarithmic inverse bounds. The frozen-branch derivative argument of [Freezing the training comparisons](../theorems/RESCALED_TRAINING_QUERIES.md#freezing-the-training-comparisons) only uses that the finite product of near-identities has inverse norm at most two at the origin. Indeed a uniform one-step bound $\|D-I\|\le C|c|$ suffices by choosing $(1-Cc_0)^{-\text{steps}}\le2$ after proving uniform boundedness along the origin orbit at $|c|\le1$. The weighted estimates of [Weighted transfer](transfer.md#weighted-transfer) use a uniformly submersive core and a tail with an exponentially small Gaussian factor dominating any fixed inverse power of $|c|$. The core is common to the fixed training maps and does not shrink as the moment order increases. The positive margins on the individual Grams, on the private pivots, on the box frequency and on vector magnitudes are fixed at initialization for finitely many fields. Thus the replacements by the quantitative comparisons (3) of the critical interval theorem are sufficient there.

Here only two extra changes arise. In §5 the norm squared of the full comparison output from $\alpha,q$ differs from $\|g_0(\alpha,q)\|^2$ by at most
$$
                 C(|c|^\gamma+n^{-\gamma})
$$
on the unit coefficient ball for some $\gamma>0$. This is the continuous comparison at (3) of that theorem applied to the fixed extra calls of §2 and their squared private-integrated output. The untrained basis discrepancy uses $\widetilde O(n^{-1/2})$. In (17), the use of (18) gives the same error, on reducing $\gamma$ to cover the finitely many products. Indeed every factor has a bounded required normalized Schatten norm, and the changed diagonal factors have that norm at most $C(|c|^\gamma+n^{-\gamma})$ by the same quantitative comparison, while the matrix differences have operator norm $O(|c|)$. All other errors in (14)–(19) still vanish uniformly at large width. Reduce $c_0$ so that the total of the two new errors is at most $\min(c_1,1)/4$ on the unit coefficient ball, allowing the vanishing width terms by increasing the minimum width. The needed moment powers are determined by the list in (2),(4) and the finite trace lengths alone. This proves the asserted interval extension, independently of any later coefficient order.

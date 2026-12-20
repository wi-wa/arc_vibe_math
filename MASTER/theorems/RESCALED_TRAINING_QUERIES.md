# STATEMENT

Use the setting of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]], but assume only
$$
                   |c_n|\le n^{-a},\qquad 0<a<1/2.                  \tag{1}
$$
The training program is scalar-free in the sense of [[CLASSES]]. Allow arbitrary maxima and any fixed number of steps. Write $n=N$, $c_n=\eta n^{-\sigma}$ with the implemented rate, and use real Gaussian variables and exact arithmetic with canonical choices at maxima. Use the tilde bounds and $\nu$ of [[JOINT_INITIALIZATION_QUERIES]].

**Lemma 58.** Outside probability $\nu$ all conclusions of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA#Perturbing reverse passes|Perturbing reverse passes]] hold with $\delta=n^{-a}$, with the improved maximum bound $\widetilde O(1)$ for every rescaled vector and row adjoint. In fact all stated forward errors for the ordinary passes have maximum $\widetilde O(\delta)$.

# PROOF

## Freezing the training comparisons

This refines the discrete coupling argument of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]]. It applies to [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] for scalar-free training, without a decay condition beyond $c_n=\eta n^{-\sigma}=o(1)$ at the implemented rate, with $n=N$ and $\sigma$ as in [[CLASSES]]. We allow candidate comparisons and canonical choices as in [[INITIAL_REVERSE_PASS]]. As throughout, the step count is fixed.

Use real Gaussians and exact arithmetic. Consider the individual retained forward programs in the training passes. Let $E$ be the event that in each pass the retained inputs to each matrix in each orientation are linearly independent and their span contains no coordinate vector $e_i$. The probability that $E$ holds and some nonzero **formal** candidate test polynomial has absolute value at most
$$
                   2^{-\lfloor b^{3/5}\rfloor+2}                    \tag{1}
$$
at some site in its own formal coordinates is $O_D(n^{-D})$ for all fixed $D$. No quantitative bound on singular values is required. In particular, if $\Pr(E^c)=\nu$ with $\nu=O_D(n^{-D})$ for every fixed $D$, the discrete and padded training transfers of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]] hold with the same accuracy and tie convention.

### Quantitative invertibility at zero

Freeze all maximum choices throughout the training computation, including all sites, arbitrarily. Use independent coordinates for all original parameters and data. With exact arithmetic, the map from those arguments to the parameters just before a specified step and the full data list is polynomial of bounded degree independent of $n$. Use the original operations and their frozen reverse-mode arithmetic. We show that the derivative of this map **at the origin** has inverse norm at most two for all large $n$, uniformly over the frozen choices. This statement concerns the polynomial extension, regardless of where the choices are actually made.

At the origin all initial parameters and all data vanish. Starting from vector and row entries bounded by constants and normalized square matrices of entries bounded by a constant divided by $n$, all forward vector and rescaled reverse entries are bounded by constants. Indeed site operations have bounded values on bounded inputs, masks are bounded, and a matrix in either orientation has bounded absolute row sums.
The rescaling and rank corrections in [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] show that each step preserves the stated bounds, increasing the constants a fixed number of times. The scalar loss itself is not used in any gradient calculation. The normalized matrices have bounded operator norms by the entry bounds.

Use ordinary Euclidean norms including the entries of the unnormalized matrices. Forward and rescaled adjoint derivatives in one step have bounded operator norm at these arguments. Indeed varying a square matrix in its normalized action costs at most the Frobenius norm of the unnormalized variation times the empirical $L^2$ norm of the vector, and site multipliers and frozen masks are bounded. The same holds for every rescaled square gradient, a sum of outer products divided by $\sqrt n$. Retaining all data as unchanged coordinates, the step derivative thus differs from the identity in operator norm by $O(|c_n|)$. Composition gives the claimed inverse bound.

### Nonvanishing and height

For a given site and test, let $g$ be the polynomial giving its formal coordinates as functions of the **current** parameters and data, freezing the preceding choices in its individual forward program. Use the identical linear combinations for skipped calls of [[INITIAL_REVERSE_PASS]], with rational coefficients. For any realized branch under the rank and coordinate-vector conditions of the lemma, $g$ has a surjective derivative at the current point. Indeed the triangular variations in the right-inverse proof of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]] have nonzero diagonal. At a retained call on $x$, with normalized remainder $H$ in its own orientation and $Q$ projecting off earlier opposite inputs, the variation $(Qe_i)H^\top/\sqrt n$ changes the intended site by $\|Qe_i\|^2\langle H,x\rangle\ne0$. It leaves earlier answers unchanged to first order. Use this in the program with the skipped answers replaced, where each forward identity holds at the realized point. Initial site variables use their own variations.

Thus the polynomial $P(g)$ for a nonzero formal candidate $P$ is nonzero by the local open image. Every coefficient is a fixed rational-denominator combination of powers of $\sqrt n$ and its reciprocal with numerators bounded by $n^{O(1)}$.
This follows by expanding the fixed number of layers with fixed degree and at most polynomially many summands. There is no learning rate in this polynomial. Every nonzero coefficient has absolute value at least $n^{-C}$ with a uniform $C$. Clear the powers and denominators to obtain $A+B\sqrt n$ with integer $A,B$ of polynomial size. For nonsquare $n$ use the nonzero integer norm and bound the conjugate by a polynomial. For square $n$ the expression is integral.

Let $F$ be the preceding training map with frozen choices and data kept. Put $Q_*=P(g)\circ F$. Its polynomial coefficients need not satisfy the same arithmetic condition. Nevertheless some coefficient is at least $n^{-C'}$ in absolute value. Indeed at zero all fixed-order derivatives of $F$ are polynomially bounded by crude expansion, including the polynomial dimension factors. Write $D$ for a fixed degree bound on $P(g)$. If all coefficients of $Q_*$ are at most $\epsilon$, its derivatives through order $D$ at zero, including order zero, are at most $n^{O(1)}\epsilon$. The chain rule and the inverse derivative of $F$ at zero give the same bound on every derivative of $P(g)$ through order $D$ at $F(0)$. Induct on order, evaluating the order-$r$ differential on inverse images of unit vectors and subtracting the terms containing lower derivatives. Taylor expansion back to zero costs only another polynomial factor, since $F(0)$ has polynomial norm. Use the coefficient lower bound just proved.

### Slicing and transfer

At any original point in the Gaussian boxes, the same Taylor argument shows that some derivative of $Q_*$ through its fixed degree, including order zero, has norm at least $n^{-C''}$. For values within (1) the order must be positive. As in [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]], one can take a pure directional derivative from a polynomial-size list of fixed directions by polarization, with at most a further polynomial loss.

For each direction the actual computation on a line has only polynomially many intervals of fixed choices, since each of the fixed number of stages introduces polynomially many univariate tests of bounded degree. The two conventions used here, original training before the step and individual forward substitutions in the step, give the same true forward values and choices. On an interval use the indicated $Q_*$ restricted to the line. For a derivative of positive order $r$ at least $n^{-C''}$ in absolute value and the value bounded by (1), the root argument there gives length $O((n^{C''}2^{-\lfloor b^{3/5}\rfloor+2})^{1/r})$. The Gaussian density in the line direction is bounded. Summing over the polynomially many intervals, directions, sites and candidates proves the bound, without summing over all frozen global choices. Gaussian tails outside the boxes cost $\nu$.

On $E$ outside this exceptional set, all ties are on open cells in the formal coordinates of the individual pass. Thus they are identities in a neighborhood allowing independent changes of the current parameters, and arbitrary tie choices give the same aggregate real gradient, as in [[INITIAL_REVERSE_PASS]]. The forward and frozen reverse computations have polynomial bounds on polynomial boxes with polynomial error amplification. This gives the discrete and padded transfers exactly as in the cited proof, completing the lemma.

## Rescaling the queries

### Schedule

The loss passes and, if needed, ordinary inference will be called the individual forward programs. In each, use the retained forward queries of [[INITIAL_REVERSE_PASS]] in that program alone. At skipped forward queries substitute the fixed linear combinations. These are exact at **all** parameters, by continuity of the forward site functions and the identities on their formal open cells. Reverse mode uses the original operations with all their forward values available, keeping even reverse calls whose input could be dependent. Square gradients are stored as their outer product factors. Vector and row operations and adjoints use the rescaling of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]].

Use the following single schedule of calls to the independent normalized Gaussian matrices, including initial, data and fresh matrices in either orientation. First do all individual forward programs at initialization with their respective draws, as **baselines**. Only the forward programs are needed for this part. Use the joint retained list of [[JOINT_INITIALIZATION_QUERIES]], without the auxiliary public program. Thus each individual's formal starting site values and retained answers $r^0$ are fixed linear images of the joint starting values and retained answers, with full row rank for each individual.
The joint pivots are bounded away from zero and the substitution is exact outside probability $\nu$. All skipped joint forward calls are also continuous identities.

Then run the steps in order and finally ordinary inference if needed. Index these passes by $j=1,\ldots,J$. Use numbers
$$
             \lambda_j=n^{-e_j},\qquad 0<e_1<\cdots<e_J<a          \tag{2}
$$
to be fixed below. For a forward value $x$ with baseline $x^0$ use both the value and the difference $(x-x^0)/\lambda_j$. In particular the starting vector and row differences are $-c_n/\lambda_j$ times sums of earlier rescaled adjoints. In a retained forward square product on $x$, with corresponding baseline answer $y^0$, form
$$
  y=y^0+\lambda_j\left(Y_t-
                \frac{c_n}{\lambda_j}\sum_{p}a_p\langle d_p,x\rangle\right),
  \qquad x_t=(x-x^0)/\lambda_j,\qquad Y_t=\bar M_{\rm init} x_t .     \tag{3}
$$
Here $\langle d,x\rangle=d^\top x/n$, and $a_p,d_p$ are earlier steps' rank factors in the indicated orientation. At a reverse product use the full query $Y_t$ on the incoming vector and subtract $c_n\sum_p a_p\langle d_p,x_t\rangle$. These rules use the gradient update of [[GRADIENT_ARCHITECTURE]]. In particular every correction at a forward call uses factors only from **earlier steps**. All comparisons use the actual forward values of the pass. At identically zero formal gap polynomials take the tie decision.

Use [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] for this schedule. Hereafter the formula for any earlier $Y_t$ in site coordinates is
$$
       Y_t=\sum_{q\le t,\ q\parallel t}\alpha_{tq}g_q+
                              \sum_{l<t,\ l\perp t} b_{tl}X_l,       \tag{4}
$$
with the conventions in that lemma.

### Site functions and polynomial bounds

For any prefix assume the representation has been supplied for the queries so far with arbitrary fixed polylogarithmic bounds on its coefficients. All site functions through the next input are now piecewise polynomials in the initial site coordinates and the columns $g_q$. Freeze the scalar inner products in the rank corrections at their realized values. Work on balls of any sufficiently large fixed polylogarithmic radius. On actual pieces of the site formulas, that is, with each decision genuinely evaluated at the site argument, all values and all the quotients in (3) and the other forward differences are $\widetilde O(1)$. This follows inductively. Products and maxima are polylogarithmically Lipschitz on the current boxes. Formula (4) preserves the value bound, (3) gives the difference bound since $|c_n|\le\lambda_j$, and reverse operations use bounded masks. Each frozen inner product is polylogarithmically bounded by the same argument on the actual sites through that point. The shifted columns are in the boxes by [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. This induction includes the calculation through the next input, and also the final site outputs if all calls have been made.

Use $A_t$ in (3) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] for any stage up to input $t$, including exactly the preceding rows, or all rows for final outputs. The initial coordinates are held fixed in the directions in that lemma. The elementary noise terms in (4) through this stage have directional derivatives bounded by $\|A_t v\|$. Before any trained passes, every candidate branch polynomial on the ball has coefficients and first derivatives bounded by polylogarithms. In passes through $j$, on **all** candidate branches, including inconsistent choices, these bounds become
$$
                       \widetilde O(n^{D e_j}),                     \tag{5}
$$
with a fixed $D\ge1$ depending only on the schedule. The corresponding directional derivative bounds have the extra factor $\|A_t v\|$. Indeed the only growing coefficients besides polylogarithms come from the finitely many divisions by $\lambda_l$ with $l\le j$. Take $D$ to bound the total degree in all such reciprocals, also after differentiation in the site arguments.
Choose (2) so that $e_j>D e_{j-1}$ with $e_0=0$, and $D e_J<1$. This gives (2) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]].

### Formal coordinate derivatives

We show that for any forward test, the map from the independent site arguments to that individual program's preceding formal coordinates has, on each actual branch, derivative bounded by a polylogarithm with a right inverse of polylogarithmic norm. We include all initial site variables of the individual pass and all its preceding retained raw answers, and treat the decisions as fixed for computing derivatives. In innovation directions the derivative of this map is bounded by $\widetilde O(\|A_t v\|)$ whenever the test precedes input $t$.

For the baseline, the map to the joint initial variables and retained answers is triangular with unit diagonal on starting variables and diagonal the positive retained pivots on answers, by (4). Its derivative and inverse derivative are polylogarithmically bounded on the branches by (5) at $e_0=0$ and the pivot bound. Now apply the fixed full-row-rank linear maps of the joint baseline, also on any needed prefix. This proves the assertion including the directional bound for baseline tests.

In pass $j$ write $r$ for the current formal coordinates, $r^0$ for the same baseline coordinates. At a preceding retained call $t'$ of this pass, (3)–(4) give
$$
 r_{t'}=r^0_{t'}
       +\sum_{\substack{l<t',\ l\perp t'\\
                          l\ {\rm forward\ in\ pass}\ j}}
             b_{t'l}\big(F_l(r)-F_l(r^0)\big)+E_{t'}.                \tag{6}
$$
Here $F_l$ is the formal continuous function giving the unscaled input of that earlier retained forward call in the individual program. Its arguments strictly precede $l$. The term $E_{t'}$ consists of the noise of (4) times $\lambda_j$, the contributions of **all other** prior opposite inputs times $\lambda_j$, and the rank correction with coefficient $-c_n$. For starting variables use (6) with no sum and $E$ the update.
Since scalar inner products are frozen, the derivative of $E$ has bound $\widetilde O(\lambda_j n^{D e_{j-1}})$ by (5), with the additional factor $\|A_t v\|$ in innovation directions.

Move the terms in $F_l(r)$ to the left. Equation (6) takes the form
$$
                              T(r)=T(r^0)+E .
$$
On each side the ordinary derivative of $T$ at the indicated raw arguments is unit triangular with entries and inverse entries bounded by polylogarithms. Indeed the $F_l$ are fixed piecewise polynomials evaluated on polylogarithmic boxes. The branch choices on the two sides may differ. By the chain rule the derivative in the site arguments on the right still has a polylogarithmically bounded right inverse, since the perturbation from $E$ tends to zero as an inverse power and the baseline assertion holds. Explicitly, compose with the former right inverse, then invert the resulting identity plus an $o(1)$ perturbation. Inverting the left triangular derivative gives the result for $r$, with the upper and directional estimates as asserted. These conclusions apply also to every point on the current actual pieces with the corresponding candidate derivatives.

### Tests and variations

In each of these coordinate maps the preimage on the actual pieces of a $\rho$-tube around a nonzero polynomial zero set in the formal coordinates has volume $\widetilde O(\rho)$ on the site ball for $0<\rho<1$. Indeed some maximal square minor of the derivative has determinant bounded away from zero up to a polylogarithmic factor, by the right inverse estimate and Cauchy–Binet. Augment the map by the unused input coordinates for this minor. On each branch this is a polynomial map of bounded degree between equal fixed dimensions, with bounded multiplicity at nonsingular preimages. For the latter bound, the nonsingular points of any fiber form a discrete semialgebraic set of fixed format. Each coordinate projection is countable by discreteness in a second countable space, hence has bounded size by quantifier elimination and the univariate root bound. The change of variables on nonsingular patches, using this multiplicity bound and summing over minors and branches, now gives the assertion by the tube estimate of [[JOINT_INITIALIZATION_QUERIES]] and the polylogarithmic boxes.

For each default set in the tree take the outcome of the actual corresponding comparison on all site arguments, including off its reached region. Use a fixed schedule of all decisions. If two points $z,z+s v$ give different decisions through a given stage, take the first difference. Their preceding choices coincide, so the formal coordinates for the test at the two endpoints are computed by the same polynomial map. Their distance is at most
$$
                |s|\operatorname{poly}(b)\|A_t v\|+O_{n,v}(s^2)
$$
by the directional bound and Taylor expansion on that polynomial. The gap is a single nonzero candidate polynomial of the formal coordinates, since an identically zero test cannot give a first difference. Hence the first endpoint is in the corresponding tube of this radius. The preceding volume bound and a finite union give the same bound up to polylogarithms on the volume of differing decisions. Divide by $|s|$ and let $s$ tend to zero on a slightly enlarged ball. On each line the changes of an interval indicator inside the original ball contribute one each in the limit for the translated symmetric difference in the line coordinate. Fubini and Fatou therefore give (3) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]] for every such decision.

### Integrated derivative for the actual pieces

On the actual pieces of the site functions the current and baseline formal coordinates in pass $j$ differ by $\widetilde O(\lambda_j)$ by the forward differences. A first difference in masks within that pass places $r^0$ in the union of the corresponding baseline polynomial tubes. Consequently the set $B_j$ of site arguments with any such mask difference through the available part of pass $j$ has volume $\widetilde O(\lambda_j)$ on the ball.

For an innovation direction $v$ all the actual-piece derivative bounds through input $t$ can be taken of the form
$$
       \operatorname{poly}(b)\|A_t v\|
                 \left(1+\sum_j\lambda_j^{-1}\mathbf1_{B_j}\right). \tag{7}
$$
This is immediate for the initial and baseline values, and persists under (4), the corrections in (3), and the reverse operations with their fixed masks on pieces.
For a product, the difference quotient is the sum of each factor's difference quotient times the other factor, taking that other factor current in one term and baseline in the other. All values multiplying derivatives on actual pieces are polylogarithmically bounded. For a maximum, let $p$ be the selected argument in the current pass, $q$ the one at baseline. The derivative of the quotient is
$$
     \partial_v\big((x_p-x_p^0)/\lambda_j\big)
                  +\lambda_j^{-1}\partial_v(x_p^0-x_q^0).
$$
The second term is zero off $B_j$ and uses only baseline derivatives, so it also fits (7). Thus there is no multiplication of the exceptional factors in (7). Integration gives (1) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]]. The same proof applies through all final site outputs using all rows of (4).

This verifies the full induction hypothesis of [[ADAPTIVE_QUERIES_WITH_COMPARISONS]], without lower bounds on any new empirical pivots. It gives the maximum bounds on all forward values, full adjoints and corrections, and the exact site representation used above. All arguments use only fixed-format decision trees with fixed-degree polynomial branches. The fixed retention decisions of the baseline programs are justified on the event of [[JOINT_INITIALIZATION_QUERIES]]. The proof may use the modified schedule with those substitutions unconditionally and intersect with the good event at the end. Thus the successive Gaussian exposures themselves are never conditioned on a future success event.

### Perturbation bounds

To obtain the sharper forward error, repeat the argument up to each required forward pass $j$, stopping just after it, with $\lambda_j=\delta$ and preceding exponents still chosen sufficiently small. We check (5) for the last pass in this version. On **every** candidate branch its unscaled formal coordinates still have polylogarithmic coefficient and derivative bounds, with the additional $\|A_t v\|$ factor on directional derivatives. Indeed (6) holds for candidate polynomials as well, using the assigned choices separately at the two arguments. The term $E$ has these bounds since $D e_{j-1}<a$. Induct in the triangular order, using fixed polynomials $F_l$ on the assigned branches. Each quotient can now be formed by subtracting the two unscaled formulas and dividing once by $\lambda_j$. This gives a candidate derivative bound $\widetilde O(n^a\|A_t v\|)$, sufficient since $a<1$. There are no subsequent reverse operations in this shorter schedule. The remaining estimates apply without change. The required inductions can use separate couplings of a given original run. A fixed union bound on the conclusions suffices.

Thus all ordinary forward errors have maximum $\widetilde O(\delta)$. Each fraction of changed decisions is $\widetilde O(\delta)$ by the baseline tubes of [[JOINT_INITIALIZATION_QUERIES]]. The retained individual forward Gram matrices retain their positive lower bounds. Reverse errors are $\widetilde O(\sqrt\delta)$ in empirical $L^2$ by induction. Indeed changed masks act on polylogarithmically bounded vectors and have that $L^2$ bound, other forward multipliers change by $\widetilde O(\delta)$ in maximum, and initial normalized square matrices have bounded operator norm outside probability $\nu$. All matrix corrections cost $\widetilde O(\delta)$ on the actual fields by their maximum bounds. The adjoints therefore have bounded empirical moments to any fixed required order by their maximum bounds and the baseline moment bounds of [[INITIAL_REVERSE_PASS]]. The latter applies to each baseline reverse pass as a marginal fact, without having to expose it in the schedule.

### Public reference calculation

Append the public calculation (4)–(5) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] to the full schedule. The site operations with the indicated positive caps are tame, including the integrals over the fixed-dimensional standard normal variables, and the rank corrections in each product are computed as before. [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Continuous queries after comparisons|Continuous queries after comparisons]] gives polylogarithmic maximum bounds for this calculation, using the final-output estimates above. The caps need not have been proved inactive for this application.

Compare to the untrained population formulas evaluated at the actual untrained public coordinates $c_i$ and reference private normals as in the pivot proof there. These formulas use the exact public matrix answers at initialization. The required empirical integrated tests at those $c_i$ agree with their population values to $\widetilde O(n^{-1/2})$, and those public fields have polylogarithmic maxima and bounded empirical moments to any fixed required order, as proved there. This auxiliary comparison is a separate event on the original matrices. On the boxes every site operation in the public calculation, including integrated tests, now has polylogarithmic Lipschitz bound. Thus empirical $L^2$ errors of the public vectors and absolute errors of the empirical scalars stay $\widetilde O(\delta)$ by induction. Use the starting updates and rank corrections of size $\widetilde O(\delta)$, the bounded operator norms in each initial matrix multiplication, and the $\widetilde O(n^{-1/2})$ discrepancy at each baseline scalar average. At scalar operations use the positive caps. This proves the private pivot bounds with slack as well as the scalar estimates. The inverse power errors and polylogarithmic maxima give bounded empirical moments at every required fixed order. The same conclusion with integration over the private normals follows by polynomial growth and local polynomial Lipschitz bounds, or by using the boxes of radius $b$ and their Gaussian tails. This finishes the proof.

# STATEMENT

**Lemma 46.** Every $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES]] with no maximum in the loss admits, for each integer $k\ge0$, a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The inference program can have arbitrary maxima, reused and transposed square matrices, and a row or mean readout. No polynomial rate of convergence of $\eta N^{-\sigma}$ is required.

This is Theorem 32(a), for the losses of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]], and gives a subclass for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. We use [[LOCAL_REFERENCE_DIRECTIONS]] to allow the private reference law at a site to adapt to its entire public training history.

Write $n=N$, $\widetilde O$ for powers of $b$ of [[WIDE_ARCHITECTURE]] in costs or bounds, and $\nu=O_D(n^{-D})$ for every fixed $D$. The positive training step count is fixed. Zero steps are covered by [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]]. The case without live square products is [[SCALAR_FREE_TERMINAL_SUMS]]. A live square product gives $t_I=\Omega(n^2)$. Use the training advice and the branch for few surviving bits of [[TRAINING_AND_FRESH_FACTORS]]. These arguments through the small-$t_I$ branch require no fresh factor, and work for $k=0$ as well. It remains to consider the branch with training draws available.

# PROOF

## Formal queries

First fix the retained positions of all **inference** queries. The choices below are fixed by the architecture. They require no tests on varying data.

Use the formal construction of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]]. Begin with one free real variable for each original vector or row used by inference, treating trained parameters as original here. At a square product, consider the input as a function of the free variables so far. If it is in the linear span of earlier retained inputs in this matrix and orientation, use the identical combination of the corresponding answers. Otherwise retain it as a raw query and introduce a new free real variable for its answer. Ignore later variables when comparing earlier functions. These substitutions are identities of site functions on the full real space and apply at arbitrary numerical matrices. Coefficients may be rational: the functions are continuous piecewise polynomials with rational coefficients and the identities are linear systems on the polynomial coefficients on open cells, with continuity determining the boundaries. Each orientation keeps its own list.

Use the untrained reference law of the public and private queries in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]] on these raw queries. We recall the construction. The reference site has independent standard normals in lists $c,z$ for public and private variables respectively. $P$ integrates out $z$. Start with model vectors and rows in $c$ and fresh vectors and rows in $z$. Given the reference input function $f_j$ of raw query $j$:
* For a model matrix split off $P f_j$ as public. The private input is $f_j-P f_j$.
* For a fresh matrix the private input is all of $f_j$.

On each matrix, orientation and list type do Gram–Schmidt with inner product $\mathbb E_0 fg$ in this law and keep the nonzero normalized remainders. Write $h_j$ for a retained basis input, specifying the list when necessary. Its normalized matrix answer in the reference law is
$$
                   r_j+y_j,\qquad
            r_j=\sum_{l}h_l\,\mathbb E_0(h_j y_l),                 \tag{1}
$$
where $l$ runs over earlier retained basis inputs to the same matrix in the opposite orientation and of the same list type. Append the independent standard normal $y_j$ to $c$ or $z$ according to list type. The raw answer is the linear combination of answers with the input expansion coefficients. In particular all coefficients are fixed numbers. A zero remainder vanishes identically as a function of $c,z$ by continuity and full support. Public fields use only $c$. The private basis inputs for model matrices and their answers have $P$-mean zero.

The reference law has full support on the original free variables and **raw** retained answers. Here is a verification covering a query for which neither list adds a basis element. The full list of all basis answers, public and private, has full support jointly with starting variables since (1) is a triangular translation of the independent innovations with a continuous triangular inverse. By induction suppose the earlier raw answers have full support jointly with starting variables. For one matrix and orientation the coefficient rows of all raw inputs so far, including the next one, on the two lists together are linearly independent. Otherwise the raw input functions would satisfy a nonzero linear identity on the earlier law, hence on the whole formal space by that support and continuity. The same argument applies with one list for a fresh matrix. Thus the linear map from all basis answers to all retained raw answers has full row rank, proving the induction step. In particular every retained fresh raw query adds a private basis input.

## Private identities

We need a stronger fact than full support. Make an invertible change of the formal raw variables into two lists $a,d$ as follows. Initial model variables go in $a$, and initial fresh ones go in $d$. A raw answer with a new private basis input in the reference construction goes in $d$. If a raw model query $j$ adds no private basis input, take coefficients $\lambda_{jl}$ with
$$
 f_j-Pf_j=\sum_{l}\lambda_{jl}(f_l-Pf_l),                         \tag{2}
$$
over earlier raw queries to this matrix in this orientation that added a private basis input. In this case put the raw answer minus the corresponding linear combination of earlier raw answers in $a$.

Inductively $a$ is a function of $c$ alone, and at every fixed $c$ the earlier $d$ has full support under $z$. For a new $d$ this follows from the nonzero coefficient of the new independent private innovation. In (2) the residual answer is a combination of public basis answers, giving the assertion for a new $a$. The change of coordinates is triangular and invertible. The formal function
$$
                       f_j-\sum_l\lambda_{jl}f_l                     \tag{3}
$$
expressed in the earlier $a,d$ is independent of $d$ **for every $a$**. Indeed by (2) it is constant in $d$ at each $a$ realized by $c$, since the conditional support is full. These $a$ are dense by full support of the raw variables and the triangular map. Apply continuity.

Consequently (2) holds with centering under any new private law keeping the formal $a$ fixed, even if the public parts of earlier raw answers have changed. This will let us discard the same private remainders identically. A later private normalization will be made only at an index with a positive reference pivot.

## Reference law given the trained public data

For the moment use real Gaussian inputs and unperturbed real training. Compute the following public quantities using the trained vectors and matrices. They define one private reference site law per site $i$. Use independent standard normal coordinates $z$ for the initial fresh vectors and row and one for each retained private basis answer, as above. Use the notation
$$
     P_i f_i=\mathbb E_z f_i(z),\qquad
     \langle f,g\rangle_0=\frac1n\sum_{i=1}^n P_i(f_i g_i).
$$
Process raw queries in order, using their input fields $f=(f_i(z))$ in the current construction. At each model query form
$$
       \mu_i=P_i f_i,\qquad A=\bar M_{\rm trained}\mu               \tag{4}
$$
in the indicated orientation. At fresh queries set $\mu=A=0$. There is no need to normalize any public inputs in (4). For $f-\mu$ use Gram–Schmidt against the earlier private basis in the same orientation with inner product $\langle\ ,\ \rangle_0$. Retain exactly the positions giving new private basis elements in the untrained construction. For a retained input denote the normalized remainder by $h_j$ and use the answer
$$
            R^0_j=r_j+y_j,\qquad
            r_j=\sum_l h_l m_{jl},\qquad m_{jl}=\langle h_j,y_l\rangle_0,
                                                                    \tag{5}
$$
with earlier opposite private inputs $l$ and a new independent normal $y_j$ from $z$. Use the same expansions of the inputs for the answers, adding $A$ to the private expansion at a model call. One uses a fixed sufficiently small positive lower cap inside each square root for the squared length of a retained remainder. Take it below one quarter of the smallest positive squared private pivot in the untrained construction, using any positive cap if there are none. We show below that these caps are inactive except on probability $\nu$.

Whenever the caps have been inactive, the construction is exact as an input decomposition. At a proposed zero private remainder (3) depends only on the fixed $a$ at each site, so (2) holds for the new centering, including pointwise throughout the private space. The residual raw answer put in $a$ is also public since the private expansions cancel. This proves the induction. The identity for actual private inputs holds even if the normalized private answers have arbitrary numerical values in place of (5): the public residual coordinates in $a$ do not change if all raw answers are assembled with the same private coefficients and the same $A$'s. Thus (3) has the same value, which is $\mu_j-\sum_l\lambda_{jl}\mu_l$ at the site. Equivalently, at each retained private input we compute its actual version by subtracting $\mu$ and the previous components with the public Gram coefficients and dividing by the public pivot. At a skipped one the stated subtraction has identically zero remainder. The triangular coefficients on the retained raw private parts make (2) equivalent to this assertion. Each $h_j$ for a model query in the reference law has $P_i h_{j,i}=0$ at **each** $i$.

For later use, any reference inner product in (4)–(5) or in the Gram computation is a scalar empirical mean of a tame site function of previously computed public data. Indeed the private fields are finite formulas in those data and $z$ with tame operations, and Gaussian integration preserves tameness. At zero remainders use the projection onto earlier inputs without normalizing the residual. The reference construction including the caps therefore gives a fixed program of the type in [[EMPIRICAL_STABILITY]] when implemented using the original Gaussian matrices, as explained next.

## The pivots and public bounds

Write $c_n=\eta n^{-\sigma}$ with the implemented rate, so $c_n=o(1)$. By [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] use rescaled adjoints in training. A trained normalized square matrix, in the chosen orientation, has the form
$$
       \bar M_{\rm init}-c_n\sum_j a_j b_j^\top/n                     \tag{6}
$$
with a bounded number of terms, swapping factors for the opposite orientation. All vector adjoints, row updates and vector updates use only the operations of [[EMPIRICAL_STABILITY]]. A row product initializing the backward pass uses the row and input as rescaled adjoints. Final scalar losses never enter any such computation. The absence of maxima in the loss ensures continuity and the fixed polynomial description of reverse mode. Formula (6) uses a scalar empirical mean and site operations for each extra term of a product. It follows that all scalar quantities of the public calculation change by $o(1)$ when replacing $c_n$ by zero, and all vectors change by $o(1)$ in any required normalized empirical $L^p$, on events of probability $1-\nu$. Maximum coordinates are $\widetilde O(1)$ and empirical moments bounded by constants to any fixed required orders on those events.

It remains to check the pivots at $c_n=0$. On the same initial model, construct the public fields $c_i$ of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]] using the fixed untrained public basis and its actual answers, with innovation coordinates obtained by subtracting (1). This is an auxiliary comparison only. By the public concentration proof there, for any fixed finite list of tame tests the empirical means on $c_i$ converge to the reference expectations, the coordinates have maxima $\widetilde O(1)$, and all required empirical moments are bounded, outside probability $\nu$. For clarity, the desired accuracy and failure probability can be obtained by truncating the independent innovations at $b$ and applying the bounded-variable exponential bound for each test at tolerance $b^{C}/\sqrt n$ with $C$ sufficiently large. The public basis has limiting Gram identity. Conditional Gaussian projection for each new public query then gives a response equal to (1) plus a coordinate error $\widetilde O(n^{-1/2})$, using its independent innovation. In detail the same-side coefficients differ from zero by $\widetilde O(n^{-1/2})$, the opposite coefficients from $\mathbb E_0(h_j y_l)$ by that amount, and the scale from one by that amount. The projected-out innovation has coefficients $\widetilde O(n^{-1/2})$ in the earlier opposite inputs. These statements follow from the empirical products in (5) of that theorem and orthonormality at the reference law. Tame operations transfer the errors on the boxes with a further polylogarithmic factor. Induction over the fixed list proves the stated version.

Evaluate the original untrained reference functions at $c_i$ and still-independent private $z$. Their public contribution to the raw answer at a model query is exactly $\bar M_{\rm init}(P f(c_i))_i$, by the public basis identities and choice of actual public answers. For these fields all inner products under $\langle\ ,\ \rangle_0$ converge to the untrained population products by the preceding concentration applied to the integrated tests. Compare this construction to (4)–(5) at $c_n=0$. By induction the site fields differ by $o(1)$ in every required norm
$$
                  \left(n^{-1}\sum_i P_i |f_i|^p\right)^{1/p}.
$$
Indeed local tame operations use Hölder and higher moments, and taking $P_i$ uses Jensen. The public multiplication in (4) transfers normalized $L^2$ errors by the spectral bound and any required $L^p$ errors by interpolation with larger bounded moments in both constructions. The private Gram coefficients converge by the inner product comparison, including the positive pivots since the caps are strictly below their limits. The private answers (5) then obey the induction by the same inner product estimates. There are only finitely many moments needed, and one can begin with all the larger ones required. This proves the pivot convergence at $c_n=0$, and hence at the actual rate. In particular on the good event all retained pivots have fixed positive lower bounds with slack.

## Public Gaussian conditioning

Use the padded training and completion of [[TRAINING_AND_FRESH_FACTORS]], including in the public query list also every (4), with a separate new padding coordinate for each. In detail, enlarge every initial Gaussian model matrix to size $n'=n+O(1)$ with independent standard normal coordinates, taking enough new coordinates for the full public list. Each call on its Gaussian part uses the input extended by $\epsilon e_j$ in the extra coordinates, $\epsilon=2^{-\lfloor b^{3/4}\rfloor}$, with $j$ new each time. Record the full response. Use the first $n$ coordinates with the original $1/\sqrt n$ normalization for the program. For the finite rank terms of (6) always use just the original coordinates. Other training data can be fixed in advance. The perturbation of the public program costs $\nu$ in every site and scalar on the boxes: with the positive caps the local and integrated functions have polynomial Lipschitz bounds, and the fixed list amplifies by at most a polynomial in $n$. Thus all bounds just proved persist with slack.

Take the training information, public queries and public parameters in (4)–(5) as $\Theta$. Conditional on $\Theta$, the padded initial matrices are
$$
                         K+Q_V G Q_U                                \tag{7}
$$
using the independent completions there, for independent standard Gaussian $G$ independent of $\Theta$. Here $U,V$ are the known input spaces in the two orientations, $Q$ denotes projection onto the orthogonal complement, and $K$ is known in a bounded-rank representation. For an actual private basis query on input $H$, extend $H$ by zeros and use the operator
$$
                         B+Q_V G Q_U/\sqrt n ,                       \tag{8}
$$
where $B$ is $K/\sqrt n$ plus the corrections in (6) extended by zeros. Use only the first $n$ coordinates of the answer. Throughout the proof a fresh matrix has no public part, acts on dimension $n$, and has $B=0$ and empty known spaces.

On the public good event $B$ is a sum of boundedly many outer products $a b^\top$ with both Euclidean norms bounded by constants, allowing the constants to depend on the program. For (6) use the empirical second moments of $a_j,b_j$. For $K$ use orthonormal bases of $U,V$ in the two terms $M\Pi_U+\Pi_V M Q_U$ and the spectral bound for the normalized padded initial $M$. These bounds on **known** vectors and factors, and the previously proved bounds on the public calculation, can all be expressed as conditions on $\Theta$ itself. The argument uses the spectral event only to bound the probability of their failure.

At every retained raw model call the reference program now uses $A$ from the padded public call, plus (8) applied to the private part using the expansions already proved. Thus compared to a product on the full input using the top left trained matrix, only the additive response to the public padding of (4) is extra. On the good event the difference is $\nu$, including propagation through all subsequent products, since this comparison uses just the original raw product formulas with fixed linear identities, and the ordinary inference operations have polynomial Lipschitz bounds. The comparison to the discrete program, including training, follows as in [[TRAINING_AND_FRESH_FACTORS]]. In particular the transfer to $m_F$ has $L^2$ error $\nu$, and the expected conditional variance of $F$ given $\Theta,G$ is $V_N+O(\nu)$. On bad public data one may define a bounded fallback, charging the exceptional probability. For the smoothing condition the same raw product formulas with fixed public additive terms apply at any $G$. They have polynomial Lipschitz bounds on polynomial boxes, including in $G$ for fixed good $\Theta$. This gives (2) of [[PERMUTATION_AVERAGED_QUERIES]] by coupling on the same private seed, using arbitrarily large fixed smoothing exponents. In particular no differentiability of the inference nonlinearities is needed.

## Comparing the independent simulation with the reference law

In the private computation let $H_j$ denote the actual version of the normalized input $h_j$, using the public Gram coefficients. These are private basis queries before orthogonalizing the realized vectors. For a model matrix let $E$ be a matrix of orthonormal columns for $U$, and $E'$ such a matrix for $V$. For earlier realized unit queries to the same matrix write $u_l$ for the input and $R_l$ for the full answer of $G$ on $u_l$ in its orientation, without the factor $1/\sqrt n$. In formulas with a current query, subscripts $l\parallel j$ mean earlier queries in its orientation, and $l\perp j$ mean earlier queries in the opposite orientation of the same matrix. Use
$$
 \begin{split}
  d_j&=E^\top H_j,\qquad c_{jl}=u_l^\top H_j\quad(l\parallel j),\\
  X_j&=H_j-E d_j-\sum_{l\parallel j}u_l c_{jl},\qquad
  D_j=\|X_j\|,\qquad u_j=X_j/D_j,\\
  \alpha_{jl}&=u_l^\top y_j,\qquad
  \beta_{jl}=R_l^\top u_j \quad(l\perp j),\\
  R_j&=y_j+\sum_{l\perp j}u_l(\beta_{jl}-\alpha_{jl}),\\
  T_j&=(D_j/\sqrt n)R_j+\sum_{l\parallel j}R_l\,c_{jl}/\sqrt n,\\
  S_j&= B H_j+T_j-E'E'^\top T_j .
 \end{split}                                                        \tag{9}
$$
In the first line $H_j$ has padding zeros. In the last line take the first $n$ coordinates. Here $S_j$ is the actual answer to the private basis query, and $y_j$ the response of [[ADAPTIVE_GAUSSIAN_QUERIES]]. In particular $y_j$ is an independent standard normal vector in the independent simulation. Equations (9) recover $G u_j$ by the prior opposite answers and then implement (8). The independent padding of the query theorem is ignored since its projection cancels in $R_j$. A zero remainder can always be completed by an auxiliary random direction orthogonalized against $E$ and the preceding same-side directions. Its answer enters $T_j$ with coefficient zero. For fresh matrices the same formulas are used with the empty spaces and $B=0$. These calls can be made entirely with private innovations without accessing any actual fresh Gaussian matrix. Their simulation is exact in conditional law by Gaussian conditioning on their earlier queries, including for fixed model data and matrices.

In the independent simulation use the very same initial private site values and $y_j$ as in the reference law (5). For the extra coordinates take $h_j=0$ and $R_j^0=y_j$ there when comparing with the full answer $R_j$ in (9). We claim that, except on probability $\nu$,
$$
       \|H_j-h_j\|+\|\sqrt n\,u_j-h_j\|
           +\|R_j-R_j^0\|+\|S_j-R_j^0|_{[n]}\|=\widetilde O(1),      \tag{10}
$$
where vector norms are unnormalized Euclidean. In the last term the comparison is on the first $n$ sites.

To prove this, condition on good public data. Every component of every reference field is bounded by $\operatorname{poly}(b)$ on local Gaussian boxes of radius $b$. The field inner products on the private draws differ from their reference averages by $\widetilde O(n^{-1/2})$, by truncating the independent site blocks to those boxes and applying the exponential bound to the sums. The truncation affects all fixed moments by $\nu$ by polynomial growth. For model queries $h_j$ and $R_j^0$ are centered at every site. Their inner products with any fixed known vector of bounded Euclidean norm, including any factor of $B$ or basis vector of the known spaces, are $\widetilde O(1)$ by the weighted version of the same bound. Use these estimates for the fixed list of inner products needed below.

By the local operations and input expansions with bounded coefficients and pivots, the first term of (10) follows inductively from the earlier terms of (10). In fact the fields have maximum entries $\widetilde O(1)$, and on such boxes the local Lipschitz constants are $\widetilde O(1)$. Therefore
$$
           d_j,c_{jl},D_j-\sqrt n=\widetilde O(1)
$$
by the known-vector bounds, earlier estimates on $\sqrt n\,u_l$, and same-orientation orthonormality under $\langle\ ,\ \rangle_0$. This proves the second term of (10). Next $\alpha_{jl}=\widetilde O(1)$ since $y_j$ is independent of earlier inputs, and
$$
                  \beta_{jl}=\sqrt n\,m_{jl}+\widetilde O(1).        \tag{11}
$$
Indeed (10) at earlier queries and the current input replace $\beta_{jl}$ by $(R_l^0)^\top h_j/\sqrt n$ to that accuracy. The reference inner product $\langle r_l,h_j\rangle_0$ is zero because $r_l$ is a linear combination of earlier same-orientation basis inputs for $j$. Apply the empirical estimates to (5). Substitution gives the third assertion of (10), and $\|T_j-R_j^0\|=\widetilde O(1)$. Finally the coefficients of $B H_j$ in its known factors and the entries of $E'^\top T_j$ are $\widetilde O(1)$ by the same known-vector bounds. This proves (10). The proof covers fresh queries too since the known-vector estimates are then unnecessary. It gives the overlap condition of [[ADAPTIVE_GAUSSIAN_QUERIES]] by independence of the two private reference copies and sitewise centering for model queries, as in [[LOCAL_REFERENCE_DIRECTIONS]].

## Frozen transcripts and finite computations

In (9) use separate scalar reductions for all inner products and sums of squares, including the coefficients of $B H_j$ and $E'^\top T_j$. Use the finite transcript implementation of [[DENSE_FEEDBACK_WITH_SITE_DATA]]. In forming local direction formulas at a fixed transcript impose caps of size $\operatorname{poly}(b)$ on
$$
   d_j,\ c_{jl},\ D_j-\sqrt n,\ \alpha_{jl},\
       \beta_{jl}-\sqrt n\,m_{jl},\ b_*^\top H_j,\ E'^\top T_j ,
                                                                    \tag{12}
$$
where $b_*$ ranges over the right factors in $B$. Use powers with sufficient slack. These caps are inactive on the event just proved. They can be applied directly to scalar results, including computing $D_j$ from its sum of squares with a lower safeguard on the squared argument. Use a separate cap for each component of a vector of coefficients. All other quantities can be computed by fixed polynomially Lipschitz operations near the good event. In particular $\sqrt n/D_j$ is bounded by two for large widths. On good draws this gives the required simulation to any prescribed accuracy $n^{-A}$ by the integer reductions at sufficiently fine fixed inverse polynomial mesh. A polynomial number of possible transcripts follows because the number of reductions is fixed and the scalar ranges are polynomial. The output uses its own final scalar reduction.

Take the reference functions in (1) of [[LOCAL_REFERENCE_DIRECTIONS]] to be the model $h_j$ evaluated in the reference construction on the site draws, with zero extension to the extra sites. For every potential transcript and any local inputs in the boxes, the resulting discrepancies of $\sqrt n\,u_{j,i}$ from $h_{j,i}$ are bounded by
$$
         p_i=\operatorname{poly}(b)
              \left(n^{-1/2}+\sum_{v\in\mathcal V}|v_i|\right),       \tag{13}
$$
where $\mathcal V$ contains all known bases and left factors for all orientations. To verify (13), use exactly the induction of (10) entry by entry, now using the caps (12) in place of the estimates on the scalar reductions. Specifically, earlier answers with errors of this form give the same form for $H_j-h_j$ by the local Lipschitz bounds. In computing $\sqrt n\,u_j$, known directions have coefficients $\widetilde O(1)$, earlier unit directions are entrywise $\widetilde O(n^{-1/2})$, and $\sqrt n/D_j=1+\widetilde O(n^{-1/2})$. In $R_j$, the leading opposite terms are $(\sqrt n\,u_l)m_{jl}$, and all remaining terms besides $y_j$ are entrywise $\widetilde O(n^{-1/2})$. The same holds in $T_j$. The known terms in $S_j$ have precisely the form allowed by (13). At every such step powers of $b$ can be increased, since the number of steps is fixed. This also bounds all entries used in the induction by $\operatorname{poly}(b)$. Local arithmetic errors of size $n^{-A}$ for $A\ge1$ fit in (13). The squared sum of (13) is $\operatorname{poly}(b)$ by the known norm bounds. These estimates use no assumption about consistency of the frozen transcript with the site inputs.

Preparing (4)–(7) takes $\widetilde O(n^2)$ work and printing. In (4)–(5) and for the moment condition of [[LOCAL_REFERENCE_DIRECTIONS]], integration at the site has fixed dimension. For fixed supplied public parameters the fields are continuous piecewise polynomials in the local normals, with a fixed number of operations, and all constants can be approximated before the integration. The local integration proof of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]] gives the required precision at $\operatorname{poly}(b)$ per site. Errors in supplied parameters have polynomial amplification on boxes by tameness with the fixed positive caps, and Gaussian tails and quantile coupling change the reference moments by $\nu$. In particular the centered reference means are available to that accuracy. One may use $2^{-\Omega(b)}$ guard accuracy for all reference data independent of the coarser mesh for the private transcript.

For clarity, the numerical preparation of (7) uses the entire padded public query list including (4). Every new public input has a coordinate $\epsilon$ on which all earlier same-orientation inputs vanish, so normalized bases and $G$ can be formed as in [[TRAINING_AND_FRESH_FACTORS]] with error amplification $n^{O(1)}\epsilon^{-O(1)}$. The coupling of training bits with normals and the public arithmetic to $O(2^{-b})$ input accuracy thus give $2^{-b+o(b)}$ coordinate error outside probability $\nu$. Use independent public rounding as in [[DENSE_FEEDBACK_WITH_SITE_DATA]], for instance mesh $2^{-\lfloor b/3\rfloor}$. In the comparison condition on the exact public data and these rounding coins. The reference-site functions evaluated on rounded parameters differ by $\nu$ from those on exact parameters, so their means are negligible and (13) holds with slack. Agreement of rounded data throughout the estimator fails with probability only $\nu$. The completed matrices are used only at the final polynomial evaluations. The private site and transcript loops, Gaussian simulations and public rounding have the uniform printing costs established in the cited results.

Thus all hypotheses of [[LOCAL_REFERENCE_DIRECTIONS]] hold. Its order-zero estimator needs only $n$ independent simulations in addition to the public preparation. At every order $k\ge1$ it uses $\widetilde O(n^{k+2})$ work, including the common cycle calculations. With the advice construction and transfers already given this proves the theorem.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

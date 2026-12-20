# STATEMENT

**Lemma 46.** Every $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES]] with no maximum in the loss admits, for each integer $k\ge0$, a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The inference program can have arbitrary maxima, reused and transposed square matrices, and a row or mean readout. No polynomial rate of convergence of $\eta N^{-\sigma}$ is required.

This proves the positive-step case of Theorem 32(a). We use [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]] to allow the private reference law at a site to adapt to its entire public training history.

Write $n=N$, $\widetilde O$ for powers of $b$ of [[WIDE_ARCHITECTURE]] in costs or bounds, and $\nu=O_D(n^{-D})$ for every fixed $D$. The positive training step count is fixed. Zero steps are covered by [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]]. The case without live square products is [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Terminal sums|Terminal sums]]. A live square product gives $t_I=\Omega(n^2)$. Use the training advice and the branch for few surviving bits of [[TRAINING_AND_FRESH_FACTORS]]. These arguments through the small-$t_I$ branch require no fresh factor, and work for $k=0$ as well. It remains to consider the branch with training draws available.

# PROOF

## Local reference directions

This criterion for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] uses centered site estimates with independent reference inputs. A direction can be a function of responses at many earlier calls with no new factor independent of those responses. Use the notation and preparation conventions of [[DENSE_FEEDBACK_WITH_SITE_DATA]], including public data $\Theta$, independent standard Gaussian matrices $G$ of dimension $n'=n+O(1)$, $n=N$, clipped output $F$, independent simulation, $\nu$ and $\widetilde O$.

### Criterion

Use the queries of [[ADAPTIVE_GAUSSIAN_QUERIES]], ignoring the independent padding as in (4) of [[PERMUTATION_AVERAGED_QUERIES]]. Assume the following conditions.

* The transfers to $\Theta,G$ and from $m_F$ and $V$ to the target and variance are as in [[DENSE_FEEDBACK_WITH_SITE_DATA]], with $t_I=\Omega(n^2)$. For order zero require public preparation in $\widetilde O(n^2)$. The smoothing estimate (2) of [[PERMUTATION_AVERAGED_QUERIES]] holds.
* Given the public data the independent simulation takes $\widetilde O(n)$ work. For any fixed accuracy exponent we have the finite transcript implementation of [[DENSE_FEEDBACK_WITH_SITE_DATA]] to that accuracy, with external scalars, allowing a separate independent output draw, and independent site blocks $X_i$. Block $i$ includes the independent response coordinates $y_{t,i}$ for every query $t$. For each potential transcript $a$ there are local versions $U_{t,i}(X_i,a)$ of $\sqrt n\,u_{t,i}$ bounded by $\operatorname{poly}(b)$. On actual draws the stated approximation includes directions and responses. Exceptional probabilities may be $\nu$ or any required fixed inverse power.
* There are reference functions $h_{t,i}(X_i)$, depending also on the public data but independent of the transcript and external draws. They are bounded by $\operatorname{poly}(b)$, have negligible mean, and use no response at or after $t$. For all potential transcripts and all local draws,
$$
          |U_{t,i}(X_i,a)-h_{t,i}(X_i)|\le p_i,\qquad
                  \sum_i p_i^2\le \operatorname{poly}(b).             \tag{1}
$$
The profile can depend on public data. These conditions are required on good public data with exceptional probability $\nu$ or any required fixed inverse power. All fixed moments at one site of the joint list of $h_{t,i},y_{t,i}$ can be supplied to negligible error in $\operatorname{poly}(b)$ work. Reference functions can employ guard bits beyond the precision of the transcript.
* In the exact independent simulation the direction overlaps obey (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]]. This follows, for instance, if the exact counterparts of (1) hold on actual draws except with probability $\nu$, with the same independent centered reference site law and truncation to Gaussian boxes. Indeed apply concentration for bounded independent variables to $\sum_i h_{t,i}\widehat h_{t,i}$ in two independent runs given $\Theta$, and bound the cross terms by Cauchy–Schwarz.

All costs include printing, and the comparisons of implementations hold for the independently rounded public data as in [[DENSE_FEEDBACK_WITH_SITE_DATA]].

**Theorem.** Under these conditions there are pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every integer $k\ge0$, with the stated preparation budget at that order. The result preserves advice-freeness of preparation.

### Proof

Use the Hermite cutoff and coefficient identity of [[DENSE_FEEDBACK_WITH_SITE_DATA]]. Use its notation for an assignment of the $e>0$ occurrences, an exact partition $\tau$ of the endpoints and site marks $g_{ia}$ in its (5), writing $a$ in a vertex subscript for a vertex of $\tau$. Let $g^0_{ia}$ be the mark with every tail replaced by $h_{t,i}$, and put $\mu^0_{ia}=\mathbb E g^0_{ia}$. These means only depend on the public data. Use a fixed common dyadic approximation for all samples. At every site, even with all transcript values fixed,
$$
                     |g_{ia}-g^0_{ia}|\le \operatorname{poly}(b)p_i .
$$
Here product and Hermite evaluation can use exact dyadic arithmetic on the separate factors. The response factors use local seed coordinates directly. A negligible numerical error in this inequality is harmless.

Apply [[CENTERED_SITE_MARKS]] to $g^0$ as centered types, and to $g-g^0$ as uncentered types, using the same scalar and frequency. The second part of each estimated factor is bounded by a constant times its local bound, by (8) and (10) there, including flagged sites. By multilinearity on distinct labels the resulting estimate has the prescribed expectations with multiplier $F-F'$ from (6) of [[DENSE_FEEDBACK_WITH_SITE_DATA]]. For each vertex its unary vector is
$$
                   w_a=\mu^0_a+q_a,\qquad \|q_a\|_2\le\operatorname{poly}(b).
                                                                    \tag{2}
$$
Both vectors on the right and the scalar from the panel calculation are bounded by $\operatorname{poly}(b)$ entrywise.

For a leaf or for the vertex with a specified latest assigned head, $\mu^0_a$ is negligible. At an outgoing leaf this is centering of $h$, and at an incoming leaf it is the zero mean of the Hermite polynomial. At the specified vertex the Hermite in the latest independent response has positive degree and the remaining factors are independent of it. Put the whole $w_a$ in the second term at such vertices. Expand (2) at every other vertex. Call a vertex marked if we use the second term.

Apply inclusion-exclusion for distinctness. In each resulting unrestricted graph mark a merged vertex if it contains any mark. A marked weight has squared norm at most $\operatorname{poly}(b)$, and an unmarked weight is **the same vector in all samples**, depending only on public data. Every leaf is marked, since merging two or more vertices cannot produce a leaf before Wick contractions. There is at least one mark. With $v$ vertices and $z$ marks, put $s=e-v+z$. Consequently
$$
     s\ge 1+\lfloor x/2\rfloor,\qquad
     x=\sum_a(\deg a-2)_+=2(e-v)+l ,
$$
where $l$ counts leaves. Indeed $z\ge\max(1,l)$. The squared norm estimate (8) of [[DENSE_FEEDBACK_WITH_SITE_DATA]] is $\widetilde O(V_*n^{-s})$ up to any required error. This gives $V_*=O(V_N)$ by the same cutoff and total variance argument there, including when $k=0$.

Omit terms with $s>k$. Use $n^{k+1-s}$ samples of every term with $s\le k$, and $n^{k+1}$ independent simulations of the constant term. For $s\ge2$ each sample costs $\widetilde O(n^{s+1})$. At $s=1$ we show that Wick evaluations need only a common $\widetilde O(n^3)$ preparation and $\widetilde O(n^2)$ per sample. This case arises only for $k\ge1$.

If $s=1$, then $x=2-2z+l\le 2-z$. Thus $z\le2$ and $x\le1$. Expand Wick pairings as in [[MOVING_VERTEX_WEIGHTS]], with unary vectors multiplied upon identification. In the ordinary graphs, trees cost $O(n^2)$ per sample and cycles with all but one weight fixed can be evaluated by precomputing the diagonal of the product around the cycle, excluding that weight. This costs $O(n^3)$ once and $O(n)$ for each inner product.
* For $z=2$ there is no excess, both marks are leaves, and they remain leaves or isolated whenever they occur in reduced graphs. Indeed deleting paired incidences and identifying a marked degree-one label with a label of degree at most two leaves degree at most one. Thus cycles have fixed weights.
* For $z=1$ at most one vertex is variable. If it started on a graph of excess zero the cycle calculation suffices. With excess one it started at the unique leaf. A pairing that identifies a marked leaf with a degree-three vertex can raise its degree to two, but then consumes the only excess, leaving none. This follows by removing the paired incidences one end at a time as in [[MOVING_VERTEX_WEIGHTS]]. Otherwise, while excess one persists, the mark can only be at a leaf or an isolated vertex. Thus in a cycle with an attached path only the path can have variable weights. Its message is an arbitrary vector at the attachment, handled by the precomputed diagonal. Deleting loops and combining parallel edges can only lower degrees.

This proves the required cost. All common preparation is on identical rounded public data and the same completed matrices, independently of the coefficient simulations. The error calculation, rounding, clipping and budget conventions of [[DENSE_FEEDBACK_WITH_SITE_DATA]] now apply, including at order zero where only the constant term is computed. This proves the theorem.

## Terminal sums

This result for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] also includes order zero of Theorem 32 without live square products when the loss has no maximum. Put $n=N$ and use $\widetilde O$ for powers of $b$ in [[WIDE_ARCHITECTURE]], and $\nu=O_D(n^{-D})$ for every fixed $D$.

Suppose a regular program without live square products has real inference
$$
       \operatorname{clip}_{[0,2]}
                 \left(\lambda_n\sum_{i=1}^n f(w_i,Z_i)\right),       \tag{1}
$$
where $\lambda_n=1/n$ or $1/\sqrt n$, the $w_i$ are fixed-length tuples of model words at the sites and the $Z_i$ are independent fixed-dimensional standard Gaussian vectors. The function $f$ uses a fixed expression of rational coefficients, sums, products and maxima. Assume an ordinary real reduction as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], with the used bits of the words available and $\Omega(n)$ inference edges. Require on an event of probability $1-\nu$ that the actual model words have magnitudes at most $\operatorname{poly}(b)$ and a fixed positive fraction of the $w_i$ occur in each required fixed open box. It suffices to use the single box described below.

Then an advice-free estimator has squared error $\nu$ with size and printing $\widetilde O(n)$. In particular this holds for every scalar-free lazy architecture of [[CLASSES]] without live square products if its loss has no maximum, in the case of (1).

### Completing words

If $f$ is independent of the fresh argument, use the real reduction directly with minimum-magnitude model completions. Otherwise on some product of rational open boxes $B\times D$ the function is polynomial and, for a fresh coordinate, its partial derivative is bounded away from zero. Indeed off finitely many zero sets of nonzero polynomials the evaluation is locally polynomial. If all fresh derivatives vanished there, on almost every line parallel to a fresh axis the polynomial pieces would be constant on each interval and continuous across the endpoints. Continuity then gives independence everywhere. Shrink the boxes to get compact closures inside the polynomial piece, with bounded derivatives and the positive lower bound.

From the model bits choose any valid completion in $B$ at every site where possible, otherwise use minimum magnitudes. Intersect the prescribed bits with binary prefix intervals for each coordinate of $B$, in $\operatorname{poly}(b)$ steps by the digit construction of [[LOCAL_COMPUTATION|Lemma 4]]. Any actual tuple in $B$ makes this possible. On the good event the completed words $\widehat w_i$ thus have both properties. Even if unused bits are completed differently from their training values the rounded inference is unchanged, by pruning. The real reduction with these completions therefore gives the required accuracy for the conditional mean, by coupling the independent fresh draws.

### The sum law

Take each $Z_i$ conditioned on the box $[-b,b]$ in every coordinate, losing probability $\nu$. Write $Y_i=f(\widehat w_i,Z_i)$, $m_i=\mathbb E Y_i$, and
$$
        T=n^{-1/2}\sum_i(Y_i-m_i),\qquad
        \psi(x)=\operatorname{clip}_{[0,2]}
                    \left(\lambda_n\sum_i m_i+\lambda_n\sqrt n\,x\right).
$$
Here $|Y_i|\le L=b^{C_1}$ for a fixed $C_1$. All calculations can have deterministic caps on inputs outside these bounds. The variables with $\widehat w_i\in B$ satisfy
$$
                  |\mathbb E e^{itY_i}|\le \exp(-c\min(t^2,1)).     \tag{2}
$$
In fact their laws dominate a fixed mass times a uniform law on an interval of fixed positive length, with center allowed to depend on the site. Restrict to a smaller box in $D$, integrating first in the selected coordinate. The derivative bounds give an image interval of uniformly positive length and a density lower bound there. The other sides can be chosen small enough for all these intervals to have a common subinterval at the site, using bounded derivatives and positive Gaussian density. Formula (2) follows from the absolute value of the characteristic function of the uniform law, which is $|\sin x/x|$ at a fixed nonzero scaling of $t$.

Smooth $T$ by adding an independent centered Gaussian of standard deviation $2^{-b}$, changing the expectation of $\psi$ by $\nu$ by its Lipschitz bound. By the exponential inequality for sums of bounded variables the contribution outside $|x|\le R=b^2 L$ is $\nu$. Use the Gaussian Fourier identity and Fubini for the smoothed density. In that integral, frequencies $|\omega|> b$ have total absolute contribution to the density bounded by
$$
       O\left(\int_b^{\sqrt n}\exp(-c'\omega^2)\,d\omega+
                          2^b\exp(-c'n)\right)=\nu
$$
by (2) on a fixed fraction of sites. On $|\omega|\le b$ delete the smoothing factor at negligible cost. Thus it suffices to integrate
$$
 \frac{\psi(x)}{2\pi} e^{-i\omega x}
          \prod_i\mathbb E\exp\left(i\omega(Y_i-m_i)/\sqrt n\right)
$$
on $[-R,R]\times[-b,b]$.

### Polynomial arithmetic

Use Taylor series in $\omega$. Bound a series by the sum of the absolute coefficient values times the corresponding powers of $2b$, using also $R$ for $x$. The factor for one site has constant term one, linear coefficient zero, and higher-degree norm at most $C b^2 L^2/n$ by the exponential series. Hence the product, or any subproduct, has norm at most $\exp(C b^2 L^2)$. The other exponential has norm at most $\exp(2bR)$. Truncate throughout above degree $J$ with $J$ a sufficiently large fixed multiple of $b^2 L^2+bR+b$. This gives the correct coefficients through $J$, with uniformly negligible tail on the integration box since the omitted terms gain $2^{-J}$.

Compute each site moment through degree $J$ to the requisite guard precision by local integration in [[LOCAL_COMPUTATION|Lemma 4]]. Here the powers have polynomial degree in $b$ on a fixed list of polynomial pieces and can be expanded first by polynomial arithmetic. The rectangular truncation and its normalizing mass use the same integration. All dimensions are fixed. Multiply the truncated series successively, at $\operatorname{poly}(b)$ work per multiplication. Use polynomial guard bits in $b$, since each new rounding error in the weighted coefficient norm is amplified by at most $2^{\operatorname{poly}(b)}$ over the remaining product by the subproduct bound. The same estimate holds for rounded site factors with norm errors at most $2^{-b}$. Integrate monomials exactly at dyadic endpoints, cutting at the two clipping thresholds of the approximated affine argument. One can use dyadic slopes bounded below by $1/(2\sqrt n)$, approximate the clipping thresholds by bisection, and use the coefficient norm bound to cover all rounding. Thus negligible final error suffices with polylogarithmic bit lengths. The estimates include uniform printing and the output is clipped. Exceptional events contribute $\nu$ by boundedness.

### Application to training

With no scalar operand in the loss, use the rescaled reverse program of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]]. Without a maximum it uses exactly the operations of [[EMPIRICAL_STABILITY]], with deterministic scalar $c_n=\eta n^{-\sigma}=o(1)$ and a fixed number of steps. A row parameter counts here as a vector. All trained rows and vectors differ from their initial draws by $o(1)$ in normalized empirical $L^2$, with maximum magnitudes $\operatorname{poly}(b)$, except on probability $\nu$. This persists under rounding by the same polynomial comparison as in that theorem on Gaussian boxes of radius $b$. For any given box $B$ for the relevant distinct model vectors and rows, a fixed smaller box with closure inside it has positive probability under the initial independent normals. A positive fraction of sites occur there except with probability $\nu$ by the bounded-variable exponential inequality. Only an $o(1)$ fraction can travel outside $B$ on training. This verifies the required properties. An empty list of model vectors is allowed.

Without live square products the scalar-free syntax before a final mean or row product is sitewise, and a row can be used only at that final step. This gives (1). A direct fresh scalar or a scalar computed entirely from constants is covered by scalar integration in [[FIRST_DENSE_PRODUCT]]. The threshold and finite-width conventions are as in [[LOCAL_MAXIMA_AND_SELECTORS]]. By [[REGULAR]] the error bound gives every order including zero.

## Assembling the trained estimator

### Formal queries

First fix the retained positions of all **inference** queries. The choices below are fixed by the architecture. They require no tests on varying data.

Use the formal construction of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]]. Begin with one free real variable for each original vector or row used by inference, treating trained parameters as original here. At a square product, consider the input as a function of the free variables so far. If it is in the linear span of earlier retained inputs in this matrix and orientation, use the identical combination of the corresponding answers. Otherwise retain it as a raw query and introduce a new free real variable for its answer. Ignore later variables when comparing earlier functions. These substitutions are identities of site functions on the full real space and apply at arbitrary numerical matrices. Coefficients may be rational: the functions are continuous piecewise polynomials with rational coefficients and the identities are linear systems on the polynomial coefficients on open cells, with continuity determining the boundaries. Each orientation keeps its own list.

Use the untrained reference law of the public and private queries in [[GAUSSIAN_TRANSCRIPTS|Lemma 3]] on these raw queries. We recall the construction. The reference site has independent standard normals in lists $c,z$ for public and private variables respectively. $P$ integrates out $z$. Start with model vectors and rows in $c$ and fresh vectors and rows in $z$. Given the reference input function $f_j$ of raw query $j$:
* For a model matrix split off $P f_j$ as public. The private input is $f_j-P f_j$.
* For a fresh matrix the private input is all of $f_j$.

On each matrix, orientation and list type do Gram–Schmidt with inner product $\mathbb E_0 fg$ in this law and keep the nonzero normalized remainders. Write $h_j$ for a retained basis input, specifying the list when necessary. Its normalized matrix answer in the reference law is
$$
                   r_j+y_j,\qquad
            r_j=\sum_{l}h_l\,\mathbb E_0(h_j y_l),                 \tag{1}
$$
where $l$ runs over earlier retained basis inputs to the same matrix in the opposite orientation and of the same list type. Append the independent standard normal $y_j$ to $c$ or $z$ according to list type. The raw answer is the linear combination of answers with the input expansion coefficients. In particular all coefficients are fixed numbers. A zero remainder vanishes identically as a function of $c,z$ by continuity and full support. Public fields use only $c$. The private basis inputs for model matrices and their answers have $P$-mean zero.

The reference law has full support on the original free variables and **raw** retained answers. Here is a verification covering a query for which neither list adds a basis element. The full list of all basis answers, public and private, has full support jointly with starting variables since (1) is a triangular translation of the independent innovations with a continuous triangular inverse. By induction suppose the earlier raw answers have full support jointly with starting variables. For one matrix and orientation the coefficient rows of all raw inputs so far, including the next one, on the two lists together are linearly independent. Otherwise the raw input functions would satisfy a nonzero linear identity on the earlier law, hence on the whole formal space by that support and continuity. The same argument applies with one list for a fresh matrix. Thus the linear map from all basis answers to all retained raw answers has full row rank, proving the induction step. In particular every retained fresh raw query adds a private basis input.

### Private identities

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

### Reference law given the trained public data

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

### The pivots and public bounds

Write $c_n=\eta n^{-\sigma}$ with the implemented rate, so $c_n=o(1)$. By [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] use rescaled adjoints in training. A trained normalized square matrix, in the chosen orientation, has the form
$$
       \bar M_{\rm init}-c_n\sum_j a_j b_j^\top/n                     \tag{6}
$$
with a bounded number of terms, swapping factors for the opposite orientation. All vector adjoints, row updates and vector updates use only the operations of [[EMPIRICAL_STABILITY]]. A row product initializing the backward pass uses the row and input as rescaled adjoints. Final scalar losses never enter any such computation. The absence of maxima in the loss ensures continuity and the fixed polynomial description of reverse mode. Formula (6) uses a scalar empirical mean and site operations for each extra term of a product. It follows that all scalar quantities of the public calculation change by $o(1)$ when replacing $c_n$ by zero, and all vectors change by $o(1)$ in any required normalized empirical $L^p$, on events of probability $1-\nu$. Maximum coordinates are $\widetilde O(1)$ and empirical moments bounded by constants to any fixed required orders on those events.

It remains to check the pivots at $c_n=0$. On the same initial model, construct the public fields $c_i$ of [[GAUSSIAN_TRANSCRIPTS|Lemma 3]] using the fixed untrained public basis and its actual answers, with innovation coordinates obtained by subtracting (1). This is an auxiliary comparison only. By the public concentration proof there, for any fixed finite list of tame tests the empirical means on $c_i$ converge to the reference expectations, the coordinates have maxima $\widetilde O(1)$, and all required empirical moments are bounded, outside probability $\nu$. For clarity, the desired accuracy and failure probability can be obtained by truncating the independent innovations at $b$ and applying the bounded-variable exponential bound for each test at tolerance $b^{C}/\sqrt n$ with $C$ sufficiently large. The public basis has limiting Gram identity. Conditional Gaussian projection for each new public query then gives a response equal to (1) plus a coordinate error $\widetilde O(n^{-1/2})$, using its independent innovation. In detail the same-side coefficients differ from zero by $\widetilde O(n^{-1/2})$, the opposite coefficients from $\mathbb E_0(h_j y_l)$ by that amount, and the scale from one by that amount. The projected-out innovation has coefficients $\widetilde O(n^{-1/2})$ in the earlier opposite inputs. These statements follow from the empirical products in (5) of that theorem and orthonormality at the reference law. Tame operations transfer the errors on the boxes with a further polylogarithmic factor. Induction over the fixed list proves the stated version.

Evaluate the original untrained reference functions at $c_i$ and still-independent private $z$. Their public contribution to the raw answer at a model query is exactly $\bar M_{\rm init}(P f(c_i))_i$, by the public basis identities and choice of actual public answers. For these fields all inner products under $\langle\ ,\ \rangle_0$ converge to the untrained population products by the preceding concentration applied to the integrated tests. Compare this construction to (4)–(5) at $c_n=0$. By induction the site fields differ by $o(1)$ in every required norm
$$
                  \left(n^{-1}\sum_i P_i |f_i|^p\right)^{1/p}.
$$
Indeed local tame operations use Hölder and higher moments, and taking $P_i$ uses Jensen. The public multiplication in (4) transfers normalized $L^2$ errors by the spectral bound and any required $L^p$ errors by interpolation with larger bounded moments in both constructions. The private Gram coefficients converge by the inner product comparison, including the positive pivots since the caps are strictly below their limits. The private answers (5) then obey the induction by the same inner product estimates. There are only finitely many moments needed, and one can begin with all the larger ones required. This proves the pivot convergence at $c_n=0$, and hence at the actual rate. In particular on the good event all retained pivots have fixed positive lower bounds with slack.

### Public Gaussian conditioning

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

### Comparing the independent simulation with the reference law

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
Indeed (10) at earlier queries and the current input replace $\beta_{jl}$ by $(R_l^0)^\top h_j/\sqrt n$ to that accuracy. The reference inner product $\langle r_l,h_j\rangle_0$ is zero because $r_l$ is a linear combination of earlier same-orientation basis inputs for $j$. Apply the empirical estimates to (5). Substitution gives the third assertion of (10), and $\|T_j-R_j^0\|=\widetilde O(1)$. Finally the coefficients of $B H_j$ in its known factors and the entries of $E'^\top T_j$ are $\widetilde O(1)$ by the same known-vector bounds. This proves (10). The proof covers fresh queries too since the known-vector estimates are then unnecessary. It gives the overlap condition of [[ADAPTIVE_GAUSSIAN_QUERIES]] by independence of the two private reference copies and sitewise centering for model queries, as in [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]].

### Frozen transcripts and finite computations

In (9) use separate scalar reductions for all inner products and sums of squares, including the coefficients of $B H_j$ and $E'^\top T_j$. Use the finite transcript implementation of [[DENSE_FEEDBACK_WITH_SITE_DATA]]. In forming local direction formulas at a fixed transcript impose caps of size $\operatorname{poly}(b)$ on
$$
   d_j,\ c_{jl},\ D_j-\sqrt n,\ \alpha_{jl},\
       \beta_{jl}-\sqrt n\,m_{jl},\ b_*^\top H_j,\ E'^\top T_j ,
                                                                    \tag{12}
$$
where $b_*$ ranges over the right factors in $B$. Use powers with sufficient slack. These caps are inactive on the event just proved. They can be applied directly to scalar results, including computing $D_j$ from its sum of squares with a lower safeguard on the squared argument. Use a separate cap for each component of a vector of coefficients. All other quantities can be computed by fixed polynomially Lipschitz operations near the good event. In particular $\sqrt n/D_j$ is bounded by two for large widths. On good draws this gives the required simulation to any prescribed accuracy $n^{-A}$ by the integer reductions at sufficiently fine fixed inverse polynomial mesh. A polynomial number of possible transcripts follows because the number of reductions is fixed and the scalar ranges are polynomial. The output uses its own final scalar reduction.

Take the reference functions in (1) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]] to be the model $h_j$ evaluated in the reference construction on the site draws, with zero extension to the extra sites. For every potential transcript and any local inputs in the boxes, the resulting discrepancies of $\sqrt n\,u_{j,i}$ from $h_{j,i}$ are bounded by
$$
         p_i=\operatorname{poly}(b)
              \left(n^{-1/2}+\sum_{v\in\mathcal V}|v_i|\right),       \tag{13}
$$
where $\mathcal V$ contains all known bases and left factors for all orientations. To verify (13), use exactly the induction of (10) entry by entry, now using the caps (12) in place of the estimates on the scalar reductions. Specifically, earlier answers with errors of this form give the same form for $H_j-h_j$ by the local Lipschitz bounds. In computing $\sqrt n\,u_j$, known directions have coefficients $\widetilde O(1)$, earlier unit directions are entrywise $\widetilde O(n^{-1/2})$, and $\sqrt n/D_j=1+\widetilde O(n^{-1/2})$. In $R_j$, the leading opposite terms are $(\sqrt n\,u_l)m_{jl}$, and all remaining terms besides $y_j$ are entrywise $\widetilde O(n^{-1/2})$. The same holds in $T_j$. The known terms in $S_j$ have precisely the form allowed by (13). At every such step powers of $b$ can be increased, since the number of steps is fixed. This also bounds all entries used in the induction by $\operatorname{poly}(b)$. Local arithmetic errors of size $n^{-A}$ for $A\ge1$ fit in (13). The squared sum of (13) is $\operatorname{poly}(b)$ by the known norm bounds. These estimates use no assumption about consistency of the frozen transcript with the site inputs.

Preparing (4)–(7) takes $\widetilde O(n^2)$ work and printing. In (4)–(5) and for the moment condition of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]], integration at the site has fixed dimension. For fixed supplied public parameters the fields are continuous piecewise polynomials in the local normals, with a fixed number of operations, and all constants can be approximated before the integration. The local integration proof of [[LOCAL_COMPUTATION|Lemma 4]] gives the required precision at $\operatorname{poly}(b)$ per site. Errors in supplied parameters have polynomial amplification on boxes by tameness with the fixed positive caps, and Gaussian tails and quantile coupling change the reference moments by $\nu$. In particular the centered reference means are available to that accuracy. One may use $2^{-\Omega(b)}$ guard accuracy for all reference data independent of the coarser mesh for the private transcript.

For clarity, the numerical preparation of (7) uses the entire padded public query list including (4). Every new public input has a coordinate $\epsilon$ on which all earlier same-orientation inputs vanish, so normalized bases and $G$ can be formed as in [[TRAINING_AND_FRESH_FACTORS]] with error amplification $n^{O(1)}\epsilon^{-O(1)}$. The coupling of training bits with normals and the public arithmetic to $O(2^{-b})$ input accuracy thus give $2^{-b+o(b)}$ coordinate error outside probability $\nu$. Use independent public rounding as in [[DENSE_FEEDBACK_WITH_SITE_DATA]], for instance mesh $2^{-\lfloor b/3\rfloor}$. In the comparison condition on the exact public data and these rounding coins. The reference-site functions evaluated on rounded parameters differ by $\nu$ from those on exact parameters, so their means are negligible and (13) holds with slack. Agreement of rounded data throughout the estimator fails with probability only $\nu$. The completed matrices are used only at the final polynomial evaluations. The private site and transcript loops, Gaussian simulations and public rounding have the uniform printing costs established in the cited results.

Thus all hypotheses of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]] hold. Its order-zero estimator needs only $n$ independent simulations in addition to the public preparation. At every order $k\ge1$ it uses $\widetilde O(n^{k+2})$ work, including the common cycle calculations. With the advice construction and transfers already given this proves the theorem.

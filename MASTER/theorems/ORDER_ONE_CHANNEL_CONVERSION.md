# STATEMENT

**Theorem 48.** For the initialized, fixed-depth ReLU network in [[DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK|Question 14]], the individual work exponents for erasures and noisy signs agree at $k=0$ and $k=1$. Their common value is zero at order zero and lies in $[0,1/4]$ at order one. At depth one both values are zero.

More precisely, either order-one decoder, together with its compiler, can be used to solve the other problem at the same exponent. The new compiler stores the wired weights. The new decoder needs a bounded number of calls and $\widetilde O(t_I)$ additional work including printing.

**Initialization control.** These are total-work exponents. Each call inside the new decoder includes the source compiler on the constructed weights. Thus a source of combined cost $B$ yields decoding cost $O(B)+\widetilde O(t_I)$. This gives short decoding at order zero and at order one for depth one. A short source decoder with expensive compilation alone gives no such guarantee. An infimum of zero need not be attained.

# PROOF

[[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]] gives the individual upper bounds. The exponents are nonnegative by definition. To prove equality at order one we combine evaluations on rotated first layers. We match the part of the conditional mean that is quadratic in the remaining Gaussian entries, then correct the fluctuation in the number of visible signs. This uses only the source guarantee averaged over its own law.

## 1. Separation of the input direction

Let $Y$ be the independent description, $m=\mathbb E[X\mid Y]$, $C=\operatorname{Cov}(X\mid Y)$ for real inputs. Conditional on $Y$, the radius $R=\|X\|/\sqrt N$ has normalized chi law independent of the direction $w=X/\|X\|$. The absolute coordinates come from a rotationally invariant normal, and the sign vector is independent of them. Put $e=m/\|m\|$ when nonzero, $P=I-ee^\top$, $\beta=\|m\|/\sqrt N$, $t=e^\top w$ and $v=Pw$. Restrict the erasure count to
$$
 |l-N/4|\le \sqrt N\,L,\qquad L=1+\log N.
$$
The complement has probability smaller than every inverse power by the bounded-summand exponential estimate. For both channels $\beta$ lies in a fixed compact subinterval of $(0,1)$ about $\beta_*=\sqrt{2/\pi}/2$ and $|\beta-\beta_*|=O(L/\sqrt N)$.

Use a first-layer orthonormal frame starting with $e$ and write the unscaled matrix as $[b,G]$ in that frame, where $b$ is a column of $N$ iid standard normals and $G$ is the independent residual array. Identify $v$ with its residual coordinates. Denote the downstream weights by $D$. Let $F_D(y)$ be the output including the first ReLU and final clamp at first preactivation $y$. Put
$$
 H_D(y)=\mathbb E_R F_D(Ry),\qquad
 B_j(t;b,D)=\mathbb E_g\big[H_D(tb+\sqrt{1-t^2}\,g)\,{:}g^{\otimes j}{:}\big],
$$
where $g$ is an independent standard normal in $\mathbb R^N$. The Wick tensor uses the derivatives of $\exp(\langle x,g\rangle-\|x\|^2/2)$ at zero. We have $0\le H_D\le2$. No regularity of $F_D$ is needed in the angular expansion.

The conditional mean at fixed weights is $\mathbb E_w H_D(tb+Gv)$. Its degree-$j$ Hermite coefficient tensor in $G$ at fixed $b,D$ is
$$
 K_j=\mathbb E_w\big[B_j(t;b,D)\otimes
            (v/\sqrt{1-t^2})^{\otimes j}\big]. \tag{1}
$$
Interleave the row and column indices in this tensor. The event $|t|=1$ has probability zero for $N\ge2$. Indeed $Gv/\|v\|$ is standard normal and the conditional Wick tensor of $G$ given this vector is its Wick tensor multiplied slotwise by $v/\|v\|$, by the Gaussian generating function. As in (6)–(7) of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]], the term is the contraction of $K_j$ with $ {:}G^{\otimes j}{:}/j!$ and its conditional squared norm is $\|K_j\|_F^2/j!$. The full sum converges in $L^2$.

For any fixed integer $h$ the squared norm of the sum in degrees $j\ge h$ is $O_h(N^{-h/2})$, uniformly in $b,D$. To prove it, use two independent directions $w,w'$ and pair the two copies through (1). By Bessel,
$\sum_j\|B_j(t;b,D)\|_F^2/j!\le4$ for each $t$. Hence the squared tail is at most
$$
 4\mathbb E\left|\frac{v^\top v'}{\sqrt{(1-t^2)(1-{t'}^2)}}\right|^h.
$$
The quotient has modulus at most one. We have $R-1,t-\beta,v^\top v'=O_{L^a}(N^{-1/2})$ for every fixed finite $a$, taking moments over the directions and radii. For the lengths apply even centered moments to $N^{-1}\sum_i X_i^2$. For $t$ use $e^\top(X-m)$, which has bounded moments because the coordinates are independent, have bounded moments and $\|e\|=1$. Then divide by $R\sqrt N$ where $R\ge1/2$, using the boundedness of $t$ elsewhere. Similarly $w^\top w'=N^{-1}(X^\top X')/(RR')=\beta^2+O_{L^a}(N^{-1/2})$ since the coordinates of the pairs are independent between sites. Subtract $tt'$ to get the last bound. Thus the quotient has the claimed moment by restricting $t,t'$ to a fixed compact interval in $(-1,1)$. This proves the tail bound and makes $h=2k+2$ sufficient at order $k$.

## 2. The first two orders of dependence on the residual

Let $\mathcal U_tH(b)=\mathbb E_g H(tb+\sqrt{1-t^2}\,g)$ and $A_j(t)=(1-t^2)^{-j/2}B_j(t;b,D)$. As a function with values in the Frobenius tensor space tensored with $L^2(b)$, for fixed $D$,
$$
 A_j(t)=\sum_{n\ge j} t^{n-j}\nabla^j H_{D,n}(b), \tag{2}
$$
where $H_{D,n}$ is the degree-$n$ Hermite part of $H_D$. Indeed for polynomials the generating function gives $t^{-j}\nabla^j\mathcal U_tH_D=A_j(t)$ when $t\ne0$. Also
$\mathbb E_b\|\nabla^j H_{D,n}(b)\|_F^2=(n)_j\|H_{D,n}\|_2^2$ with the falling factorial, by differentiating the normalized Hermites. Distinct degrees stay orthogonal. Approximation in Gaussian $L^2$ gives (2) because $tb+\sqrt{1-t^2}g$ is standard normal and the projection onto degree $j$ in $g$ is contractive. The formula extends through zero. Thus every fixed number of derivatives is uniformly bounded in these norms for $t$ in a fixed compact subinterval of $(-1,1)$. In fact (2) is analytic throughout the complex unit disk.

Write $C_\perp$ for the residual compression of $C$ in the frame. Then
$$
 \left\|\mu_Y-\mathcal U_\beta H_D(b)
   -\frac12\left\langle A_2(\beta_*)\otimes\frac{C_\perp}N,
                                      {:}G^{\otimes2}{:}\right\rangle
       \right\|_{L^2(b,G\mid D)}
   \le C L/N. \tag{3}
$$
To verify this, remove from each fixed-degree integral the event $t$ outside a slightly larger fixed compact interval about $\beta_*$, at negligible cost by the moments above and the bound on $B_j$. One can reinstate this event in any Taylor polynomial at the center, again at negligible cost. Use the exact identities
$$
 \mathbb Et=\beta/\mathbb ER,\qquad
 \mathbb Ev=0,\qquad
 \mathbb E vv^\top=C_\perp/N.
$$
These follow by radius-direction independence and $\mathbb ER^2=1$. Since $\mathbb E(R-1)^2=O(1/N)$, also $1-\mathbb ER=O(1/N)$. Taylor's formula through the linear term in (2) gives the degree-zero claim.

For $j=1$ expand at $\beta$ to first order. The constant cancels and the quadratic remainder is $O(N^{-1})$ after averaging. The vector $\mathbb E[(t-\beta)v]$ has norm $O(1/N)$ by testing against unit vectors and using $\|\mathbb E vv^\top\|_{\rm op}\le 1/N$. For $j=2$ replace $A_2(t)$ by $A_2(\beta_*)$. Its squared coefficient error is at most
$$
 C\mathbb E[|t-\beta_*||t'-\beta_*||v^\top v'|^2]=O(L^2/N^2)
$$
by (2) and Cauchy–Schwarz. For $j=3$ the same replacement costs squared norm $O(L^2/N^{5/2})$ with the third absolute power. Moreover
$$
 \|\mathbb Ev^{\otimes3}\|_F
 \le \frac{\|\mathbb E(X-m)^{\otimes3}\|_F}{N^{3/2}\mathbb ER^3}
 =O(N^{-1})
$$
by projection and independence, since only the $N$ same-site entries can survive. The tail from degree four has squared norm $O(N^{-2})$. This proves (3).

## 3. Matching the covariance with boundedly many calls

The decoder generates one independent source disclosure and uses the given target one. Write subscripts $s,t$ now for source and target. Atypical counts in either may be rejected. Set $a=2/\pi$, $d_R=1-a$, $d_S=1-a/4$ for the revealed and noisy variances. For the erasure frame take the mean direction, $m_0=l-1$ remaining directions on the revealed sites and $n-m_0$ unrevealed coordinate directions, $n=N-1$. Its residual covariance is $\operatorname{diag}(d_R I_{m_0},I_{n-m_0})$. The noisy frame has residual covariance $d_S I_n$. In both frames sort the active sites first, absorb their signs, then reflect their normalized constant direction to the first coordinate. This Householder reflection leaves the orthogonal splitting into active and inactive blocks intact.

Use common $b,D$ in every call. Start with residual $G$ in the target frame, and append $n$ independent Gaussian filler columns to obtain $\mathcal G$. Each source frame uses residual $\mathcal G J$ with $J^\top J=I_n$. The quadratic term in (3) on the common probability space has coefficient
$A_2(\beta_*)\otimes J C_{s,\perp} J^\top/N$,
by the Wick generating function. The base call selects the first $n$ columns, with selector $J_0$. We will match $J_0 C_{t,\perp} J_0^\top$ to $O(L)$ in Frobenius norm by a linear combination of the source coefficients before division by $N$. The weights sum to one and have bounded absolute sum.

Subtract the mean diagonal entry of $C_{t,\perp}-C_{s,\perp}$. It is $O(L/\sqrt N)$ by the count window, so the removed scalar matrix has Frobenius norm $O(L)$. The remaining diagonal is constant positive on one contiguous group and constant negative on the other. Both groups have length at least $n/8$ for large $N$. Denote their lengths by $n_+,n_-$ and the magnitudes of the entries by $b_+,b_-$, with $n_+b_+=n_-b_-$. Partition this common interval once into $n_+$ consecutive pieces of length $b_+$ and once into $n_-$ pieces of length $b_-$. Positive overlap lengths $r$ between pieces give a sum of diagonal transfers of amount $r$ from the corresponding negative position to the positive position. This bipartite graph has constant maximum degree since the length ratio is bounded. It splits into constantly many matchings. Explicitly color an edge by the two indices modulo a fixed integer larger than the maximum number of pieces met by a piece on the other side. Neighbours of a given index form an interval with no repeated residue.

For each matching perform all its transfers simultaneously.

- For an erasure source, the positive positions are the $d_R$ slots, and the negative ones have value one. Rotate each corresponding pair in opposite angles in two calls, using $\sin^2\theta=r/(1-d_R)$ for that pair, and average. The off-diagonals cancel, adding $r$ at the first position and subtracting it at the second. This is feasible since $b_\pm\le1-d_R$. Subtract one base call.
- For a noisy source, use one distinct filler coordinate per pair. In two calls rotate the negative column toward its filler by opposite angles with $\sin^2\theta=r/d_S$. In two further calls rotate the positive column toward the same filler instead. Take the difference of the first and second averages. Cross terms cancel by the two signs. The filler diagonals cancel in the difference, leaving exactly the required transfer. The same bound $b_\pm\le 1-d_R<d_S$ applies.

Thus one base call plus these differences has the desired coefficient and covariance properties. The assignment can be printed with $\widetilde O(N^2)$ Boolean work per call. In fact the lengths in the interval construction are rational multiples of $a$ with the same denominator $n$. Take integer units $a/n$. Pair endpoints, intersections and colors are available by integer arithmetic. For each index only a constant list of candidate neighbours starting at the quotient of its left endpoint by the other length is needed. Route columns by sorting with their labels and pairing roles. Cosines and sines require only bisection. The source frames have iid Gaussian law conditional on the descriptions because $J$ is isometric. In the ideal real calculation the weighted sum hence recovers the quadratic part of (3) within $O(L/N)$ in second norm by (2), together with the source constant $\mathcal U_{\beta_s}H_D(b)$.

## 4. Correcting the count by interpolation

We need an approximation to the **difference**
$$
 \mathcal U_{\beta_t}H_D(b)-\mathcal U_{\beta_s}H_D(b).
$$
At any fixed $x\in[-3/4,3/4]$ a $\widetilde O(N^2)$ calculation supplies $\mathcal U_x H_D(b)$ to $O(N^{-1/2})$ in $L^2(b,D)$ uniformly. First remove $R$ from $H_D$. By homogeneity of the unclipped score its effect on the clamped output is at most $|R-1|$ times the absolute unscaled score at $xb+\sqrt{1-x^2}g$. This vector is standard Gaussian and independent of $R$, and the score has bounded second moment by row conditioning. Jensen gives the stated error. Next the first hidden coordinates are independent at fixed $b$, with exact means $g(xb_i,1-x^2)$ and variances $w(xb_i,1-x^2)$ of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]], where $g$ in this formula denotes its normal ReLU mean. Use their average variance and these means to start the order-zero recursion there on the remaining layers.

For clarity the first hidden vector at fixed $b$ is 1-Lipschitz and has squared norm expectation at most $2\|b\|^2+2N$. Its average variance is bounded below by a constant with exponentially small failure. Indeed at a fixed positive fraction of sites $|b_i|\le1$ by binomial concentration, and $w$ has a positive minimum on the resulting compact strip of parameters. Also $\|b\|\le2\sqrt N$ outside an exponentially small event. All later rows are independent, so the order-zero projection, good-event and stability proof of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]] applies with fixed wider variance bounds. This includes the case with only a final readout left. It gives the asserted node accuracy and work.

Interpolate on $J=C\lceil\log_2(N+1)\rceil$ cosine nodes $x_i=(3/4)\cos((i+1/2)\pi/J)$ for $0\le i<J$. The values lie in the Hilbert space $L^2(b,D)$. For polynomials of degree less than $J$ the $n$th Chebyshev coefficient is the discrete cosine coefficient of the values by summing the finite geometric series for products of cosines. Its norm is at most twice the largest node norm. Since $|T_n(x)|\le1$ and $|T_n'(x)|\le n^2$ on $[-1,1]$ by $T_n(\cos\theta)=\cos(n\theta)$, an error of norm $\eta$ per node gives an error at most $C'J^3|\beta_t-\beta_s|\eta$ in the interpolated difference. No independence of the node errors is required.

By (2) at $j=0$, truncating at degree $J-1$ gives error at most $2(3/4)^J$ uniformly in this interval in the same norm. Use the interpolation identity on that polynomial and the preceding stability bound on the approximate values. Since both evaluation points are inside the interval, taking $C$ sufficiently large gives total difference error
$$
 O\big((3/4)^J+J^3 L/N\big)=\widetilde O(N^{-1}).
$$
The node computations and their interpolation are printable within $\widetilde O(N^2)$. Use the normal formulas and arithmetic of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]], §6, Taylor series for the cosine and the three-term recurrence for $T_n$. All arguments are bounded for the polynomial evaluations. Even a fixed constant loss per recurrence step is polynomial over $O(\log N)$ steps, so polylogarithmic bit precision suffices.

## 5. Using the printed source circuits

Compile the target by copying $W$. The reference branch simply runs the given source compiler and reference decoder on $W$. In the target branch lift the grid weights and generate the source queries as above. For clarity the justification for completely arbitrary Boolean source algorithms is as follows.

1. Write $b$ for grid precision in the following estimates. Complete any missing initialized model digits by [[LOCAL_COMPUTATION]], §2. This preserves the target at every description, restoring the original product law up to negligible total variation averaged over the observed bits. Ordinary nearest-grid Gaussian weights differ negligibly from $\gamma_b$ in total variation by midpoint counting. Each rounding interval costs at most $2\cdot2^{-4b}$ in probability discrepancy and there are $O(2^{2b})$ intervals. Sum over the polynomially many weights.
2. Add independent uniform half-cell jitter to the grid values and use the same procedure on Gaussian fillers. The ideal continuous lifts and their roundings are jointly within negligible variation of real normals with their roundings. On interior cells the sum of integrated density discrepancies from cell averaging is at most $2^{-b}\int|\phi'|$, and exterior tails are negligible. Work with this coupled ideal experiment. Each transformed source matrix has the correct independent Gaussian law at each pair of descriptions. Complete unused calls by duplicating the base query with coefficient zero to keep a fixed number of slots. On rejected counts compare by dropping the rejection indicator when upper bounding the source losses, filling calls with valid independent models when necessary.
3. Generate jitter to within $2^{-6b}$ by dyadic midpoints. Use a fixed multiple of $b$ bits with guard precision in the transformations, including the inverse source frame. On polynomial boxes for the lifted normals, all numerical errors before rounding the queried weights are below $N^{O(1)}2^{-5b}$. The Householder denominator for a normalized constant sign vector of support growing proportionally to $N$ is bounded away from zero. The matching angles use nonnegative rational ratios and bisection. Every ideal queried weight has standard normal marginal and there are $O(2^{2b})$ possible grid boundaries per weight. A union bound by density shows all the bits passed to the source algorithms agree with their ideal rounded versions with negligible failure. This is stronger than just numerical proximity of weights.

4. Couple the fresh inputs on each test by the leading quantile sign and the remaining uniform position within its half. Polynomial error propagation, the quantile bound and conditional Jensen as in Theorem 45 compare the real and printed means with negligible joint second norm. This argument also covers the noisy test and rounded zeros. All calculations outside the source algorithms have polynomial amplification including the correction in §4. Retain sufficiently many leading source output bits for inverse-polynomial accuracy, clamp the final result and round to the output grid.

A source procedure of error $\widetilde O(N^{-2})$ in mean square therefore gives that same order of error for each subcall averaged over its original joint law. No bound on an individual source description is needed. Apply the triangle inequality over the bounded number of slots and combine (3) and §4. The resulting target risk is $\widetilde O(N^{-2})$. All relative noise scales are bounded below by [[INFORMATION_IN_A_TRANSFER_RECORD]] and [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]]. The target compiler uses $s\le t_I$ bits. Every source compiler and decoder circuit is printed before disclosure and evaluated only on computed query wires inside the new decoder. Input routing, orthogonal transformations, local arithmetic, record and the extra correction all take $\widetilde O(t_I)$ including printing. The combined exponent is preserved, using arbitrarily small exponent slack for rational budget choices when taking infima. At a given eligible budget one can use a fixed eligible source budget within the claimed cost, evaluate the printed source circuits in the target branch and ignore any surplus. Below threshold and at finitely many small widths use the constant branch as in Theorem 45. Interchanging source and target proves equality. For depth one the erasure test at initialization already has exponent zero by the scalar contraction in Theorem 46, §3, so the same holds for noisy signs.

# RELATION TO MOTIVATION

Let $R$ denote erasures at $1/4$ and $S$ noisy reports with flip probability $1/4$. Normalize the posterior means as $x_i=2z_i$. They are independent, centred, with second moment one. Their values are $0,\pm 2$ under $R$ and $\pm 1$ under $S$. Write $x_J=\prod_{i\in J}x_i$.

## Exact identity

The $x_J$ are orthonormal for either law. They span the entire noisy space and a proper subspace of the erasure space. The operator
$$
 (T_{t\leftarrow s}D)(y)
 =\mathbb E_{x\sim s}\left[D(x)\prod_i(1+x_i y_i)\right]
 =\sum_J \langle D,x_J\rangle_s y_J
$$
orthogonally projects onto the source multilinear space and transports its coefficients isometrically to the target. The two operators are adjoints. Transport there and back projects on the erasure side and is the identity on the noisy side.

For any common record and fixed model the exact means have the same coefficients $2^{-|J|}c_J(W)$ by [[INFORMATION_IN_A_TRANSFER_RECORD|Theorem 44]]. Hence transporting a decoder cannot increase its squared error on the other test. Condition on the model, record and private coins before transport, then average. Clipping after transport preserves the assertion.

For fixed target $y$ the kernel $K$ has second moment $\prod_i(1+y_i^2)$, equal to $2^N$ for a noisy target and $5^m$ for an erasure target with $m$ revealed signs. Its unconditional second moment is $2^N$ either way. Even a constant decoder equal to one gives mean squared error $(2^N-1)/q$ for a naive average of $q$ independent kernel-weighted samples before clipping. Importance sampling with another proposal at fixed $y$ for this constant-integrand representation has second moment at least $(\mathbb E_x|K|)^2$ by Cauchy–Schwarz. The absolute first moment is $(5/4)^N$ for noisy targets and $2^m$ for erasure targets.

## A broader obstruction

Consider arbitrary linear combinations of $q$ evaluations of a common source function,
$$
 \mathcal T f(y)=\sum_{a=1}^q w_a f(x^a).
$$
Points and real weights may depend on the target and extra coins. They must use the same rule for every function being transferred. No marginal or size constraints are imposed on points or weights, except membership of the points in the source support. Set
$$
 e_J=\sum_a w_a x^a_J-y_J,\qquad
 \epsilon_j=\max_{|J|\le j} \mathbb E|e_J|^2.
$$
The expectation includes target and coins. With absolute $c,C>0$, for $1\le q\le cN$ we have

* $\epsilon_2\ge C/q$ from noisy reports to erasures.
* $\epsilon_3\ge C/q^2$ from erasures to noisy reports.

Thus polylogarithmically many calls do not give universal order-one accuracy even on low-degree monomials. An affine offset independent of $f$ is harmless. Differences of the predictions for $1$ and $1+2^{-|J|-1}x_J$ isolate each monomial up to a bounded factor for these degrees. Those functions are conditional means of bounded responses $1$ and $1+\sigma_J/2$ of the original signs. For the empty set take constants $1$ and $3/2$. This tests universal rules only. The examples do not establish a bound on the specific ReLU decoders.

### Noisy source

Let $I$ be the hidden set of the target, $m=|I|$, and $v^a$ the restriction of $x^a$ to its coordinates. The matrix $B=\sum_a w_a v^a (v^a)^\top$ has rank at most $q$. Its diagonal is $1+e_\varnothing$ and its off-diagonals are $e_{\{i,j\}}$ since $y_i=0$ on $I$. By the trace inequality,
$$
 \sum_{i\ne j\in I}|e_{\{i,j\}}|^2\ge(m^2/q-m)(1+e_\varnothing)^2.
$$
On $m\ge N/2$, $q\le N/4$ and $|e_\varnothing|\le1/2$ the right side is at least $N^2/(32q)$. The first event has probability tending to one. If the last event has probability below $3/4$, then $\epsilon_2\ge1/16$ already. Otherwise average and bound the left side by $N^2\epsilon_2$ in expectation.

### Erasure source

Choose a fixed subset of $m=32(q+1)\le N$ coordinates. Put $v_i^a=y_i x_i^a$ on that subset, so the target is now the vector of ones. Consider the symmetric tensor
$$
 E=\sum_a w_a(v^a)^{\otimes3}-\mathbf1^{\otimes3}.
$$
For distinct $i,j,k$ its entries are signed copies of $e_{\{i,j,k\}}$. Also $E_{iii}=3+4y_i e_{\{i\}}$ since $(v_i^a)^3=4v_i^a$. Each vector $E_{\cdot jk}$ lies in $U=\operatorname{span}\{\mathbf1,v^1,\dots,v^q\}$ of dimension at most $q+1$.

Let $P$ project orthogonally onto $U$ and $I=\{i:P_{ii}\le1/8\}$. At most $8(q+1)$ coordinates are omitted by the trace bound. For $u\in U$, $|u_i|^2\le P_{ii}\|u\|^2$. Thus for distinct $j,k\in I$,
$$
 |E_{jjk}|^2+|E_{kjk}|^2
 \le\tfrac13\sum_{i\ne j,k}|E_{ijk}|^2.
$$
By symmetry this controls the off-diagonal entries of the matrix $A=(E_{ijj})_{i,j\in I}$ by the fully distinct entries of $E$. Its columns are restrictions of vectors in $U$, so its rank is at most $q+1$. Testing on an orthonormal basis of its kernel gives
$$
 9(|I|-q-1)\le\|A-3I_{|I|}\|_F^2\le
 16\sum_i |e_{\{i\}}|^2+\tfrac13\sum_{i,j,k\text{ distinct}} |e_{\{i,j,k\}}|^2 .
$$
On the right enlarge both sums to the original deterministic subset. Taking expectations gives $c'm\le(16m+m^3/3)\epsilon_3$. This proves the bound.

The bounds allow arbitrary reuse of the queried values. They concern linear black-box transport at one fixed model. In the conversion of §3 above each call changes the first-layer weights and uses a property specific to the ReLU model, so the bounds do not apply to it.

## Efficient exact contraction for disjoint dependence

For a sum-product circuit whose two inputs to each multiplication gate depend on disjoint sets of disclosure coordinates, exact transport can be evaluated gatewise. Leaves may be arbitrary functions of one disclosure coordinate and the record. Send $h(x_i)$ to $\mathbb E[h]+y_i \mathbb E[x_i h]$ using at most three leaf evaluations. Constants stay fixed. Linearity handles addition. Independence and the product kernel give multiplicativity at each permitted product. The construction preserves sharing of translated values in the DAG. For exact dyadic computations of polylogarithmic intermediate bit lengths in both circuits this costs at most a polylogarithmic overhead in gates and printing, with the same record. The length hypothesis includes intermediate values. The contractions of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22(c)]] allow coincident site labels, and public weights and Gram inversions can depend jointly on many sites. Their full decoder has no such disjoint-dependence guarantee.

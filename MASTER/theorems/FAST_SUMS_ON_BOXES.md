# STATEMENT

**Lemma 15.** We give one batched quadrature rule for real inference. A column is one point of a batch, indexed by $0\le s<L$. Let $b$ be as in [[WIDE_ARCHITECTURE]], and use $\widetilde O$ for factors polynomial in $b$. The batch length $L$ is a power of two in $[N^2,N^{O(1)}]$. We use $\nu$ for a quantity bounded by $O_C(N^{-C})$ for all fixed $C$. The algorithm allows coordinates to be shared among summands.

There are polynomially many independent uniform coordinates in the underlying experiment, indexed by $j$. In the ideal batch use
$$
U_{js}=\{A_js+B_j\},\qquad A_j,B_j\text{ independent uniform on }[0,1).
$$
For any two distinct $s,t$ the full uniform points are independent. Indeed the integer linear map with rows $(s,1),(t,1)$ induces a surjective map of two-tori, taking uniform probability to uniform probability by translation invariance. Apply this independently over $j$.

A list consists of at most $\widetilde O(N)$ terms, each of the form
$$
\mathbf 1[U_{J,s}\in Q]\,P(U_{J,s}),\qquad
Q=\prod_{\ell=1}^d [l_\ell,r_\ell).
$$
Here $J$ is a list of $d$ distinct coordinate indices, $d$ bounded by a constant. Intersect each box with $[0,1)^d$ and drop empty terms. All breakpoints and polynomial coefficients are dyadic and all bit lengths and degrees are $\operatorname{poly}(b)$. A term can use different $J,Q,P$ from every other term. We take $D\le N^{O(1)}$ such lists, fixed conditionally on the model and independent of $A,B$.

For any polynomially bounded precision parameter $a=\operatorname{poly}(b)$, a single trial computes all $DL$ sums to additive error $2^{-a}$, or reports overflow. Its circuit cost and printing time are $\widetilde O(DL)$, including the fair bits for the coordinates actually used. There is a coupling with the ideal batch in which
- overflow has probability at most $1/4$,
- the probability of any inaccurate sum without overflow is $\nu$.

The bounds are uniform over the lists. Additional ordinary reads of individual $U_{js}$ cost $\widetilde O(1)$ each, apart from sorting to route indexed reads. The trial can be applied to polynomially many lists at once with one global overflow test.

# PROOF

## Fast sums on boxes

### Localisation

We first express each term up to a negligible exceptional probability as a sum of $\operatorname{poly}(b)$ products of smooth univariate factors on the circle, times constants. Expand the polynomial into monomials. In each coordinate this leaves $x^m\mathbf1_{[l,r)}(x)$. Zero lengths can be dropped. Let $p$ be a large polynomial in $b$ to be set below, with $p\ge b$. Let $\rho$ be zero on $(-\infty,1]$, one on $[2,\infty)$, and the integral from 1 to $x$ of $(u-1)^p(2-u)^p$ divided by its integral over $[1,2]$ in between. It is $C^p$ and rational piecewise polynomial.

Take $w_0=(r-l)/8$, $w_j=2^{-j}w_0$ and
$$
C_j(x)=\rho((x-l)/w_j)\rho((r-x)/w_j).
$$
Use $x^m C_0$ and telescope $x^m(C_j-C_{j-1})$ up to $j=b$. Split each difference into its left and right pieces, which have disjoint supports. The omitted end regions have total length at most $4w_b$. The probability of any omitted region being used at any column of any term is $\nu$ by the uniform marginals and a union bound. Each retained factor $f$ is bounded by one, supported in an interval of known length $w$ (use $r-l$ for the first and $4w_j$ for a difference), and its periodic extension is $C^p$. For $0\le q\le p$,
$$
\|f^{(q)}\|_\infty\le (C(m+p+1)^3/w)^q. \tag{1}
$$
Indeed on the unit transition interval use the polynomial Markov bound on $\rho$ repeatedly, scale derivatives by $w_j^{-1}$ or $w_{j-1}^{-1}$, and apply the product formula with $x^m$. Outside transitions the bound follows directly. Increasing the absolute constant covers all $p$.

Every resulting product has a supporting box of volume $v=\prod w_\ell$. Constants can be treated as full-interval factors or added separately. The number of products per original term is still $\operatorname{poly}(b)$, because dimension is bounded.

### Small boxes

When $v<1/N$, enumerate the columns meeting the supporting box. Use dyadic $A',B'$ obtained by truncation of the ideal seeds to $h$ fractional bits for a sufficiently large polynomial $h$ in $b$. The angular inputs move by at most $(L+1)2^{-h}$ on the circle. Uniform marginals of the ideal coordinates give expected count at most
$$
L(v+2d(L+1)2^{-h})\le 2L/N
$$
for large enough $h$. The supporting intervals can be closed in this estimate. The total expected count over all lists is at most $\widetilde O(DL)$, without any independence requirement between the boxes.

To test an integer interval $s_0\le s\le s_1$ for a hit solve the integer linear feasibility problem in $s,n_1,\ldots,n_d$
$$
 l'_\ell\le A'_{j_\ell}s+B'_{j_\ell}-n_\ell < r'_\ell,\qquad 1\le\ell\le d ,
$$
where $[l'_\ell,r'_\ell)$ are the supporting intervals. Clear dyadic denominators and subtract one at strict integer endpoints. Boundary conventions are immaterial for a smooth factor vanishing at the two ends. The fixed-dimensional integer programming theorem of [Lenstra, 1983](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf) gives a deterministic $\operatorname{poly}(b)$ bit test. All coefficient lengths are polynomial in $b$ and $d+1$ is fixed.

Bisect the column interval, retaining only nonempty children, starting once per product. At each level the number of retained nodes is at most the final total hit count since the intervals of a given product are disjoint. Allocate one common array at each level of capacity at least four times the stated deterministic upper bound on the expected total count and at least the number of products. Use twice that capacity for candidate children. Mark and compact by scans and sorting, retaining an overflow flag if necessary. Markov's inequality bounds the probability of overflow by $1/4$. At a leaf evaluate the factors on the dyadic inputs, then sort and sum by list and column. This costs $\widetilde O(DL)$ in the worst case. A zero supporting value outside a chosen interval needs no record.

### Large boxes

For $v\ge1/N$, integration by parts $p$ times in (1) gives
$$
|\widehat f(n)|\le w\left(\frac{C(m+p+1)^3}{2\pi |n|w}\right)^p \qquad (n\ne 0).
$$
Truncating to $|n|\le C'(m+p+1)^3/w$ loses at most $O((m+p+1)^3\,4^{-p})$ uniformly, with $C'$ large enough. The tensor product has at most $\operatorname{poly}(b)/v\le N\operatorname{poly}(b)$ modes. Thus there are at most $\widetilde O(DN^2)\le \widetilde O(DL)$ modes across the lists.

Each Fourier coefficient can be obtained to any $\operatorname{poly}(b)$ bits in $\operatorname{poly}(b)$ time. Integrate polynomial pieces against $\exp(-2\pi i n x)$ at dyadic endpoints. At zero frequency use antiderivatives. Otherwise integrate monomials by parts, lowering the degree with each step. This gives polynomially many rational terms times endpoint exponentials and powers of $(2\pi i n)^{-1}$ of polynomial order. All rational coefficients have polynomial bit lengths, even allowing powers of the inverse widths and factorials. Reduce the exponential arguments modulo one turn, then use the elementary series and guard bits of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. This also supplies $\pi$. The bounds on lengths and numbers of operations allow polynomial guard precision.

It remains to output for each list sums of the form
$$
\sum_\lambda c_\lambda e^{2\pi i s\theta_\lambda},\qquad
\theta_\lambda=\left\{\sum_{\ell} n_\ell A'_{j_\ell}\right\}.
$$
The phase from $B'$ is included in $c_\lambda$. Put $q_\lambda=\lfloor L\theta_\lambda\rfloor$, $\eta_\lambda=L\theta_\lambda-q_\lambda$. Expand $e^{2\pi i (s/L)\eta_\lambda}$ by its Taylor series. Its argument has modulus at most $2\pi$. To any polynomial number of bits only polynomially many terms are required, uniformly in $s,\lambda$. At each order $r$ sum the coefficients $c_\lambda(2\pi i\eta_\lambda)^r/r!$ by $(\text{list},q_\lambda)$ using sorting and scans, take a length-$L$ Fourier transform in each list, and multiply by $(s/L)^r$. Add the orders and take real parts. As in [[FIRST_DENSE_PRODUCT#Circulant sampling|Circulant sampling]], the radix-two butterfly recurrence has logarithmic depth, with exact intermediate magnitudes at most $2^{\operatorname{poly}(b)}$ and polynomial guard precision sufficient. The cost is $\widetilde O(DL)$.

### Accuracy and printing

Let $C_0$ bound the bit lengths of the original coefficients, and $m_0$ the maximum individual degree. Both are polynomial in $b$. The total number of products is $N^{O(1)}\operatorname{poly}(b)$ with degrees of the smooth cutoffs entering only their coefficient calculations. Choose $p$ a sufficiently large polynomial in $b,C_0,m_0,a$ so that the Fourier truncation bound, multiplied by the number of products and $2^{C_0}$ and a dimension constant, is at most $2^{-a-3}$. All nonzero widths are at least $2^{-\operatorname{poly}(b)}$ since the original breakpoints are dyadic and at most $b$ halvings were used. Choose $h$ sufficiently large for the count estimate and, by (1) with $q=1$, for movement of the seeds to contribute at most $2^{-a-3}$ in all sums. On the event excluding omitted regions the ideal smooth sums agree with the ideal original sums. With no overflow the small boxes are evaluated exactly on the rounded seeds up to numerical rounding. The large boxes give the same smooth sums up to Fourier truncation and numerical rounding. Choose the remaining precisions polynomially large to keep all numerical errors below $2^{-a-2}$ in the final sums. This proves the claimed coupling.

All allocations are deterministic. For variable mode counts, compute lengths, scan for prefix addresses, route products to the required number of slots by sorting and recover local indices by mixed-radix division. The total bound suffices even when the counts are highly unequal. All small routines use polynomially many bit steps on a fixed number of tapes and can be unrolled with polynomial overhead. The long arrays use scans, sorting, Fourier stages and masking as in Theorem 8. This gives the same bound for uniform printing.

### Using an overflow flag

Suppose a bounded ideal statistic $Y$ of the entire batch estimates a target $\mu$ with conditional mean squared error $e$ given the model. In one trial let $H$ be the event of no overflow. Then
$$
\mathbb E[(Y-\mu)^2\mid H,\text{model}]\le e/\Pr(H\mid\text{model})\le4e/3.
$$
Independence of the columns conditional on $H$ is unnecessary. Use the first successful trial among $b$ independent trials, and any bounded fallback on failure. Failure has probability at most $4^{-b}$. This only multiplies the costs by a logarithmic power. Negligible exceptional probabilities and bounded second moments of errors of clipped estimates stay negligible after conditioning or by a union bound. This device permits arbitrary sharing of coordinates between the lists and summands.

## From boxes to polytopes

The same bounds hold when the box of each term is replaced by an arbitrary Boolean combination of $\operatorname{poly}(b)$ affine rational inequalities in its own fixed number of coordinates. Coefficient bit lengths are $\operatorname{poly}(b)$. This includes equality and strict or non-strict tests.

Within the unit cube subdivide the arrangement into full-dimensional rational simplices with disjoint interiors. Lower-dimensional boundaries have probability zero for the ideal batch, even when the same tuple is used in many terms. Constant tests are evaluated before subdivision. The number, sizes and construction costs are polynomial in $b$. For example, insert the hyperplanes successively and retain full-dimensional intersections with the two half-spaces by testing the vertices of each bounded polytope. Enumerate the vertices by solving all nonsingular systems of a dimension's worth of tight inequalities and checking feasibility. Full dimension is equivalent to existence of affinely spanning vertices. At insertion the number of split cells is at most the number of full-dimensional regions on the new hyperplane, so the dimension recursion gives the polynomial count. Coincident planes cause no splits. Triangulate each retained polytope by taking cones from the average of the vertices to triangulated facets, recursing on faces in their affine spans. Distinct facets are found from the defining inequalities and their incident vertices. Fixed dimension and rational linear algebra give the bit bounds. Select signs by testing an interior point.

#### Smooth pieces of a simplex

Work with a single monomial and simplex. Write its barycentric coordinates as $t_0,\ldots,t_d$, so $t_i\ge0$ and $\sum t_i=1$. Keep the parameters $\rho$ and $p$ from the box calculation. With $\alpha=1/(3(d+1))$ the functions
$$
\chi_j(t)=\rho(t_j/\alpha)\prod_{i<j}\big(1-\rho(t_i/\alpha)\big)
$$
sum to one on the simplex, by telescoping and $\max t_i\ge1/(d+1)$. For a piece indexed by $j$ use coordinates $t=(t_i)_{i\ne j}$ and $t_j=1-\sum_{i\ne j}t_i$. The ambient point is $x=x_j+Vt$, where $x_j$ is the $j$th vertex and the columns of $V$ are the other vertices minus $x_j$. It is an invertible rational matrix with entries of modulus at most one.

Multiply $\chi_j$ by the telescoped cutoffs from the box lemma for $[0,1]$ in each independent coordinate $t_i$. The resulting products are supported inside the simplex, because $\chi_j$ vanishes for $t_j\le\alpha$. The discarded set has ambient measure $O_d(2^{-b})$ since $|\det V|\le d!$. Include the monomial evaluated at $x_j+Vt$ in each product. The periodic extension in $x$ is $C^p$, as the support is compact in the interior of the simplex. We have $\operatorname{poly}(b)$ functions per original term. Each is supported where $t_i$ lies in a known interval of length $w_i\le1$. Define
$$
T=V\operatorname{diag}(w_i),\qquad v=|\det T|.
$$
The enclosing parallelepiped has volume $v$. The function is bounded by one. In the $t_i$ direction the bound on its $q$th derivative for $q\le p$ is $(D_0/w_i)^q$ for some $D_0$ polynomial in $p$ and the monomial degree, with dimension-dependent constants. For the monomial use direct differentiation, since all coordinates $x$ lie in $[0,1]$ wherever a differentiated product can be nonzero. The other factors obey (1) of the box lemma or its constant-scale analogue. Apply the product rule.

For $v<1/N$ use the small-box procedure with the supporting parallelepiped intersected with the cube, described by rational affine tests. The feasibility program now has the ordinary constraints $0\le A'_{j_\ell}s+B'_{j_\ell}-n_\ell<1$ and the affine tests on these fractional parts. It still has fixed dimension. At a given column the rounded inputs are independent uniform dyadics on the grid of mesh $2^{-h}$, since the offsets $B'$ are independent and uniform there. The hit probability is at most $v+O_d(2^{-h})$. Indeed each grid point counts the volume of its grid cube. Extra volume lies within $\sqrt d\,2^{-h}$ of one of a bounded number of hyperplanes. The volume of such a slab in the cube is $O_d(2^{-h})$ by slicing along a largest normal component. This proves the required count bound without a condition number assumption on $V$.

#### Fourier estimates and implementation

For $v\ge1/N$ the Fourier coefficient at $n\in\mathbb Z^d$ has modulus at most
$$
 v\min\left(1,\left(\frac{D_0}{2\pi\|T^\top n\|_\infty}\right)^p\right)
$$
with the first bound used at zero. Change variables to $t$ and integrate by parts $p$ times in a coordinate attaining the maximum. There are no boundary terms. For $R\ge1$ there are at most $(2R+d)^d/v$ integer $n$ satisfying $\|T^\top n\|_\infty\le R$. The unit cubes centred at these integer points have disjoint interiors, and after applying $T^\top$ they have volume $v$ each and fit in the box of side $2R+d$. Taking $R=C D_0$ with $C$ large, dyadic shells and $p\ge d+2$ give uniform truncation error $O_d(R^d 4^{-p})$. The number of retained modes is $\operatorname{poly}(b)/v$, as needed. In particular arbitrary orientations and small angles cost no extra factor depending on $N$.

Enumerate these modes by bisecting integer ranges and testing feasibility in fixed dimension as in the box calculation. The initial bounding ranges have polynomial bit length by rational inversion of $T^\top$. Bisect one coordinate at a time, padding shorter ranges. Disjoint nonempty boxes per level are bounded by the final deterministic mode count, and there are $\operatorname{poly}(b)$ levels. Sorting and compaction give the claimed uniform work.

At any retained frequency the integrand is a polynomial times $e^{2\pi i\lambda\cdot t}$ with rational $\lambda$, times a constant phase, on each of a bounded number of rational polytopes in $t$. This follows by splitting the transition ramps into their polynomial intervals. Integrate in one coordinate between rational affine bounds in the others. Such fibre intervals follow by grouping the defining inequalities into upper and lower bounds, comparing each pair, and selecting the active maximum and minimum with a fixed tie rule. The projections are again rational polytopes. For zero frequency in this coordinate use polynomial antiderivatives. Otherwise integration by parts on each monomial gives polynomials times endpoint exponentials, with coefficients involving powers of $(2\pi i\lambda_i)^{-1}$. Substituting the affine endpoints leaves rational frequencies and phases. Recurse for the fixed dimension. This gives polynomially many terms of polynomial bit length apart from phases and powers of $\pi$. Nonzero rational divisors are at least $2^{-\operatorname{poly}(b)}$. Reducing phases modulo one turn and using the elementary series gives any polynomial precision with polynomial guard bits and bit cost.

Finally all inverse matrices and cutoff derivatives have magnitude at most $2^{\operatorname{poly}(b)}$, so the same choice of polynomially large seed precision controls movement in $x$. The large-mode sum uses exactly the same frequency binning, Taylor expansions and ordinary Fourier transforms as the box lemma. The count and overflow analyses and conditioning on a successful trial apply unchanged. This proves the lemma.

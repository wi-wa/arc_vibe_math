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
Here $J$ is a list of $d$ distinct coordinate indices, $d$ bounded by a constant. All breakpoints and polynomial coefficients are dyadic and all bit lengths and degrees are $\operatorname{poly}(b)$. A term can use different $J,Q,P$ from every other term. We take $D\le N^{O(1)}$ such lists, fixed conditionally on the model and independent of $A,B$.

For any polynomially bounded precision parameter $a=\operatorname{poly}(b)$, a single trial computes all $DL$ sums to additive error $2^{-a}$, or reports overflow. Its circuit cost and printing time are $\widetilde O(DL)$, including the fair bits for the coordinates actually used. There is a coupling with the ideal batch in which
- overflow has probability at most $1/4$,
- the probability of any inaccurate sum without overflow is $\nu$.

The bounds are uniform over the lists. Additional ordinary reads of individual $U_{js}$ cost $\widetilde O(1)$ each, apart from sorting to route indexed reads. The trial can be applied to polynomially many lists at once with one global overflow test.

# PROOF

## Localisation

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

## Small boxes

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

## Large boxes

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
The phase from $B'$ is included in $c_\lambda$. Put $q_\lambda=\lfloor L\theta_\lambda\rfloor$, $\eta_\lambda=L\theta_\lambda-q_\lambda$. Expand $e^{2\pi i (s/L)\eta_\lambda}$ by its Taylor series. Its argument has modulus at most $2\pi$. To any polynomial number of bits only polynomially many terms are required, uniformly in $s,\lambda$. At each order $r$ sum the coefficients $c_\lambda(2\pi i\eta_\lambda)^r/r!$ by $(\text{list},q_\lambda)$ using sorting and scans, take a length-$L$ Fourier transform in each list, and multiply by $(s/L)^r$. Add the orders and take real parts. As in [[CIRCULANT_GAUSSIANS]], the radix-two butterfly recurrence has logarithmic depth, with exact intermediate magnitudes at most $2^{\operatorname{poly}(b)}$ and polynomial guard precision sufficient. The cost is $\widetilde O(DL)$.

## Accuracy and printing

Let $C_0$ bound the bit lengths of the original coefficients, and $m_0$ the maximum individual degree. Both are polynomial in $b$. The total number of products is $N^{O(1)}\operatorname{poly}(b)$ with degrees of the smooth cutoffs entering only their coefficient calculations. Choose $p$ a sufficiently large polynomial in $b,C_0,m_0,a$ so that the Fourier truncation bound, multiplied by the number of products and $2^{C_0}$ and a dimension constant, is at most $2^{-a-3}$. All nonzero widths are at least $2^{-\operatorname{poly}(b)}$ since the original breakpoints are dyadic and at most $b$ halvings were used. Choose $h$ sufficiently large for the count estimate and, by (1) with $q=1$, for movement of the seeds to contribute at most $2^{-a-3}$ in all sums. On the event excluding omitted regions the ideal smooth sums agree with the ideal original sums. With no overflow the small boxes are evaluated exactly on the rounded seeds up to numerical rounding. The large boxes give the same smooth sums up to Fourier truncation and numerical rounding. Choose the remaining precisions polynomially large to keep all numerical errors below $2^{-a-2}$ in the final sums. This proves the claimed coupling.

All allocations are deterministic. For variable mode counts, compute lengths, scan for prefix addresses, route products to the required number of slots by sorting and recover local indices by mixed-radix division. The total bound suffices even when the counts are highly unequal. All small routines use polynomially many bit steps on a fixed number of tapes and can be unrolled with polynomial overhead. The long arrays use scans, sorting, Fourier stages and masking as in Theorem 8. This gives the same bound for uniform printing.

## Using an overflow flag

Suppose a bounded ideal statistic $Y$ of the entire batch estimates a target $\mu$ with conditional mean squared error $e$ given the model. In one trial let $H$ be the event of no overflow. Then
$$
\mathbb E[(Y-\mu)^2\mid H,\text{model}]\le e/\Pr(H\mid\text{model})\le4e/3.
$$
Independence of the columns conditional on $H$ is unnecessary. Use the first successful trial among $b$ independent trials, and any bounded fallback on failure. Failure has probability at most $4^{-b}$. This only multiplies the costs by a logarithmic power. Negligible exceptional probabilities and bounded second moments of errors of clipped estimates stay negligible after conditioning or by a union bound. This device permits arbitrary sharing of coordinates between the lists and summands.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

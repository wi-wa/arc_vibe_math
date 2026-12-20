# STATEMENT

**Lemma 13.** The following partial answer to [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] imposes no condition on the gradient steps beyond membership in $\mathcal A_{\rm gd}$ of [[CLASSES]]. All conditions below concern live inference. Use real arithmetic for the representations, and allow rounding errors as in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]].

Each of the following conditions suffices for an advice-free pair mechanistic to order $k$ for every integer $k\ge1$.

1. There is no live square matrix product. No entrywise maximum with vector result depends on fresh randomness. All scalar maxima are allowed, with arbitrary feedback of scalars into vector instructions.
2. There is a live square product. Process the inference program allowing fresh square matrix calls to be simulated as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Each product by a square **model** matrix or its transpose has argument expressible as a sum of a fixed number of vectors of the form
$$
\alpha_s D P(z_s).
$$
Here $s$ labels a single simulated inference, $\alpha_s$ is an available scalar, $D$ is a model-dependent $N\times N$ matrix, $z_s$ lists the fresh site vectors and rows and the Gaussian innovation vectors of fresh matrix calls available so far, and $P(z_s)_i=P_i(z_{is})$ is a fixed-degree site polynomial with model-dependent coefficients. Model preprocessing for all $D,P_i$ takes $\widetilde O(N^3)$, including uniform printing, and consists of fixed-depth compositions of polynomially bounded sums of polynomial length, products, maxima and the fixed normalizations. The identity and diagonal matrices are allowed.

In particular condition 2 holds with no live square **model** product. It also holds for any number of dense model products on local polynomials in fresh vectors, combined linearly with arbitrary available scalar coefficients. Any nonlinear processing downstream of those products is allowed when it does not feed back into a model product except through the displayed representation. Products of model matrices and diagonal maps can be precomposed by schoolbook multiplication.

# PROOF

## Circulant sampling

Throughout, $\widetilde O$ allows a fixed power of $1+\log N$, and $\nu$ denotes a quantity of size $O_D(N^{-D})$ for every constant $D$. The precision parameter $b$ is as in [[WIDE_ARCHITECTURE]]. Write $\phi_X$ for a characteristic function.

There is a uniform sampler of a dyadic random variable $Z$ with the following properties.

1. $Z$ is a sum of $\operatorname{poly}(b)$ functions of independent uniform variables, each on a cyclic group of power-of-two order $\operatorname{poly}(b)$. All tables are dyadic with bit lengths $\operatorname{poly}(b)$. They take $\operatorname{poly}(b)$ bit operations to prepare. Also $|Z|\le\operatorname{poly}(b)$.
2. There is a coupling with a standard normal $G$ satisfying $\mathbb E|G-Z|^2=\nu$.

Consequently, let $L$ be a power of two with $2N\le L\le N^{O(1)}$. One can generate $L$ pairwise independent columns of length $N$ of iid $Z$'s, with any fixed number $r$ of such arrays generated independently. For any fixed-degree polynomial $P_i$ in the $r$ site variables, with arbitrary dyadic coefficients of bit length $\operatorname{poly}(b)$ supplied to the circuit, one can compute all $L$ sums

$$
S_s=\sum_{i=0}^{N-1}P_i(Z^{(1)}_{is},\ldots,Z^{(r)}_{is})
\qquad(0\le s<L)
$$

exactly with circuit cost and printing time $\widetilde O(L)$. This bound includes generating the randomness in compressed form. Materializing the whole batch, if needed, costs $\widetilde O(NL)$. Taking $N$ lists of polynomials, for instance the rows of a dense matrix applied to a vector of site polynomials, costs $\widetilde O(NL)$.

### Why the cyclic construction works

Let $H$ be the product of all cyclic groups for a draw. For one array choose independent uniform $U_i,V_s$ on $H$ and use the group input
$$
X_{is}=U_i+V_{s+i\bmod L}.
$$
The two columns at distinct $s,t$ are jointly uniform on $H^{2N}$. Indeed form the bipartite graph with these two sets of edges between the $U$ and $V$ vertices. After contracting the degree-two $U$ vertices, the edges are $s+i\to t+i$ for $0\le i<N$. Any cycle, including a double edge, would contain an entire orbit of the nonzero shift $t-s$ in $\mathbb Z/L$. Every such orbit contains antipodal points, whereas the set of tails consists of $N\le L/2$ consecutive points. So the original graph is a forest. The sums on the edges of a forest are jointly uniform, by successively removing leaves.

For $Z=\sum_a f_a(X_a)$, write
$$
f_a(U_{ia}+V_{s+i,a})
   =\sum_{u\in H_a} \mathbf 1[U_{ia}=u] f_a(u+V_{s+i,a}).
$$
Here the subscript $a$ is a factor of the product, with $|H_a|=\operatorname{poly}(b)$. Expanding any bounded-degree monomial takes only $\operatorname{poly}(b)$ terms, each a product of a function of $i$ and one of $s+i$. Coefficients may be supplied separately for each $i$. Each resulting sum is a cyclic convolution after reversal and zero padding, so it costs $\widetilde O(L)$, including table access. For a bit implementation, clear dyadic denominators and use a radix-two Fourier transform with dyadic approximations to its roots, rounding the final coefficients to integers. The exact intermediate sizes are bounded by a polynomial in $L$ times the square of the maximum integer input magnitude plus one. In each butterfly the maximum error grows by at most a constant factor plus the rounding unit times this bound, provided the current error is at most one. The single pointwise multiplication stage also costs a factor bounded by twice this bound plus one. Hence $\operatorname{poly}(b)$ fractional bits suffice to attain final error below $1/4$. The roots are uniformly computable by elementary Taylor series as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. This elementary Fourier bound suffices here.

### An additive sampler for a Gaussian

The problem with using an inverse Gaussian CDF directly in the cyclic construction is the size of its table. We instead match cumulants using weighted independent Bernoulli variables. The weights can be computed in polynomial time even for a growing number of cumulants.

Take $d=b$ sufficiently large. Work initially with real weights. For $0\le p\le1$ write
$$
g_p(t)=\log(1+p(e^t-1))-pt=\sum_{m\ge2}\kappa_m(p)t^m/m!.
$$
The following identity holds near zero.
$$
\int_0^1 g_p(t)\frac{dp}{p(1-p)}=\frac{t^2}{2}. \tag{1}
$$
Indeed the derivative of the integral is $\int_0^1(e^t-1)/(1+p(e^t-1))\,dp=t$. The $\kappa_m$, $2\le m\le d$, form a basis of the polynomials $P$ of degree at most $d$ with $P(0)=P(1)=0$. Each has degree $m$ and nonzero leading coefficient by the logarithm series. Denote this space with the supremum norm on $[0,1]$ by $\mathcal P$. Define $D\kappa_m=m\kappa_m$. Two bounds we will need are
$$
\|D\|\le 4d^4,\qquad \|D^{-1}\|\le1. \tag{2}
$$

To see these, on $\mathcal P$ one has
$$
DP(p)=-p(1-p)\int_0^1\frac{P'(p)-P'(x)}{p-x}\,dx. \tag{3}
$$
For verification apply the right side coefficientwise to
$-g_p(\log(1-z))=\sum_{m\ge2}(p^m-p)z^m/m$.
The image of $(p^m-p)/m$ is
$-p(1-p)\sum_{j=1}^{m-1}p^{m-1-j}/j$.
Summing gives $p(1-p)z\log(1-z)/(1-pz)$, exactly the result of applying $t\partial_t$ to $-g_p(t)$ before setting $t=\log(1-z)$. This proves (3) by coefficient comparison. Markov's polynomial derivative inequality on $[0,1]$ gives the first bound of (2). At a positive maximum equal to $\|P\|$, attained at an interior point $p$ after changing sign if necessary, integration by parts gives
$$
DP(p)=P(p)+p(1-p)\int_0^1\frac{P(p)-P(x)}{(p-x)^2}\,dx\ge P(p).
$$
The boundary term uses $P(0)=P(1)=0$, and the integrand is bounded at $p$. This proves the second bound.

#### Discrete probabilities, adjustable amplitudes

Let $Q$ be a power of two in $[d^{32},2d^{32})$, let $B=Q^2$, and take $p_j=j/Q$, $1\le j<Q$. Choose $n_j$ by rounding $B/(Qp_j(1-p_j))$ to the nearest integer, and put $w_j=n_j/B$. Then $w_j\ge 1/Q$ and $\sum_j w_j=O(\log Q)$. For a vector $a$ define the functional
$$
F(a)(P)=\sum_jw_j\big((1+a_j)^D P\big)(p_j)
       -\int_0^1\frac{P(x)}{x(1-x)}\,dx ,
\qquad (1+a_j)^D\kappa_m=(1+a_j)^m\kappa_m.
$$
Use the dual norm on functionals, and the maximum norm on vectors. Since $P(x)/(x(1-x))$ is a polynomial of norm at most $4d^2\|P\|$ by the endpoint zeros and Markov's inequality, its derivative is bounded by $8d^4\|P\|$. The Riemann sum and rounding of weights thus give $\|F(0)\|=O(d^4/Q)$.

The linearization $T=F'(0)$ has a right inverse $R$ with $\|R\|=O(d^2)$. In detail, solve for $H\in\mathcal P$ from
$$
\sum_j w_j DH(p_j) DP(p_j)=Y(P)\qquad(P\in\mathcal P)
$$
and put $(RY)_j=DH(p_j)$. For any polynomial $S$ of degree at most $d$, Markov's inequality exhibits an interval of length at least $1/(4d^2)$ on which $|S|\ge\|S\|/2$. Thus the left side with $P=H$ is at least $c d^{-2}\|DH\|^2$ for an absolute $c>0$, guaranteeing invertibility. Its upper bound is $\|Y\|\|H\|\le\|Y\|\|DH\|$ by (2). This gives the claimed norm and $TR=I$.

On the ball $\|a\|\le d^{-16}$ the operator $(1+a_j)^D=\exp(D\log(1+a_j))$ has bounded norm by (2), and its second derivative in $a_j$ has norm $O(d^8)$. Hence $\|F'(a)-T\|=O(d^8\log Q)\|a\|$. The map
$$
a\longmapsto -R F(0)-R\big(F(a)-F(0)-Ta\big) \tag{4}
$$
is a contraction with Lipschitz constant below $1/2$ on this ball for large $d$, and maps it into the ball of half the radius. Its fixed point satisfies $F(a)=0$ by $TR=I$.

All entries in (4) on dyadic arguments are rational and computable in $\operatorname{poly}(d)$ bit operations for input length $\operatorname{poly}(d)$. One can use the cumulant basis from the truncated formal logarithm and polynomials of degree at most $d$, integrating after polynomial division by $x(1-x)$. The rational Gram matrix has polynomial bit lengths by clearing a common denominator for the polynomially many summands. Its inverse has polynomial bit lengths by the determinant bound, and ordinary exact elimination takes polynomial time. Iterating (4) from zero $2d$ times with rounding to $2d$ fractional bits gives error at most $2^{-d}$ by the contraction bound, keeping iterates inside the ball. The ideal fixed point is used only in the proof.

#### Characteristic functions

For independent Bernoulli draws $J_{jh}$ with success probability $p_j$ put
$$
Y=Q^{-1}\sum_{j=1}^{Q-1}(1+a_j)\sum_{h=1}^{n_j}(J_{jh}-p_j).
$$
This variable is centered. By (1) and $F(a)=0$ applied to each $\kappa_m$, its variance equals one and the cumulants of orders $3,\ldots,d$ vanish. The functions $g_p$ are analytic and uniformly bounded on a fixed complex disk about zero, since $|p(e^t-1)|\le1/2$ there. Cauchy's coefficient bound and $\sum n_j=O(Q^2\log Q)$ give, for $|t|\le\sqrt d$,
$$
\left|\log\phi_Y(t)+\frac{t^2}{2}\right|
\le C Q^2\log Q\left(\frac{C\sqrt d}Q\right)^{d+1}
\le 2^{-2d}
$$
for large $d$, with the logarithm defined by summing the individual centered logs.

To control high frequencies as well, take independent copies $Y_h$ and set
$$
Z_* = c_d\sum_{h=0}^d2^{-h}Y_h,\qquad c_d=\left(\sum_{h=0}^d4^{-h}\right)^{-1/2}.
$$
Its characteristic function differs from $e^{-t^2/2}$ by $O(2^{-d})$ for $|t|\le\sqrt d$, by the product formula. For $\sqrt d\le |t|\le 2^d$ choose an $h$ with $\sqrt d/2\le c_d2^{-h}|t|\le\sqrt d$. This one factor has modulus at most $2e^{-d/8}$, and the others at most one. Thus throughout $|t|\le2^d$ the difference is $O(e^{-d/8})$.

Smooth both $Z_*$ and a standard normal by a Gaussian of standard deviation $\delta=e^{-d/40}$. Fourier inversion bounds the uniform density difference by $O(\delta^{-1}e^{-d/8})$ plus a superexponentially small Gaussian tail beyond $2^d$. Integrating on $[-1/\delta,1/\delta]$ and using the bounded second moments outside gives total variation $O(e^{-d/20})$. Couple the smoothed variables by matching their common density and then recover the unsmoothed variables from the respective conditional laws. On the match the squared difference is at most twice the sum of the squared smoothing noises. Off the match use Cauchy–Schwarz and polynomially bounded fourth moments, since $|Z_*|=O(Q\log Q)$ deterministically. This proves $\mathbb E|Z_*-G|^2\le e^{-c d}$ for some $c>0$.

Finally approximate the amplitudes by (4) and $c_d$ by dyadic bisection with error at most $2^{-d}$. The change is at most $2^{-d}\operatorname{poly}(d)$ uniformly. The resulting $Z$ has the required additive form, because every $J_{jh}$ can be drawn as $\mathbf1[U<j]$ on a separate uniform cyclic factor of order $Q$. This concludes the proof.

## The first dense product

Use [[FIRST_DENSE_PRODUCT#Circulant sampling|Circulant sampling]] at the least power of two $L\ge 2N^{k+1}$. Supply each fresh vector and row from an independent such batch. Supply scalar draws independently across samples. Conditioned on the model, all samples are pairwise independent, even for the entire list of input draws and innovations.

**Local case.** In case 1, precompute all model-only vector values, including maxima. Between scalar reductions every local vector can then be expressed as a polynomial of fixed degree in the fresh entries at that site and a fixed number of previously computed scalars, with model-dependent coefficients. Treat each available scalar as a new indeterminate regardless of how it depends on the fresh variables. A transposed row times a scalar preserves the representation. At a vector mean or row product, expand in monomials in the scalars, including the row entry in the local polynomial if needed. Compute each resulting sum of site polynomials for all $s$ by [[FIRST_DENSE_PRODUCT#Circulant sampling|Circulant sampling]] in $\widetilde O(L)$ and evaluate using the actual values of the preceding scalars. This is exact for the unrounded operations with dyadic constants. The cost is $\widetilde O(L)$ for all reductions together. With at least one live vector this fits $\widetilde O(N^kt_I)$ since $t_I=\Omega(N)$ by [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]].

If only scalars are live, [[LOCAL_COMPUTATION|Lemma 4]] computes the clipped real Gaussian expectation with the given model as dyadic parameters to error $2^{-b}$ in $\operatorname{poly}(b)$ time. There are a fixed number of fresh scalars and operations. This cost fits the threshold even when $t_I=1$.

**Dense case.** Materialize the fresh vectors. For a square model matrix $M$ in the indicated orientation, precompute the matrix $N^{-1/2}MD$ for each summand. This costs $\widetilde O(N^3)$, including precomputations. Apply the weighted sum algorithm to the $N$ rows with these entries absorbed into the corresponding $P_i$. The result for all $s$ costs $\widetilde O(NL)$. Multiply by $\alpha_s$ and add. All other ordinary operations cost at most $\widetilde O(NL)$. A fresh matrix costs $\widetilde O(N)$ per column by the projection updates in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], also for repeated and transpose calls. Use the batched innovations on the first $N$ coordinates and separate independent draws on the fixed number of padding coordinates. Each column has the correct innovation law up to the coupling error below. The total $\widetilde O(N^3+NL)$ fits $\widetilde O(N^kt_I)$ by $k\ge1$ and $t_I=\Omega(N^2)$.

**Accuracy and uniformity.** Use the model reconstruction in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] and polynomial bounds from [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS]]. No part of the training run is needed. The Gaussian coupling of [[FIRST_DENSE_PRODUCT#Circulant sampling|Circulant sampling]] actually gives squared error $O(e^{-c b})$ with absolute $c>0$. Within one column use independent copies of that coupling. With probability $1-O(e^{-c' b})$ all its inputs are polynomially bounded and within $e^{-c'b}$ of the real Gaussian inputs, for some $c'>0$. For fresh matrix simulation use the same padding as Theorem 8, of size $2^{-\lfloor b^{3/4}\rfloor}$. Each of its boundedly many divisions has denominator at least that size in exact arithmetic whenever a new direction is normalized. In the recursion one can use normalized direction vectors, as in Theorem 8, without separately computing inverse Grams. Error amplification through these operations is at most $N^{O(1)}2^{O(b^{3/4})}$ on the good event. Thus the exponentially small input errors stay smaller than half the padding, and both the resultant error and the error from the padding itself are negligible. For the remaining operations use exact dyadic sums and products, with fixed constants and normalizations rounded to $O(b)$ fractional bits at sufficient precision. With the indicated preprocessing and bounded depth, lengths stay $\operatorname{poly}(b)$ and the propagation loss is polynomial in $N$. Overflow and unsafe divisions can use bounded fallback values.

Clip each column to $[0,2]$. In the notation of [[FIRST_DENSE_PRODUCT#Circulant sampling|Circulant sampling]] the marginal coupling and the real-to-printed reduction of Theorem 8 give, for each column output $Y_s$,
$$
|\mathbb E[Y_s\mid W]-\mu_N(W)|=\nu,\qquad
\mathbb E\operatorname{Var}(Y_s\mid W)=V_N+\nu.
$$
All calculations for fast sums return the same exact dyadics as evaluating the prescribed expressions on that column. Hence the pairwise independence is preserved. Averaging, clipping and rounding gives
$$
\mathbb E(\widehat\mu-\mu_N)^2\le V_N/L+\nu,
$$
up to changing the negligible error. Regularity absorbs $\nu$. As in Theorem 8 all operations on $\operatorname{poly}(b)$ bits can be printed with $\operatorname{poly}(b)$ overhead. Use ordinary sampling below a threshold $K(1+\log N)^K N^k$ and at finitely many small widths, and enlarge $K$ to cover these widths. This proves the claim under [[MECHANISTIC_TO_ORDER_K]].

### Scope

An arbitrary maximum of local functions depending on a fresh coordinate need not have a fixed-degree polynomial representation. A general dense product applied after a rectification of an earlier dense response is another case outside condition 2. These issues are relevant to the candidate $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]].

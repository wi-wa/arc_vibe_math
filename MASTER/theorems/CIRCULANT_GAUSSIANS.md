# STATEMENT

**Lemma 14.** Here and in [[FIRST_DENSE_PRODUCT]], $\widetilde O$ allows a fixed power of $1+\log N$, and $\nu$ denotes a quantity of size $O_D(N^{-D})$ for every constant $D$. The precision parameter $b$ is as in [[WIDE_ARCHITECTURE]]. Write $\phi_X$ for a characteristic function.


There is a uniform sampler of a dyadic random variable $Z$ with the following properties.

1. $Z$ is a sum of $\operatorname{poly}(b)$ functions of independent uniform variables, each on a cyclic group of power-of-two order $\operatorname{poly}(b)$. All tables are dyadic with bit lengths $\operatorname{poly}(b)$. They take $\operatorname{poly}(b)$ bit operations to prepare. Also $|Z|\le\operatorname{poly}(b)$.
2. There is a coupling with a standard normal $G$ satisfying $\mathbb E|G-Z|^2=\nu$.

Consequently, let $L$ be a power of two with $2N\le L\le N^{O(1)}$. One can generate $L$ pairwise independent columns of length $N$ of iid $Z$'s, with any fixed number $r$ of such arrays generated independently. For any fixed-degree polynomial $P_i$ in the $r$ site variables, with arbitrary dyadic coefficients of bit length $\operatorname{poly}(b)$ supplied to the circuit, one can compute all $L$ sums

$$
S_s=\sum_{i=0}^{N-1}P_i(Z^{(1)}_{is},\ldots,Z^{(r)}_{is})
\qquad(0\le s<L)
$$

exactly with circuit cost and printing time $\widetilde O(L)$. This bound includes generating the randomness in compressed form. Materializing the whole batch, if needed, costs $\widetilde O(NL)$. Taking $N$ lists of polynomials, for instance the rows of a dense matrix applied to a vector of site polynomials, costs $\widetilde O(NL)$.

# PROOF

## Why the cyclic construction works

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

## An additive sampler for a Gaussian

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

### Discrete probabilities, adjustable amplitudes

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

### Characteristic functions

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

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

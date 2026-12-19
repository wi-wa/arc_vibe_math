# STATEMENT

**Lemma 17.** Use the groups of [[BALANCING_POLYNOMIAL_OBSERVATIONS]], with $K$ a sufficiently large fixed constant, for instance $K=200(d+p+1)$, where $d$ bounds the degrees and $p$ the dimension of the observations. Fixed site dimensions can be absorbed into constants. In a positive-rank group use the retained dimension, also denoted by $p$. The following estimates are uniform over the group and tail. Set
$$
B=b^5,\quad \sigma=2^{-b^2},\quad \epsilon=2^{-b^4},\quad T=b^4 .
$$
Use independent site normals conditioned on their coordinate boxes $[-B,B]$. This loses negligible probability. Do **not** truncate the separate independent $p$-normal $G$ in the smoothing variable below. Write
$$
S_R=\sum_{i\in R}Y_i^R(Z_i)+\eta_R,\qquad
\eta_R=\sigma B_R G,\qquad
B_R=L_R^{-1}L_{R_0}.
$$
For $|\lambda|\le 2b$ tilt the entire product measure by $e^{\lambda\cdot S_R}/\mathbb E e^{\lambda\cdot S_R}$. Euclidean norms are used. The tilted law is again a product over the sites and noise. Let $f_R^\lambda$ denote the density of $S_R$ under the tilt.


1. Uniformly in $x,\lambda$,
$$
f_R^\lambda(x)=(2\pi)^{-p/2}e^{-|x-\lambda|^2/2}+o(1).
$$
Both its supremum and its Lipschitz constant are bounded by a dimension constant. At $\lambda=0$, $\Pr(|S_R|>b)=O_p(e^{-c_p b^2})$.
2. After $\widetilde O(|R|)$ preprocessing, $f_R^\lambda(x)$ can be evaluated to absolute error at most $\epsilon$ in $\operatorname{poly}(b)$ bit cost for $|x|\le b^2$. Evaluating to that error with $|x|>b^2$ will not be needed.
3. In the terminal tail, which has $\operatorname{poly}(b)$ sites, one can choose a bounded number of sites $P$ so that, under the same tilt, the density $h^\lambda$ of $\sum_{i\in P}Y_i^R+\eta_R$ is bounded by $b^{O(1)}$ everywhere. It can be evaluated to error $\epsilon$ in $\operatorname{poly}(b)$ bit cost. Wherever $h^\lambda(x)\ge\epsilon^{1/3}$ one can also sample the sites of $P$ conditional on this sum, with a coupling of error at most $\epsilon^{1/3}$ except with probability $O(\epsilon^{1/3})$. For this conditional sampling and evaluation it suffices to have dyadic $x$ with polynomial bit length. At a nearby point $x'$ with $|x'-x|\le N^{O(1)}\epsilon$ the unnormalised densities of the pivot variables on the two fibres differ in $L^1$ by at most $\epsilon^{1/2}$.

In parts 2 and 3 the tilts can be dyadic or obtained from the dyadics by the matrix operations in the balancing lemma. In every assertion the polynomial cost includes uniform printing.

# PROOF

## A uniform oscillation estimate

For a centred, variance-one polynomial $P$ of bounded degree in a bounded number of independent standard normals $Z$, write $\phi_P(t)=\mathbb E e^{itP(Z)}$. There are positive constants $C,c,\kappa$ depending only on the bounds such that
$$
|\phi_P(t)|\le C(1+|t|)^{-\kappa},\qquad
|\phi_P(t)|\le 1-c\min(t^2,1). \tag{1}
$$

Here is an elementary proof. The coefficient vectors are in a compact set and some nonconstant coefficient is bounded away from zero uniformly, by equivalence of norms on the centred polynomial space. Thus some first partial derivative has a coefficient bounded away from zero. A fixed-degree polynomial $Q$ in fixed dimension with such a coefficient has, on $[-R,R]^l$, a sublevel bound
$$
\operatorname{vol}\{|Q|\le u\}\le C(1+R)^C u^\alpha \qquad(0<u\le1)
$$
for some $\alpha>0$. In one variable if the set has length $s>0$, choose $D+1$ points spaced by at least $s/(3(D+1))$ by successive deletion, where $D\ge1$ bounds the degree. Lagrange interpolation bounds all coefficients by $C(1+R)^C us^{-D}$, after increasing the polynomial factor for $s>1$. In several variables use the coefficient polynomial of one power of the last variable that contains the prescribed coefficient. On the base where it has modulus below $\sqrt u$ use induction. On the complement use the univariate bound with coefficient at least $\sqrt u$. This proves the stated estimate.

For $|t|$ large take $R$ a sufficiently large multiple of $\sqrt{\log |t|}$ and discard the Gaussian tails and the set where that partial derivative has magnitude at most $|t|^{-1/2}$. In the remaining univariate slices split at the boundary tests and the zeros of the second derivative into boundedly many intervals of monotone derivative, allowing constant derivatives. Integrating $e^{itP}$ against the Gaussian density by parts on each gives $O(|t|^{-1/2})$, since the reciprocal derivative is monotone and bounded by $|t|^{1/2}$ and the Gaussian density has bounded variation. This proves the decay. Near zero the variance and bounded fourth moment applied to $P-P'$ for an independent copy give the second bound of (1). On any compact interval away from zero, compactness of the coefficient set suffices: modulus one would force $e^{itP}$ constant, impossible for a nonconstant continuous polynomial on a connected set of full Gaussian support.

## Fourier tails

Omit the superscript $R$ of $Y_i,Q_i$ temporarily. We have $|Y_i(z)|\le b^{-40}$ on the site box for all large $b$, by the coefficient bound from the balancing lemma and $K$. Thus every tilted, truncated site distribution has density relative to the original Gaussian between $1/2$ and two on this box. For a unit vector $u$ put $v_i=u^\top Q_i u$. For the characteristic function of the site variable in direction $u$ under the tilt, (1) gives
$$
\left|\mathbb E_\lambda e^{it u\cdot Y_i}\right|
\le \exp(-c'\min(t^2 v_i,1)+O(e^{-c' B^2})).
$$
Indeed, one minus the squared modulus is the expectation of $1-\cos(t u\cdot(Y_i-Y_i'))$ for independent copies. Restricting both copies to the box loses at most a constant times their tail probability, and the tilted density lower bound then gives the estimate. A zero variance gives the trivial bound. Since $\sum v_i=1$ and $v_i\le\delta$,
$$
\sum_i \min(t^2v_i,1)\ge \min(t^2,1/\delta).
$$
The noise remains Gaussian with covariance $\sigma^2 B_RB_R^\top\succeq\sigma^2 I$. Consequently the full characteristic function obeys
$$
|\phi_R^\lambda(\xi)|
\le 2\exp\big(-c'\min(|\xi|^2,1/\delta)-\sigma^2|\xi|^2/2\big). \tag{2}
$$
In particular its integral, also with weight $1+|\xi|$, outside $[-T,T]^p$ is $O_p(e^{-c''b^8}\sigma^{-p-1})\le\epsilon^3$ for all large $b$. Its full weighted integral is bounded by a constant. This proves the uniform upper and Lipschitz bounds by Fourier inversion.

## Central expansion and computation

Let $\mathcal M_R(z)=\mathbb E e^{z\cdot S_R}$ for complex $p$-vectors $z$, with bilinear dot product. For $|z|\le 20(p+1)T$ use the sum of the logarithms of the individual expectations, with each site logarithm continued from zero. The small box bound on $Y_i$ gives
$$
\log\mathcal M_R(z)=\tfrac12 z^\top z+o(1) . \tag{3}
$$
For detail, each linear and quadratic truncated moment differs from its untruncated one by at most $O(e^{-c B^2})$ by the polynomial bound and the Gaussian tails. The linear moments were zero, and the individual untruncated second moments sum to $I$. The sum of third-order remainders is at most
$$
C |z|^3 b^{-40}\sum_i \mathbb E|Y_i|^2=O_p(T^3 b^{-40}),
$$
where the expectations can be taken truncated. If the site expectations are $1+q_i$, then $\sum_i |q_i|\le C_p T^2$ and $\max_i |q_i|\le C_p T^2\delta+O(e^{-c B^2})$, by the same expansion and $|Y_i|\le b^{-40}$. Thus the corrections from $\log(1+q_i)-q_i$ sum to $o(1)$. The separate Gaussian term has magnitude at most $C_p T^2\sigma^2 N^{O(1)}=o(1)$. This proves (3) including the existence of the logarithms.

The transform under a tilt is $\mathcal M_R(\lambda+i\xi)/\mathcal M_R(\lambda)$. On compact frequency sets (3) gives convergence in absolute difference to $e^{i\lambda\cdot\xi-|\xi|^2/2}$ uniformly even for the stated growing $\lambda$. Equation (2) gives uniform integrable tails, by splitting at $1/\sqrt\delta$. Fourier inversion proves part 1's density approximation. Applying (3) to real multiples of the coordinate directions and using the exponential Markov bound proves the stated tail probability.

For part 2, store a polynomial approximation to $\log\mathcal M_R$ valid on the indicated box of complex arguments. One explicit implementation uses the site exponential Taylor series on $|z\cdot Y_i|\le1$, integration against the truncated Gaussian, and the series for $\log(1+q_i)$ on $|q_i|\le1/2$. Use accuracy $\epsilon^6$ or better per site. For the integration replace the unnormalised Gaussian density on the site box by a rational exponential polynomial of relative accuracy $\epsilon^{10}$ using $O(B^2+b^4)$ terms and divide by the integral of that polynomial. Integrate monomials at rational endpoints. Approximate the polynomial coefficients of $Y_i$ sufficiently accurately by dyadics first. The errors can be taken below $\epsilon^6$ because all numbers of variables are fixed, the exponential arguments for the site tilt are bounded, and polynomially many guard bits suffice for the coefficient norms on the boxes. The logarithm series can be applied to the resulting polynomial before summing, and the Gaussian log term is explicit. Degrees and bit lengths remain polynomial. Round coefficients to a sufficiently fine common dyadic denominator before summing over sites so the denominator length does not grow with the number of summands. The number of sites is at most $N$, so the final uniform error can be kept below $\epsilon^4$.

At a query evaluate the Fourier integral over $[-T,T]^p$ by forming the polynomial in $\xi$ approximating
$$
\log\mathcal M_R(\lambda+i\xi)-\log\mathcal M_R(\lambda)-i\,x\cdot\xi .
$$
Its modulus is $O_p(T^2+b^2 T)$ by (3), and the real part of the true expression is nonpositive. Thus the preceding absolute error in the exponent contributes at most $2\epsilon^4$ to the integrand. Exponentiate by a Taylor polynomial of degree $O_p(T^2+b^2 T+b^4)$ with sufficiently large constant and integrate monomials over the box. Include the $(2\pi)^{-p}$ factor. The factorial remainder bound gives error at most $\epsilon^3$ in the integrand. With (2), integration and numerical rounding cost at most $\epsilon$ in total. All expansions involve only fixed-dimensional polynomial arithmetic with polynomial degrees and bit lengths, so this computation per query is $\operatorname{poly}(b)$. The elementary constants are obtained as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]].

## A bounded set of final sites

Now $|R|\le\operatorname{poly}(b)$. Choose an integer $J$ with $J\kappa>p+1$ for (1). We can choose $J$ disjoint subgroups of at most $p$ sites each with covariance dominating $b^{-C}I$ in the present normalised coordinates. In fact deleting $Jp$ sites removes at most $Jp\delta I$, so the remaining covariance still dominates $I/2$. Factor the individual covariances as sums of at most $p$ rank-one matrices by taking square roots. By Cauchy–Binet the determinant of their total is the sum of squared $p$-minors of the resulting list of vectors. There are only polynomially many in $b$, so one minor has squared determinant at least $b^{-C}$. Since the total covariance is at most $I$, the corresponding at most $p$ sites give the desired lower bound. They can be selected by enumerating the bounded-size subsets and maximising the determinant of the summed covariance in the original coordinates, proportional to the determinant in normalised coordinates. Repeat on the remaining sites. Let $P$ be their union.

For any unit direction each subgroup has variance at least $b^{-C}$. Under the untruncated, untilted product law its scalar polynomial therefore has characteristic function at most $C'(1+b^{-C'}|t|)^{-\kappa}$ in modulus. The subgroups are independent. Their product is integrable over $\mathbb R^p$ with integral at most $\operatorname{poly}(b)$. The untruncated sum thus has density bounded by $\operatorname{poly}(b)$. Restriction and tilt on this bounded number of sites increase the measure by at most a constant factor, and convolution with the independent tilted Gaussian preserves the upper bound.

## Numerical integration and the final conditional sampler

Write $\Gamma=\sigma^2 B_RB_R^\top$. The tilted noise is normal with mean $\Gamma\lambda$ and covariance $\Gamma$. For the sites of $P$ on their boxes, let $q_\lambda(z)$ be their joint product density under the tilt. The joint density at the pivot variables and the sum is
$$
K_x(z)=q_\lambda(z)\,\varphi_\Gamma\left(x-\Gamma\lambda-\sum_{i\in P}Y_i^R(z_i)\right), \tag{4}
$$
where $\varphi_\Gamma$ denotes the centred normal density with covariance $\Gamma$. Its integral is $h^\lambda(x)$. Since $\Gamma\succeq \sigma^2 I$, the supremum of the noise density and its first derivative are at most $2^{O_p(b^2)}$. This gives the claimed $L^1$ stability under moving $x$.

For completeness, construct a nonnegative semialgebraic approximation to (4) within $L^1$ error $\epsilon^3$. Approximate the site densities as for (3), normalising by their fixed-dimensional integrals. Use dyadic approximations with polynomial guard precision for the Gaussian constants, normalised polynomial coefficients and matrices. The cost of the noise determinant and inverse is polynomial because $p$ is fixed and the inverse norm is bounded by $2^{2b^2}$. The site arguments and query have polynomial bit lengths, so the argument of the last exponential can be approximated to absolute accuracy $\epsilon^{10}$ on the whole box with polynomial guard bits. For its nonnegative quadratic argument divided by two, clamp negative approximations to zero, use zero density above $b^6$, and otherwise a Taylor polynomial for the negative exponential with uniform error $\epsilon^{10}$. Clamp any resulting negative density to zero. The discontinuity at the cutoff costs at most $O(e^{-b^6}+\epsilon^{10})$ before normalisation. This proves the $L^1$ claim using the bound on the determinant factor and the fixed dimension.

Integrate this approximation and sample from it using the chart construction in [[GAUSSIAN_CHARTS]]. Here the requested density itself is semialgebraic on a fixed-dimensional box. After rescaling to the unit box discard the part with density below $\epsilon^4$ in rescaled coordinates, split the remaining density into dyadic bands up to $2^{\operatorname{poly}(b)}$, and apply its triangular chart assertion to the coordinates and the density divided by the band power. Choose chart precision high enough that lost volume times the maximum density and all integrated polynomial errors together are at most $\epsilon^3$. Integrate the rational polynomials exactly on the chart cubes to obtain the total mass. For sampling use the positive beta mixtures and coordinate approximations there, with sufficiently increased precision. The number of bands is polynomial in $b$ and the required absolute errors use polynomial precision. Normalising when $h^\lambda(x)\ge\epsilon^{1/3}$ costs a factor at most $O(\epsilon^{-1/3})$ in errors. This proves part 3 including the stated coupling by overlap of densities. The argument also gives the mass estimate when it is too small to use for sampling.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

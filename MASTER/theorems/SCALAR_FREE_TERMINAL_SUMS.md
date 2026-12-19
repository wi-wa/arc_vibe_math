# STATEMENT

**Lemma 45.** This result for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] also includes order zero of Theorem 32 without live square products when the loss has no maximum. Put $n=N$ and use $\widetilde O$ for powers of $b$ in [[WIDE_ARCHITECTURE]], and $\nu=O_D(n^{-D})$ for every fixed $D$.


Suppose a regular program without live square products has real inference
$$
       \operatorname{clip}_{[0,2]}
                 \left(\lambda_n\sum_{i=1}^n f(w_i,Z_i)\right),       \tag{1}
$$
where $\lambda_n=1/n$ or $1/\sqrt n$, the $w_i$ are fixed-length tuples of model words at the sites and the $Z_i$ are independent fixed-dimensional standard Gaussian vectors. The function $f$ uses a fixed expression of rational coefficients, sums, products and maxima. Assume an ordinary real reduction as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], with the used bits of the words available and $\Omega(n)$ inference edges. Require on an event of probability $1-\nu$ that the actual model words have magnitudes at most $\operatorname{poly}(b)$ and a fixed positive fraction of the $w_i$ occur in each required fixed open box. It suffices to use the single box described below.

Then an advice-free estimator has squared error $\nu$ with size and printing $\widetilde O(n)$. In particular this holds for every scalar-free lazy architecture of [[CLASSES]] without live square products if its loss has no maximum, in the case of (1).

# PROOF

## Completing words

If $f$ is independent of the fresh argument, use the real reduction directly with minimum-magnitude model completions. Otherwise on some product of rational open boxes $B\times D$ the function is polynomial and, for a fresh coordinate, its partial derivative is bounded away from zero. Indeed off finitely many zero sets of nonzero polynomials the evaluation is locally polynomial. If all fresh derivatives vanished there, on almost every line parallel to a fresh axis the polynomial pieces would be constant on each interval and continuous across the endpoints. Continuity then gives independence everywhere. Shrink the boxes to get compact closures inside the polynomial piece, with bounded derivatives and the positive lower bound.

From the model bits choose any valid completion in $B$ at every site where possible, otherwise use minimum magnitudes. Intersect the prescribed bits with binary prefix intervals for each coordinate of $B$, in $\operatorname{poly}(b)$ steps by the digit construction of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]]. Any actual tuple in $B$ makes this possible. On the good event the completed words $\widehat w_i$ thus have both properties. Even if unused bits are completed differently from their training values the rounded inference is unchanged, by pruning. The real reduction with these completions therefore gives the required accuracy for the conditional mean, by coupling the independent fresh draws.

## The sum law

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

## Polynomial arithmetic

Use Taylor series in $\omega$. Bound a series by the sum of the absolute coefficient values times the corresponding powers of $2b$, using also $R$ for $x$. The factor for one site has constant term one, linear coefficient zero, and higher-degree norm at most $C b^2 L^2/n$ by the exponential series. Hence the product, or any subproduct, has norm at most $\exp(C b^2 L^2)$. The other exponential has norm at most $\exp(2bR)$. Truncate throughout above degree $J$ with $J$ a sufficiently large fixed multiple of $b^2 L^2+bR+b$. This gives the correct coefficients through $J$, with uniformly negligible tail on the integration box since the omitted terms gain $2^{-J}$.

Compute each site moment through degree $J$ to the requisite guard precision by local integration in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]]. Here the powers have polynomial degree in $b$ on a fixed list of polynomial pieces and can be expanded first by polynomial arithmetic. The rectangular truncation and its normalizing mass use the same integration. All dimensions are fixed. Multiply the truncated series successively, at $\operatorname{poly}(b)$ work per multiplication. Use polynomial guard bits in $b$, since each new rounding error in the weighted coefficient norm is amplified by at most $2^{\operatorname{poly}(b)}$ over the remaining product by the subproduct bound. The same estimate holds for rounded site factors with norm errors at most $2^{-b}$. Integrate monomials exactly at dyadic endpoints, cutting at the two clipping thresholds of the approximated affine argument. One can use dyadic slopes bounded below by $1/(2\sqrt n)$, approximate the clipping thresholds by bisection, and use the coefficient norm bound to cover all rounding. Thus negligible final error suffices with polylogarithmic bit lengths. The estimates include uniform printing and the output is clipped. Exceptional events contribute $\nu$ by boundedness.

## Application to training

With no scalar operand in the loss, use the rescaled reverse program of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]]. Without a maximum it uses exactly the operations of [[EMPIRICAL_STABILITY]], with deterministic scalar $c_n=\eta n^{-\sigma}=o(1)$ and a fixed number of steps. A row parameter counts here as a vector. All trained rows and vectors differ from their initial draws by $o(1)$ in normalized empirical $L^2$, with maximum magnitudes $\operatorname{poly}(b)$, except on probability $\nu$. This persists under rounding by the same polynomial comparison as in that theorem on Gaussian boxes of radius $b$. For any given box $B$ for the relevant distinct model vectors and rows, a fixed smaller box with closure inside it has positive probability under the initial independent normals. A positive fraction of sites occur there except with probability $\nu$ by the bounded-variable exponential inequality. Only an $o(1)$ fraction can travel outside $B$ on training. This verifies the required properties. An empty list of model vectors is allowed.

Without live square products the scalar-free syntax before a final mean or row product is sitewise, and a row can be used only at that final step. This gives (1). A direct fresh scalar or a scalar computed entirely from constants is covered by scalar integration in [[FIRST_DENSE_PRODUCT]]. The threshold and finite-width conventions are as in [[LOCAL_MAXIMA_AND_SELECTORS]]. By [[REGULAR]] the error bound gives every order including zero.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

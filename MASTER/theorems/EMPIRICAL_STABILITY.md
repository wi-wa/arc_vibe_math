# STATEMENT

This lemma strengthens the control of continuous tensor programs needed for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] in the setting of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]]. In particular the perturbation can decay more slowly than any prescribed power of the logarithm. We prove the estimates directly.

Let $n=N$, write $\nu=O_D(n^{-D})$ for every fixed $D$, and let $\widetilde O$ allow fixed powers of $1+\ln n$. Consider a fixed number of the following operations.
* Start with independent Gaussian vectors, normalized square matrices with independent entries of variance $1/n$, and uniformly bounded deterministic scalars. The vectors have iid standard normal entries and the matrices are independent of each other and the vectors.
* Form new vectors by the normalized matrices in either orientation or by applying one common tame function at the sites to vector coordinates and scalar inputs. Scalars are computed by tame functions of scalars and by empirical means of vectors.

Here a tame function in fixed dimension has polynomial growth and satisfies
$$
             |f(x)-f(y)|\le C(1+|x|+|y|)^C |x-y|
$$
uniformly. The functions can depend on $n$. This includes integration in a fixed number of additional standard normal variables of a jointly tame function. One can cap denominators and square root arguments below at positive fixed constants.

**Lemma 10.** For each fixed finite list of moments there is an event of probability $1-\nu$ on which:
1. Every vector has maximum coordinate $\widetilde O(1)$, and all specified empirical absolute moments are bounded by constants. All scalars are bounded by constants.
2. Every computed scalar differs from its expectation by $\widetilde O(n^{-1/2})$. The normalized operators have bounded spectral norm.
3. If the program is run again with the same Gaussian inputs and deterministic scalar changes $o(1)$, the changes in computed scalars are $o(1)$ and in vectors are $o(1)$ in every specified normalized empirical $L^p$ norm.

The little-oh bounds can be taken deterministic on the good events. Identical conclusions concerning closeness apply to a fixed list of auxiliary tame expressions, including conditional Gaussian means. This allows any finite list of tests to be fixed before the proof.

# PROOF

## Gaussian bounds and maximum coordinates

We use the following elementary norm estimate for a differentiable scalar function $f$ of a standard Gaussian array $X$, with polynomial growth of the function and derivative. With $X'$ independent, pass from $X$ to $X'$ along $X\cos t+X'\sin t$, $0\le t\le\pi/2$. At every $t$ the velocity is an independent standard normal given the location. Integrating and using Jensen and the norm triangle inequality gives, for $p\ge2$,
$$
 \|f-\mathbb Ef\|_{L^p}\le \tfrac{\pi}{2}\|\mathcal N(0,1)\|_{L^p}
                            \,\big\||Df|\big\|_{L^p}
                    \le C\sqrt p\,\big\||Df|\big\|_{L^p}.          \tag{1}
$$
For globally Lipschitz $f$ use smoothing and the Lipschitz constant on the right. In particular deviations by $\ln n$ times the Lipschitz constant have probability $\nu$, by choosing $p$ of order $(\ln n)^2$ with small constant. A real function Lipschitz on a subset extends to the same bound on the whole space by taking the infimum over points of the subset of their values plus the Lipschitz bound times the distance.

The spectral norm of every normalized matrix is at most a fixed constant outside probability $\nu$ and has bounded moments of all fixed orders. Indeed a maximal $1/4$-separated set on the unit sphere has size at most $9^n$ by disjoint balls. The operator norm is at most twice the maximum of the absolute bilinear form on two such nets. Use the Gaussian tail at variance $1/n$ and the union bound, integrating also for moments.

First assume all local functions smooth with derivatives bounded by the corresponding tame polynomial. Measure vector changes in Euclidean norm, scalar changes in $\sqrt n$ times absolute value, and changes in all underlying **standard** Gaussian inputs by their joint Euclidean norm. Inductively on a permutation-invariant event of probability $1-\nu$ every entry and scalar is $\widetilde O(1)$ and the maps into vectors and scalars are $\widetilde O(1)$-Lipschitz in these metrics restricted to this event. Also their derivatives at each such input obey the same bounds. The assertions for initialization, local functions and means follow immediately. At a matrix product use
$$
 \|M v-M'v'\|\le\|M\|_{\rm op}\|v-v'\|+
                      \|\sqrt n(M-M')\|_F\|v'\|/\sqrt n
$$
for the normalized matrices, also for transposes and for derivatives. This yields the Lipschitz bound and the $\widetilde O(\sqrt n)$ Euclidean output bound. By permutation symmetry on the current event the second moment there of each coordinate is $\widetilde O(1)$. Extend the coordinate as above. Its absolute value is $\widetilde O(1)$ with probability at least $2/3$ by that second moment and agreement on the event. Thus (1) for the extension bounds its mean in absolute value by $\widetilde O(1)$ and gives a $\widetilde O(1)$ coordinate bound outside probability $\nu$. Impose these bounds for all coordinates, retaining permutation symmetry. This closes the induction.

All fixed moments of all entries and derivatives before imposing the event have crude $n^{O(1)}$ bounds by fixed depth and polynomial growth. Hence the exceptional events make negligible contributions to any fixed moment. A scalar extension from the good event has the same crude bounds by comparison with one point of the event of polynomial Euclidean norm. Thus (1) on the extension with Lipschitz bound $\widetilde O(1/\sqrt n)$ proves the asserted scalar concentration around the true mean. It remains to replace powers of logarithms by constants in the empirical moments.

## Bounds uniform in width

For a Jacobian $J$ with $n$ rows denote its decreasing singular values by $s_j(J)$, padded by zeros to $n$ when necessary. We claim that for every fixed $p\ge2$, for each computed vector $v$,
$$
                \mathbb E\,n^{-1}\sum_j s_j(Dv)^p=O_p(1),\qquad
                \mathbb E|v_i|^p=O_p(1).                         \tag{2}
$$
Scalar moments are bounded as well. For use with $A$ of size $n$ by $n$, we have
$$
   \frac1n\sum_j s_j(AB)^p
       \le 2\left(\frac1n\sum_j s_j(A)^{2p}\right)^{1/2}
              \left(\frac1n\sum_j s_j(B)^{2p}\right)^{1/2}.
$$
Indeed $s_{2j-1}(AB)\le s_j(A)s_j(B)$ by restricting to the orthogonal complement of the top $j-1$ right singular directions of $B$ and requiring the image to avoid the corresponding directions of $A$, then using the minimum over subspaces of codimension at most $2j-2$. The same argument gives $s_{2j-1}(B+C)\le s_j(B)+s_j(C)$, sufficient for bounded sums. Expectations of the product bound use Cauchy–Schwarz again.

Prove (2) for all fixed $p$ by induction in program order. It holds at initialization. For local maps the vector derivative terms are earlier Jacobians multiplied on the left by diagonal matrices with entries of polynomial growth, so the first bound follows for these terms. A derivative term via a scalar argument has rank at most one and operator norm $\widetilde O(1)$ on the good event by the previous section. Its normalized singular value sum has mean at most $\widetilde O_p(1/n)+\nu$. At $M v$, the inherited term is $M Dv$ and the direct derivative with respect to the underlying matrix has operator norm $\|v\|/\sqrt n$. This proves the first bound also for these products, allowing matrix reuse. Scalar moments follow by Jensen and polynomial growth. For the coordinate moment, its mean is bounded by growth and earlier moments for local functions, and at a matrix product by symmetry and
$$
            \mathbb E\,n^{-1}\|Mv\|^2\le
                     \mathbb E\,\|M\|_{\rm op}^2 n^{-1}\|v\|^2=O(1).
$$
The average of the $p$th powers of the row norms of $Dv$ is at most $n^{-1}\sum_j s_j(Dv)^p$ by convexity of $x^{p/2}$ on the diagonal entries in a spectral decomposition of $Dv Dv^\top$. Thus symmetry gives the needed derivative moment of each coordinate. Formula (1) finishes (2).

Smoothness can be removed by convolving each local function with a smooth probability density supported in a ball of radius tending to zero. The growth and derivative bounds are uniform by tameness. For each fixed $n$ the outputs converge and so do fixed moments by growth. The probability estimates transfer using twice the indicated thresholds, since the bounds were uniform in the smoothing. Apply the scalar assertion to empirical means of powers of absolute values (increasing the moment as needed) and use (2). This gives the constant empirical bounds on events of probability $1-\nu$.

## Small changes

Use the bounds simultaneously for both programs with the moments needed below. Local tame operations preserve convergence of differences in normalized $L^p$ by Hölder at larger exponents. Empirical means use the normalized $L^1$ bound. A matrix call gives convergence in normalized $L^2$ by the spectral norm. Interpolate with the constant normalized $L^{2p+2}$ bounds to obtain convergence in any required $L^p$. As the program is fixed, any target list entails only a finite list of larger moments. This proves the lemma.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

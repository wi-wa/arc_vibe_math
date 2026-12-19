# STATEMENT

**Lemma 7.** A product of real unit vectors of length two can be sampled in a union of polynomially many product bases. The expected number of listed coefficients is at most one. The second moment grows by less than a factor $2^{.594}$ per bit. The improvement over direct sampling in one orthogonal basis will be used in [[TWO_DENSE_WINDOWS_AT_ORDER_TWO]].


For every sufficiently large $m$ there is a list of $\operatorname{poly}(m)$ product bases of $(\mathbb C^2)^{\otimes m}$. Their two-dimensional factors are from a fixed finite list of real bases. Given real unit vectors $v_1,\ldots,v_m\in\mathbb R^2$, write $v=\bigotimes_i v_i$. There is a random vector $Y$, represented by a basis from the list and $K$ coefficients in it, satisfying
$$
 \mathbb E Y=v,\qquad \mathbb E\|Y\|^2\le 2^{.594m},\qquad
 0\le K\le 2^m,\qquad \mathbb E K\le 1.                         \tag{1}
$$
The vector $Y$ is either zero or a scalar times a product of unit vectors. All scalars and listed coefficients are at most $2^{O(m)}$ in absolute value. Its product description with $K$ can be found in $\operatorname{poly}(m)$ real operations, and a specified coefficient takes $\operatorname{poly}(m)$ operations from that description. The same holds for printing the list. The bit version below permits negligible errors for $m=\Theta(\log N)$.

### Pricing a two-dimensional decomposition

Write $e_\theta=(\cos\theta,\sin\theta)$ and $\dot e_\theta=e_{\theta+\pi/2}$. Fix
$$
 \alpha=.56,\qquad \beta=.66,\qquad
 B_r=(e_{r-\alpha},e_{r+\alpha}).
$$
Given a basis $B_r$, a unit vector equal to a signed basis vector costs one coefficient. An arbitrary complex unit vector costs two. For a presentation $x=\sum_a c_a w_a$ with unit vectors $w_a$ and costs $k_a\in\{1,2\}$ define
$$
 G=\sum_a |c_a|\sqrt{k_a}.
$$
The following construction uses presentations, so an upper bound on $G$ always suffices.

For now work with $B_0$. Reduce $\theta$ modulo $\pi$ to $[-\pi/2,\pi/2]$ and reflect to $[0,\pi/2]$, transporting the basis axes, signs and derivative accordingly. For $e_\theta$ and its derivative use these presentations.

1. For $0\le\theta<\alpha$, write $A=\cos\theta/\cos\alpha$, $B=\sin\theta/\sin\alpha$. The two coefficients on the basis vectors are $(A-B)/2,(A+B)/2$. Differentiate them to get the coefficients for $\dot e_\theta$.
2. For $\alpha<\theta<\alpha+\pi/4$, put $x=\theta-\alpha$, $c=\cos x$, $s=\sin x$. The two vectors are $e_\alpha,e_{\alpha+\pi/4}$ with costs $1,2$ and coefficients $c-s,\sqrt2\,s$. Again differentiate.
3. For $\theta>\alpha+\pi/4$ use one vector of cost two, allowing its direction to change under perturbation.

Let $F=\ln G$ on the unperturbed unit vector, $u=F'$, and in the first two cases set
$$
 D=\frac{\sum_a\sqrt{k_a}\,(c_a')^2/c_a}{G}.
$$
Here signs are absorbed into $w_a$, so all $c_a>0$. In the last case use $D=1$. Thus for the reflected angle the formulas are
$$
\begin{array}{c|c|c|c}
 & F & u & D\\ \hline
1&\ln(\cos\theta/\cos\alpha)&-\tan\theta&
 \tan^2\theta+\dfrac{\cos^2\alpha}{\cos^2\theta\,(\sin^2\alpha-\sin^2\theta)}\\[3pt]
2&\ln(c+s)&(c-s)/(c+s)&
 (c+s)/(c-s)+2c^2/(s(c+s))\\[3pt]
3&\ln\sqrt2&0&1
\end{array}                                                       \tag{2}
$$
Undoing reflection negates $u$. At a boundary take $F$ by continuity and use no perturbation if either basis hits a boundary. Everywhere $|u|\le 1$ and $D\ge1$ on the open pieces.

For complex $z$, present $e_\theta+z\dot e_\theta$ with the same two vectors and coefficients $c_a+z c_a'$ in the first two cases. In the third case the price is $\sqrt{2(1+|z|^2)}$. In every case the log price satisfies
$$
 \ln G(z)\le F+(\Re z)u+|z|^2 D/2.                              \tag{3}
$$
Indeed the two-vector case uses
$|c+zc'|\le c+(\Re z)c'+|z|^2(c')^2/(2c)$ by concavity of the square root, followed by the tangent bound for the logarithm.

### Changing bases along a circle

Use the two candidate bases $B_r,B_{r+\beta}$ for a given angle $\theta$. Let $F_0,u_0,D_0$ and $F_1,u_1,D_1$ be (2) at $\theta-r,\theta-r-\beta$ respectively. Put
$$
 t=-\frac{2(u_0-u_1)}{\pi(D_0+D_1)} .
$$
At the exceptional angles above put $t=0$. For $\xi$ on the unit circle consider
$$
                      e_\theta + \xi\, t\,\dot e_\theta .
$$
Use the first basis when $\Re\xi\ge0$ and the second otherwise. Average (3) over uniform $\xi$. Since $\mathbb E[(\Re\xi)_+]=1/\pi$, the average log price is at most
$$
       \frac{F_0+F_1}{2}-\frac{1}{\pi^2}
                                \frac{(u_0-u_1)^2}{D_0+D_1}.     \tag{4}
$$
The second term is read as zero on the exceptional angles. Averaging further over uniform $r$ modulo $\pi$ gives
$$
                   \mathbb E_{r,\xi}\log_2 G^2 < .593.           \tag{5}
$$

Here are explicit checks of the numerical inequality. On $[0,\pi]$ the means of $F$ and
$$
 H(\theta)=\frac{(u(\theta)-u(\theta-\beta))^2}
                       {D(\theta)+D(\theta-\beta)}
$$
are respectively below $.2083$ and above $.029$. This gives $2(.2083-.029/\pi^2)/\ln 2<.593$. A reproducible outward-rounded check is in [cost_certificate.py](../cost_certificate.py). It uses $4096$ equal intervals. For $F$, take the midpoint sum and add $\pi/(2\cdot4096)$ since $F$ is continuous with slopes bounded by one. For $H$, use zero on any interval crossing a fold or a breakpoint of either argument. Otherwise interval-evaluate (2), use the distance of the interval for $u_0-u_1$ from zero in the numerator, and use the upper endpoint of the denominator. The resulting bounds are $.208226$ from above and $.029217$ from below. The script encloses $\pi$ by Machin's formula, encloses sine and cosine by the first 16 terms at the argument midpoint with a Lipschitz correction, and uses 18 terms of the series for $2\operatorname{arctanh}((x-1)/(x+1))$ for $\ln x$.

### One short list for all products

First discretize each input factor to a nearby real unit vector $e_{\theta_i}$. In the decomposition of the perturbed vector, add the exact correction $v_i-e_{\theta_i}$ as an extra cost-two term. This raises $G$ by at most $\sqrt2\|v_i-e_{\theta_i}\|$. Before the correction $G\ge\|e_{\theta_i}+\xi t\dot e_{\theta_i}\|\ge1$. A sufficiently fine **fixed** angle grid therefore preserves (5) with upper bound $.5932$. Either sign of $e_{\theta_i}$ is allowed.

Choose $r$ and an auxiliary phase $\eta$ independently on fine fixed equally spaced grids on $[0,\pi)$ and the unit circle, of power-of-two sizes. For any fixed $\zeta$ on that circle, use $\xi=\eta\zeta$. The bound
$$
               \mathbb E_{r,\eta}\log_2 G^2\le .5934              \tag{6}
$$
holds uniformly in $\zeta$ for sufficiently fine grids. Indeed the finite list of representative angles has bounded piecewise continuous log prices in $r,\arg\xi$, with possible jumps only at the finitely many sector boundaries and the two phase switches. The uncorrected prices are bounded between one and an absolute constant by the presentations and $|t|\le2/\pi$. The grids give Riemann sums uniformly for translated phase grids, by removing arbitrarily short neighborhoods of the boundary lines and using uniform continuity elsewhere. The small correction has the stated uniform price bound. The grids may avoid all angle breakpoints for the finite list by a common offset.

Let $L$ be the least power of two strictly greater than $m$. Use a seed to select 4-wise independent pairs $(r_i,\eta_i)$ for the coordinates $1\le i\le m$. There are $\operatorname{poly}(m)$ seeds. For instance take a finite field of size a power of two at least $m$ and the fixed grid product size, with minimal such degree, evaluate a random cubic at $m$ distinct field points, and use the required number of bits in a polynomial basis. One can find an irreducible polynomial by exhaustive tests in $\operatorname{poly}(m)$ time. Independence on any four coordinates follows from cubic interpolation.

For a fixed $L$th root $\zeta$ of unity, let $Z_i=\log_2 G_i(\eta_i\zeta)^2$ for the price at coordinate $i$. By (6) these are bounded, 4-wise independent, with means at most $.5934$. Expanding the fourth power gives
$\mathbb E(\sum_i(Z_i-\mathbb E Z_i))^4=O(m^2)$, since terms containing a singleton index vanish. Thus the probability that $\sum_i Z_i>.5937m$ is $O(m^{-2})$. A union bound over $L\le2m$ roots gives one seed satisfying the bound for every root. Find such a seed by enumeration, allowing slack to $.594m$ in numerical comparisons.

The product basis for each seed and root is independent of the factors $v_i$. The decision between $B_{r_i}$ and $B_{r_i+\beta}$ uses only the sign of $\Re(\eta_i\zeta)$, determined by the discrete phase indices. The list contains all these bases. With the chosen seed, averaging
$$
                \bigotimes_{i=1}^m
                (v_i+\zeta\eta_i t_i\dot e_{\theta_i})             \tag{7}
$$
over the roots gives $v$ exactly, because (7) is polynomial of degree at most $m<L$ with constant coefficient $v$. This step allows the improved bound in (4) even though the desired factors are real.

### Sampling the terms

Choose a uniform root. The selected presentations expand (7) into terms $c_s w_s$ with $w_s$ a product of unit vectors. Their costs $K_s$ multiply across the factors, so the word probabilities
$$
             p_s=\frac{|c_s|\sqrt{K_s}}{\prod_i G_i}
$$
form a product distribution. Draw a word from this law and retain it with probability $1/K_s$. When retained, set
$$
             Y=\frac{c_s}{|c_s|}\sqrt{K_s}\left(\prod_i G_i\right) w_s,
             \qquad K=K_s.
$$
Otherwise set $Y=0,K=0$. Thus $\mathbb E K=1$. Conditional on the root, the expectation is (7) and the second moment is $\prod_i G_i^2$. This proves (1). Each arbitrary factor uses two coordinates in its chosen basis and each basis factor uses one, so $K_s$ coefficients suffice. The bases have bounded condition numbers, proving the size bound.

### Bit implementation

Use the precision convention of [[WIDE_ARCHITECTURE]] with $m=\Theta(\log N)$. Suppose the $v_i$ are available to $2^{-\Omega(b)}$ absolute accuracy, $b=\lceil\log_2(N+1)\rceil^2$. The grids and representative angles are fixed constants, and any representative within the prescribed tolerance suffices. In particular there is no requirement of stability at a nearest-neighbor tie. Choose using extra slack in the grid spacing. Construct bases and trigonometric functions by series to a sufficiently large multiple of $b$ bits. All tests of root signs use exact indices. The finitely many values in (2) at grid arguments are bounded constants. The seed search has a fixed gap between the guaranteed and accepted bounds on the mean log price.

Terms with coefficients of modulus below $2^{-\Omega(b)}$ may be dropped before normalization. This changes the vector by $2^{-\Omega(b)}$ and its price by that order, since $m$ is logarithmic, every local decomposition has bounded size and norm, and the chosen threshold can be fixed well above all elementary rounding errors. Use extra guard bits when dividing by a retained coefficient or normalizing a correction. Alternatively couple the draws to the exact presentations with the selected grid angles and seed. Each local probability changes by $2^{-\Omega(b)}$, and each division by a tiny coefficient affects only an event of that order. Dyadic draws with $O(b)$ bits suffice. The printed description and any requested listed coefficient have the same polynomial costs in $m$ and agree to $2^{-\Omega(b)}$ except on probability $2^{-\Omega(b)}$. The finitely many small widths can use direct enumeration when the theorem is applied.

This lemma uses neither an assumption on the angular distribution of the input nor an average over the architecture weights. Its randomness is private to the estimator.

# PROOF

The statement above includes its proof.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]].

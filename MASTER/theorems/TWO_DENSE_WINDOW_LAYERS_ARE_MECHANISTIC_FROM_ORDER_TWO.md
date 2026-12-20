# STATEMENT

**Theorem 33.** The architecture $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] is advice-free [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every integer $k\ge2$. At the order-one budget it also has an advice-free estimator satisfying
$$
 a_{N,m}\le \widetilde O(V_N N^{-1.90})
 \qquad(m\ge K N(1+\ln N)^K)
$$
for some fixed $K$.

# PROOF

## Orders three and higher

Fix $k\ge3$. We first reduce to sign patterns. The same reduction will also be used at smaller orders.

### Algorithms used

Use the printer and precision conventions of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Write $\widetilde O$ for fixed polylogarithmic factors and $\nu$ for quantities smaller than any power of $1/N$. Two matrix products are useful.

1. Put $\beta=k+1-13/200$. As $\beta<\beta_k$ for $k\ge3$, the rational block algorithm of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] prints and evaluates an $N\times N$ by $N\times\lceil N^\beta\rceil$ dyadic product in $\widetilde O(N^{k+2})$. This uses [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent theorem]].
2. An $N\times m$ by $m\times C$ dyadic product for $m=\lfloor N^{.46}\rfloor$ and $N\le C\le 2N$ costs $\widetilde O(N^2)$ to print and run, including polylogarithmic operand bit lengths. Apply [[UNEQUAL_RECTANGULAR_PRODUCTS|Lemma 6]] with $a=c=1$ and $d=.46<1/2$ to at most two blocks of $N$ columns.

### Reduction to sign patterns

Use $p=5$ and the notation of Theorem 24. Work first with real Gaussians, writing $G=(w_0,w)$ for the final readout, independent of the selectors $(z,u,v,T)$ and matrices $M_1,M_2$. Write $q=\min(1,(\operatorname{mean}z)^2)$ and let $J$ be the number of active coordinates, those with $g_i>0$. We may return zero if $q>(1+\log_2 N)^2/N$ or $J>(1+\log_2 N)^5$ since this has probability $\nu$ by the proof of Theorem 24. Also return zero if $q<N^{-k-10}$, at squared cost at most $36N^{-(k+10)(4p+4)}$. Off these cases
$$
T_1=q^{2p}P(\langle G,e_*\rangle),\qquad T_2(x)=q^{2p}\lambda_xP(\langle G,e_x\rangle),\qquad P(t)=(q^2-t^2)_+
$$
sum to the output for all large $N$. We have $2\le\lambda_x\le 5$ and $\mathbb E_GT_2(x)^2\le C_0q^{4p+5}$.

The partial-window, unsaturated-input, and large-$J$ arguments of Theorem 24(c) apply verbatim with this $p$ and both dense layers. For clarity, if any window is partial, average $N^k$ full passes. The conditional probability of this branch given $z$ is $\widetilde O(Nq^2)$, giving squared error contribution $\widetilde O(N^{-(4p+5)}N^{-k-1})$. With full windows and $D=2^J>N^{k+1}$, use the Hermite truncation of the readout at degree $O(\sqrt J\log N)$, with the constant chosen using $c_2$ from the separation statement for $d=2$. Pairs lacking an opposite saturated coordinate have probability $O(1/D)$ and the remaining pairs have correlation at most $1-c_2/\sqrt J$ except on probability $\nu$. As in Theorem 24(c), $\widetilde O(N^k)$ passes suffice for the same error bound.

For full windows with $D\le N^{k+1}$, write $\Sigma$ for saturation of every active coordinate. Given $\Sigma$ the input to layer one is $q^3t$ on the active coordinates with $t$ uniform on $\{\pm1\}^J$, and zero elsewhere. The model-only term $T_1$ is computed once. Estimate the unsaturated contribution $\mathbb E_x T_2(x)\mathbf1_{\Sigma^c}$ by $N^k$ full independent passes with the same indicator. Its squared error averaged over $G$ is at most $C_0Jq^{4p+6}N^{-k}$. It remains to estimate
$$
H=\frac1D\sum_t T_2(t),
$$
and multiply by $\Pr(\Sigma)=(2\Phi(-q))^J$. If $D\le R=\lceil N^\beta\rceil$, compute $H$ exactly by the first matrix algorithm. Henceforth
$$
N^\beta <D\le N^{k+1}.
$$

### The first layer is sparse after a partial Walsh transform

Let $C=2^{\lceil\log_2 N\rceil}$, $P_0=D/C=2^L$ and split $t=(v,u)$ into $L$ prefix signs and $\log_2 C$ suffix signs. The first-layer vector normalized by $q^4$ has rows
$$
h_j(t)=\operatorname{clip}_{[0,1]}\left(\frac{\sum_{\ell=1}^J A_{j\ell}t_\ell}{q\sqrt N}\right),
$$
where $A$ consists of the active columns of $M_1$. Compute all $h_j(t)$ and their partial Walsh coefficients
$$
B_{jS}(u)=\mathbb E_v h_j(v,u)\prod_{\ell\in S}v_\ell,\qquad a_{jS}=\left(\mathbb E_u|B_{jS}(u)|^2\right)^{1/2}
$$
for subsets $S$ of the prefix bits. Keep the $mP_0$ largest $a_{jS}$ across all pairs $(j,S)$, setting the remaining blocks $B_{jS}$ to zero. Write $\widetilde h$ for the inverse partial Walsh transform. We claim
$$
\mathbb E_{M_1,t}\varepsilon_t^2\le\widetilde O(N^{-.30}),\qquad
\varepsilon_t=\|h(t)-\widetilde h(t)\|_2/\sqrt N,
\tag{1}
$$
uniformly given the selectors in this branch.

To prove this, put $B=(1+\log_2N)^3$. All margins $\sum_\ell A_{j\ell}t_\ell$ lie in $[-B,B]$ except on probability $\nu$. Extend the scalar clipped linear function of this margin to a continuous $4B$-periodic function, tapering linearly from 1 to 0 on $[B,2B]$ and using zero on $[-2B,-B]$. Its variation per period is 2, so the Fourier coefficients are $O(1/(1+|r|))$. A Fejér sum through $R_0=N^{20(k+2)}$ has uniform error $O((1+B/(q\sqrt N))\log R_0/R_0)$ by the Lipschitz bound and the first absolute moment of the Fejér kernel. This is $O(N^{-10(k+2)})$. These waves are only used for the estimate.

For one wave of frequency $\omega=\pi r/(2B)$, the suffix factor has modulus one. The sum over $S$ of the suffix $L^2$ norms of its prefix Walsh coefficients is
$$
\prod_{\ell=1}^L\big(|\cos(\omega A_{j\ell})|+|\sin(\omega A_{j\ell})|\big).
$$
The second moment of this product is at most $(1+2/\pi)^L$. Indeed $|\sin x|=2/\pi-(4/\pi)\sum_{l\ge1}\cos(2lx)/(4l^2-1)$, and each cosine has nonnegative expectation for a centered Gaussian. Independence across $\ell$ gives the product. By the triangle inequality in $L^2(M_1)$, the Fejér approximation and Parseval for its remainder,
$$
\mathbb E_{M_1}\left(\sum_S a_{jS}\right)^2\le \widetilde O((1+2/\pi)^L).
$$
On the exceptional margin event one may use $\sum_S a_{jS}\le\sqrt{P_0}$.

The sum of squares of all discarded $a_{jS}$ is bounded by $(\sum_{j,S} a_{jS})^2/(mP_0)$. Parseval and Cauchy–Schwarz now give
$$
\mathbb E_{M_1,t}\varepsilon_t^2
\le \widetilde O\left(\frac{N}{m}\left(\frac{1+2/\pi}{2}\right)^L\right).
$$
Here $L\ge2.935\log_2N-1$, $1-\log_2(1+2/\pi)>.289$ and $.289\cdot 2.935-.54>.30$. This proves (1).

For $k\ge4$ one may avoid the second matrix algorithm entirely by setting $C=1$, $L=J$, and $m=1$. Then $L\ge4.935\log_2 N$, so $.289\cdot4.935-1>.30$. Group products below become ordinary outer products with $N$ outputs each. This variant uses only the matrix multiplication result already cited in Theorem 25.

The Walsh transforms and all errors $\varepsilon_t^2$ cost $\widetilde O(ND)$. To obtain $M_2\widetilde h$, group retained blocks for each $S$ in groups of at most $m$ rows, padding the last one. In total there are at most $2P_0$ groups. In each group multiply the corresponding columns of $M_2$ by the $m\times C$ array of retained suffix values, using the second matrix algorithm. Sum by $S$ and invert the Walsh transform. For the stated choice $N\le C\le 2N$, total cost is $\widetilde O(ND)$, including routing the selected entries by sorting and segmented sums.

### Screening and exact samples

Let $b(t)$ denote the second layer normalized by $q^5$, obtained by applying the same clipped linear function to each row of $M_2h(t)$. Write $\widetilde b(t)$ for the result with $\widetilde h(t)$. Define
$$
z_t=w_0+\langle w,\mathbf 1+b(t)\rangle/\sqrt N,\qquad
\widetilde z_t=w_0+\langle w,\mathbf 1+\widetilde b(t)\rangle/\sqrt N.
$$
In particular $T_2(t)=q^{2p}(\lambda_tq^2-z_t^2)_+$. Put
$$
r_t=(1+\log_2N)^4\left(\sqrt{\varepsilon_t}+N^{-1/2}\right),
\qquad \mathcal C=\{t:|\widetilde z_t|\le r_t\}.
$$
Apart from probability $\nu$, simultaneously for all patterns,
$$
|z_t-\widetilde z_t|\le r_t/2.
\tag{2}
$$

Indeed, $\|h(t)\|\ge c\sqrt N$ simultaneously except on probability $\nu$, by independence of rows and a binomial tail. Conditional on $M_1$, if $\varepsilon_t\le c/2$, the angle between $h(t)$ and $\widetilde h(t)$ is $O(\varepsilon_t)$ and each has norm at least $c\sqrt N/2$. For a Gaussian row of $M_2$, distinct clipped values thus have probability $O(\varepsilon_t+q)$, by the sign disagreement formula and the Gaussian small-ball bound on either unsaturated interval. The same bound with a larger constant holds for $\varepsilon_t>c/2$. By independence of rows and a union bound, $\|b(t)-\widetilde b(t)\|^2\le O(N\varepsilon_t+(\log N)^3)$ for all $t$ off probability $\nu$. The readout difference is Gaussian of conditional variance $\|b(t)-\widetilde b(t)\|^2/N$, proving (2).

It follows that all patterns with $T_2(t)>0$ are in $\mathcal C$, and $|z_s|\le 2r_s$ for every $s\in\mathcal C$. Sample $R$ independent uniform candidates with replacement and return their average $T_2$ multiplied by $|\mathcal C|/D$, or zero when empty. Use the first matrix algorithm for this batch of exact evaluations. Conditional on the model, the conditional variance is at most
$$
\frac{1}{R D^2}\sum_{s,t}\mathbf1_{s\in\mathcal C}\,T_2(t)^2.
$$
The omission bias vanishes on (2) and contributes $\nu$ in mean square otherwise.

To bound the variance average, on the good event each summand is at most
$$
25q^{4p+4}\mathbf1_{\{|z_s|\le 2r_s,\ |z_t|\le \sqrt5q\}}.
$$
The separation proof of Theorem 24 applies simultaneously to all distinct pairs by a union bound, except on probability $\nu$. Given the selectors and matrices on this separation event the pair $(z_s,z_t)$ has density bounded by $O(J^{1/4})$ for $s\ne t$, and the radii are already fixed. The joint probability is therefore $O(J^{1/4}qr_s)$, and for $s=t$ the probability is $O(q)$. By (1), $\mathbb E_{M_1,s}r_s\le\widetilde O(N^{-.075})$. Hence
$$
\mathbb E(\widehat H-H)^2
\le\widetilde O\left(\frac{q^{4p+5}}{R}\left(D^{-1}+N^{-.075}\right)\right)+\nu
\le\widetilde O(N^{-(4p+5)}N^{-k-1}).
$$
The last display is conditional on the selectors. Truncating the final estimate to $[0,2]$ only improves its distance to the target.

### Precision and printing

Couple each printed Gaussian to a real Gaussian as in Theorem 24. The branch tests and active coordinates agree except on probability $\nu$, using the same density estimates for the additional cutoffs on $q$. The lower cutoff ensures inverse powers of $q$ are polynomial. All quantities other than tests, sorting and the previously treated Hermite branch require only fixed-degree arithmetic with polynomial bounds. Partial Walsh transforms have polynomial norm and use only additions and dyadic rescaling. Use dyadic accuracy $2^{-\Omega(b_N)}$ with $b_N=\lceil\log_2(N+1)\rceil^2$, and polynomially bounded integer parts. This gives negligible perturbations, including after square roots by Hölder continuity.

Two discontinuities require care. Select the retained pairs using the actual computed coefficients, with arbitrary tie breaking. The sum of discarded squared norms for the real coefficients then differs from the optimal sum by $\nu$, since every score changes by $\nu$ and there are polynomially many scores. Use this selected support in (1) and (2). It is independent of the real $M_2,G$. Evaluate the preliminary readouts and radii on the printed values. On the same events as above their deviations from the real quantities with this support are $\nu$. The radii are at least $N^{-1/2}$, so the printed candidate list still includes every active term and implies $|z_s|\le 2r_s$ for each listed pattern. No stability of the list itself is needed. Uniform candidate draws may use $O(b_N)$ bits and rounding down after multiplication by the list length, giving total variation $\nu$ over the batch. Sorting networks route all list accesses in $\widetilde O(ND+NR)$ work. Compute all possible $J$ in the sign-pattern branch with masks, a logarithmic number of circuits. The Hermite, partial-window and unsaturated branches transfer as in Theorem 24.

Total cost including printing is $\widetilde O(N^{k+2})$ and $V_N\asymp N^{-(4p+5)}$ by Theorem 24. Taking the prescribed polylogarithmic budget constant large enough, using [[SAMPLING_THEN_ENUMERATION|Theorem 5]] below threshold and enlarging the constant for finitely many widths completes the proof.

## Sampling by rotation

A product of real unit vectors of length two can be sampled in a union of polynomially many product bases. The expected number of listed coefficients is at most one. The second moment grows by less than a factor $2^{.594}$ per bit.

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
are respectively below $.2083$ and above $.029$. This gives $2(.2083-.029/\pi^2)/\ln 2<.593$. For an outward-rounded check use $4096$ equal intervals. For $F$, take the midpoint sum and add $\pi/(2\cdot4096)$ since $F$ is continuous with slopes bounded by one. For $H$, use zero on any interval crossing a fold or a breakpoint of either argument. Otherwise interval-evaluate (2), use the distance of the interval for $u_0-u_1$ from zero in the numerator, and use the upper endpoint of the denominator. The resulting bounds are $.208226$ from above and $.029217$ from below. The script encloses $\pi$ by Machin's formula, encloses sine and cosine by the first 16 terms at the argument midpoint with a Lipschitz correction, and uses 18 terms of the series for $2\operatorname{arctanh}((x-1)/(x+1))$ for $\ln x$.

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

## Order two

### Reduction and parameters

Use the reduction to sign patterns in [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Orders three and higher|Orders three and higher]], with $k=2$, $p=5$, and
$$
                R=\lceil N^{2.914}\rceil,\qquad D=2^J.
$$
The reduction, screening argument and precision analysis there allow $k=2$ provided the exact batch fits and the preliminary first-layer approximation has sufficiently small mean squared error. In detail, $2.914<(3+\sqrt 8)/2$, so by [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER]] up to $R$ exact evaluations fit in $\widetilde O(N^4)$, where $\widetilde O$ hides fixed polylogarithmic factors. Use $N^2$ full passes for partial windows or to estimate the unsaturated contribution, the degree-$O(\sqrt J\log N)$ Hermite scheme of Theorem 24 for $D>N^3$, and exact evaluation of the saturated contribution for $D\le R$. The selector cutoffs and the term depending only on the model are unchanged. These steps use the separation estimate for two layers and give squared error $\widetilde O(V_N N^{-3})$ as there.

It remains to estimate the uniform average over the saturated patterns when
$$
 R<D\le N^3,\qquad N^{-12}\le q\le(1+\log_2 N)^2/N .
$$
Write $A$ for the active columns of $M_1$. On those patterns the normalized layers are
$$
 f(s)=\operatorname{clip}_{[0,1]}(s/(q\sqrt N)),\qquad
 h(t)=f(A t),\qquad b(t)=f(M_2 h(t)),\qquad t\in\{\pm1\}^J.
$$
We construct $\widetilde h$ independently of $M_2$ and the readout, with
$$
 \mathbb E_{M_1,\text{coins},t}
               \frac{\|h(t)-\widetilde h(t)\|^2}{N}
                  \le\widetilde O(N^{-.3484})                    \tag{1}
$$
conditional on the selectors. The circuit computes both $\widetilde h$ and $M_2\widetilde h$ at cost $\widetilde O(N^4)$.

### Sampling the first layer

Split the signs into $m=\lceil 2.4\log_2 N\rceil$ prefix bits and $J-m$ suffix bits. Denote their numbers of assignments by $P=2^m$ and $Q=D/P\le N^{.6}$, respectively. Each row will use $L=\lceil N^{1.774}\rceil$ independent samples.

Put $B=(1+\log_2 N)^3$ and extend $f$ from $[-B,B]$ to a $4B$-periodic continuous function, tapering linearly from one to zero on $[B,2B]$ and using zero on $[-2B,-B]$. As in [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Orders three and higher|Orders three and higher]], except on probability $\nu=O_C(N^{-C})$ for every fixed $C$, every margin belongs to $[-B,B]$. Take the Fejér sum of order $2^l-1$ with $l=\lceil 80\log_2 N\rceil$. Its uniform error for the periodic function is at most
$$
        O\big((1+B/(q\sqrt N))\,l\,2^{-l}\big)=O(N^{-60}).
$$
Its coefficients $c_r$ satisfy $|c_r|\le C/(1+|r|)$ by bounded variation. They are explicit integrals of the constant and linear pieces against an exponential, hence evaluable individually with $\operatorname{poly}(1+\log N)$ work to the precision below.

To take one sample in row $j$, choose a frequency $r$ with law $\pi_r$ by taking a uniform band from $0,\ldots,l$. Band zero consists of zero, and band $a>0$ is uniform on the $2^a$ integers with $2^{a-1}\le |r|<2^a$. Thus $|c_r/\pi_r|=O(1+l)$. Put $\omega=\pi r/(2B)$. For each bit $s=\pm1$,
$$
       e^{i\omega A_{j\ell}s}
                =\cos(\omega A_{j\ell})+i s\sin(\omega A_{j\ell}).
$$
The map $(x,y)\mapsto(s\mapsto x+i s y)$ is an isometry from complex Euclidean norm to root mean square on a uniform sign. On the prefix, apply [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Sampling by rotation|Sampling by rotation]] to the real unit factors
$(\cos(\omega A_{j\ell}),\sin(\omega A_{j\ell}))$. Use the isometry on its result $Y$ to obtain a random function of the prefix. Multiply by $c_r/\pi_r$ and by the exact exponential on the suffix. Finally take the real part. Each sample has expectation equal to the Fejér sum on this row and expected squared root-mean-square norm at most
$$
                 O((1+l)^2)\,2^{.594m}.
$$
The suffix exponential has unit modulus. Let $\widetilde h_j$ be the sample mean. Independence gives its expected mean squared error from the Fejér sum at most
$$
       \widetilde O(2^{.594m}/L)
               =\widetilde O(N^{.594\cdot2.4-1.774})
               =\widetilde O(N^{-.3484}).
$$
This proves (1) up to an overflow check and the negligible margin exception. On the latter, the Fejér sum remains bounded by one.

### From samples to matrix products

Each sample uses at most $P$ coefficient records and the expected number is at most one. Conditional on the selectors and first matrix these record counts are independent. For a deterministic cap of $2NL$ on the total, the probability of overflow is $\exp(-\Omega(NL/P))=\nu$ by the bounded-variable Chernoff bound, using $NL/P=\Omega(N^{.374})$. Use zero as the preliminary approximation on overflow. This preserves (1).

There are only $\operatorname{poly}(m)$ possible product bases. Each record specifies a basis, a prefix coefficient label in that basis, a row $j$, a frequency and a scalar incorporating the sample weight. It contributes the scalar times the indicated exponential on the suffix. Within a basis, group by prefix label and split each list into panels of at most $\lceil N^{.374}\rceil$ records. The number of panels across all bases is at most
$$
       \operatorname{poly}(m)\,P+O(NL/N^{.374})
                         =\widetilde O(N^{2.4}).
$$
In a panel, multiply the corresponding columns of $M_2$ by the array of the suffix functions of its records, repeated row labels allowed. Use zero padding and [[UNEQUAL_RECTANGULAR_PRODUCTS|the unequal rectangular product lemma]] for each such product. Its outer exponents are $1,.6$ and $.374<.6/1.6=.375$, so its printed size and running cost are $\widetilde O(N^{1.6})$. That lemma gives the strict output-size region of the [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular exponent theorem]] with polylogarithmic overhead. Complex products use the corresponding real products.

Sum panel results by prefix label. For each basis, convert to values on prefix assignments by $m$ layers of two-dimensional maps composed with the isometry above. Sum the contributions of the bases and take real parts. This gives $M_2\widetilde h$. For $\widetilde h$ itself, directly sum the suffix arrays by basis, label and row, followed by the same conversion. Total cost is $\widetilde O(N^4)$, including computation of the true first layer on all patterns for error norms.

All list operations admit the printing convention of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. In particular we generate $NL$ descriptions first. Prefix sums of the counts check overflow and assign consecutive ranges to the records of the surviving descriptions. Sorting and scans associate each record slot to its sample and local offset, so the full $P$ slots per sample never have to be allocated. The local offset specifies a binary assignment on the two-coordinate factors. Each slot needs only polylogarithmic work for its prefix coefficient. Repeat labels, addressed column reads, panel formation and sums can all be handled by sorting at the indicated total sizes.

### Screening

Write $G=(w_0,w)$ and use the normalized readout and term of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Orders three and higher|Orders three and higher]],
$$
 z_t=w_0+\langle w,\mathbf1+b(t)\rangle/\sqrt N,\qquad
 T_2(t)=q^{2p}(\lambda_t q^2-z_t^2)_+,\quad 2\le\lambda_t\le5 .
$$
Define $\widetilde z_t$ by using $\widetilde h$ instead of $h$ in the second layer and set
$$
 \varepsilon_t=\|h(t)-\widetilde h(t)\|/\sqrt N,\qquad
 r_t=(1+\log_2 N)^4(\sqrt{\varepsilon_t}+N^{-1/2}).
$$
By (1), $\mathbb E r_t\le\widetilde O(N^{-.0871})$ for uniform $t$. List the candidates with $|\widetilde z_t|\le r_t$.

The Gaussian angle and readout argument of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Orders three and higher|Orders three and higher]] applies conditional on the sampled preliminary approximation. Indeed the second matrix and readout are still fresh independent Gaussians, so outside probability $\nu$, every active term is listed and every listed pattern satisfies $|z_t|\le2r_t$. For a nonempty list, draw $R$ uniform candidates independently with replacement, compute their exact terms by batching, and multiply the average by the fraction of patterns listed. Return zero for an empty list. The same pair-density variance bound gives, conditional on the selectors, squared error at most
$$
 \widetilde O\left(\frac{q^{4p+5}}{R}
                 (D^{-1}+N^{-.0871})\right)+\nu.
$$
Here $D>R$ and $2.914+.0871>3$. Averaging over selectors, restoring the saturation probability and combining the other branches gives $\widetilde O(V_N N^{-3})$ as $V_N\asymp N^{-(4p+5)}$.

### Precision

Couple rounded and real Gaussians as in Theorem 24, and use the bit implementation of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Sampling by rotation|Sampling by rotation]]. All elementary evaluations in the new branch have polynomially bounded magnitudes, including the frequencies, inverse powers of $q$, and coefficients in the product bases. Trigonometric functions of polynomial arguments use ordinary argument reduction with guard bits. The Fourier coefficients can be evaluated by integrating the three linear pieces with the constant mode handled separately. A common polynomial number of bits in $1+\log N$ suffices for error $2^{-\Omega(b)}$ at each elementary and panel calculation. The $m$ transform layers amplify errors by at most a polynomial, since every basis factor and inverse is from a fixed bounded list.

For (1), use the seed and representative choices computed on the rounded first-layer parameters, coupling the draws to their exact probabilities with those choices. The construction works for any choices meeting the bounds with the available slack. The small errors in the input margins and $q$ change the values of $f$ by $\nu$ on the retained selectors, so comparison to the real $h$ still gives (1). This construction uses no readout or second-matrix entries. Overflow and comparison tests may be coupled with the real calculation except for the final candidate tests, where the lower bound $r_t\ge N^{-1/2}$ and the slack in the readout estimate imply both required inclusions without list stability. The same argument for dyadic uniform candidate draws and for the remaining branches as in [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Orders three and higher|Orders three and higher]] applies.

The total size and printing time are $\widetilde O(N^4)$. Use the estimator threshold and small-width convention of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO#Orders three and higher|Orders three and higher]] to obtain the stated order.

## Order-one budget

Use the sign-pattern reduction above with $k=1$, $p=5$, $D=2^J$ and $R=\lceil N^{1.866}\rceil$. By Theorem 25, $1.866<1+\sqrt3/2$ lets us evaluate $R$ arbitrary patterns in $\widetilde O(N^3)$ edges and printing steps. The selector cutoffs, model term, partial windows and unsaturated contribution cost at most $\widetilde O(V_N N^{-2})$ in squared error. Enumerate the saturated patterns when $D\le R$.

For full windows with $D>N^{1.90}$ apply the Hermite estimate of Theorem 24(c) to both layers as in “Orders three and higher”. Truncate at degree $\lceil\sqrt J(1+\log_2 N)^2\rceil$. Pairs without an opposite saturated coordinate have probability $O(D^{-1})$. All other pairs have correlation at most $1-c/\sqrt J$ outside negligible probability by the two-layer separation estimate. Thus the omitted part of the mean has squared norm over the readout, averaged over the matrices, at most $O(q^{4p+5}/D)+\nu$, with $\nu$ negligible. The retained part estimated with $N$ passes has variance $\widetilde O(q^{4p+6}/N)$. Use $\mathbb E q^a=O_a(N^{-a})$ for fixed $a>0$ and $V_N\asymp N^{-(4p+5)}$.

For $R<D\le N^{1.90}$ change the parameters in “Order two”. Take $u=1.20$, $z=.70$, $x=.66$ and $\ell=u+x-1=.86$. Use $a=\lceil u\log_2 N\rceil$ prefix bits, so $P=2^a$ and $Q=D/P\le N^z$. For each first-layer row take $L=\lceil N^\ell\rceil$ frequency and rotation samples. “Sampling by rotation” and the same overflow cap $2NL$ give
$$
 \mathbb E_{M_1,\mathrm{coins},t}\varepsilon_t^2
 \le\widetilde O(2^{.594a}/L)=\widetilde O(N^{-.1472}),
 \qquad \varepsilon_t=\|h(t)-\widetilde h(t)\|/\sqrt N,
$$
since $NL/P=\Omega(N^x)$ and the retained selectors have $q\ge N^{-11}$. Panels of at most $\lceil N^x\rceil$ records give $\widetilde O(P+NL/N^x)=\widetilde O(N^u)$ products of shape $(1,x,z)$. As $z/(1+z)<x<z$, the [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular exponent theorem]] gives combined exponent
$$
 u+1+z+\frac{((1+z)x-z)^2}{4xz}<2.997.
$$
The fixed rational block construction of Theorem 25 absorbs logarithmic overhead in this slack. The other operations of “Order two”, including basis changes and computing the actual first layer, cost $\widetilde O(NPQ+NLQ)=\widetilde O(N^3)$.

The preliminary approximation is independent of $M_2$ and the readout given the selectors. Jensen's inequality gives mean screening radius $\widetilde O(N^{-.1472/4})$. Sample $R$ candidates with replacement as in “Orders three and higher”. Its pair-density bound gives conditional squared error
$$
 \widetilde O\!\left(\frac{q^{4p+5}}R(D^{-1}+N^{-.0368})\right)+\nu.
$$
Since $1.866+.0368>1.90$, averaging over selectors and combining the branches proves the bound. The precision and printing arguments of Lemmas 8 and 9 apply unchanged, including sampling at small widths. $\square$

# RELATION TO MOTIVATION

[[MECHANISTIC_TO_ORDER_K|Order $k$]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. $A_{{\rm win},d}$ with $d\ge2$ is the candidate obstruction in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]]: about $\frac2\pi(Nq)|T|\ln N$ of its windows are active, and enumerating them needs a dense product per pattern. For $d=2$ this theorem removes the obstruction from order two on, so $A_{{\rm win},2}$ has starting order $k_A\le2$ in Conjecture 3. Order one for $A_{{\rm win},2}$ and the architectures with $d\ge3$ remain open.

The estimator uses the matrix multiplication exponent through [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent theorem]]. By Theorem 24(b), forward-pass forms with polynomially bounded coefficients on $A_{{\rm win},d}$ need about $N^{k+1}$ passes for order $k$, so on $A_{{\rm win},2}$ estimators separate from forward-pass forms at every order $k\ge2$.

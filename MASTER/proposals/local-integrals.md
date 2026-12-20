# Computing the local integrals

[Master](../../MASTER.md) · **Proposed proof**

The Gaussian likelihood reduces coefficient computation to integrals at individual sites. The last two arguments treat the exponential tilt.

1. [A marked expansion with singular nuisance covariance](#partial-smoothing)
2. [Half-budget estimation after Gaussian observations and finite-rank updates](#conditioned-half-budget)
3. [A marked expansion with large likelihoods and small exceptional sets of sites](#tilted-site-expansion)
4. [Range of the tilted expansion](#tilted-range)

Section and equation numbers are local to each argument.

<a id="partial-smoothing"></a>

## A marked expansion with singular nuisance covariance

This generalizes the analytic part of [marked site sums](../theorems/MARKED_SITE_SUMS.md). It needs neither a nonsingular joint covariance for the empirical fields nor an assumption of piecewise polynomial branches for the probability estimate. Only the coordinates on which the test is rough need to have a well-spread law. All assertions are conditional on fixed public data.

### Estimate

Let $n=N$, $\varepsilon=n^{-1/2}$, $L=1+\log n$. Tildes allow fixed powers of $L$. Dimensions and counts are fixed. At site $i$, let $z_i$ be independent standard Gaussian vectors, $P_i$ their expectations, $g_i=g_i(z_i)$ centered $d$-vectors, and let a fixed list of possible marks $u_{ij}(z_i)$ be given. Growth of these functions and the Lipschitz bounds for the $g_i$ on balls of radius $R$ are bounded by $L^B(1+R)^B$ for fixed $B$ up to fixed constants. Set
$$
  X=\varepsilon\sum_i g_i,\qquad \Sigma=n^{-1}\sum_i P_i g_i g_i^\top .
$$
Let $M$ have $r$ rows, with $\|M\|=\widetilde O(1)$, and let $M\Sigma M^\top$ have least eigenvalue at least $L^{-B}$ times a positive constant. Allow $r=0$. The remaining eigenvalues of $\Sigma$ need no lower bound. Write $U$ for a product of boundedly many marks with specified site indices, possibly repeated.

Let $T(x)=W(x)H(Mx)$, where $W$ is smooth, supported in a polylogarithmic ball, and for every fixed multi-index $\alpha$
$$
              \|\partial^\alpha W\|_\infty
                   \le n^B O_\alpha(L^{B_\alpha}).
$$
The exponent $B$ is independent of $\alpha$. Assume $H$ is compactly supported in a polylogarithmic ball, with supremum and Lipschitz constant at most $n^B$. Bounds may be enlarged to use a common $B$.

Define the cumulant polynomials $C_j(t)$ of one formal vector argument as the coefficients of $\varepsilon^j$ in
$$
 \exp\left(\sum_{\ell\ge3}\frac{\varepsilon^{\ell-2}}{\ell!}
                   n^{-1}\sum_i\kappa_{\ell,i}(t^\top g_i)\right)
 \ \sum_{\pi}\ \prod_{D\in\pi}
      {\bf1}_{\text{all site indices in }D\text{ equal}}\,
              \kappa^{(\varepsilon t)}_{i_D}
                            ((u_a)_{a\in D}).                        \tag{1}
$$
The sum ranges over partitions of the mark positions. The tilted cumulant in each block uses the formal expectation $P_i(\cdot\exp(\varepsilon t^\top g_i))/P_i\exp(\varepsilon t^\top g_i)$. The series need only be formal. In particular $C_0=P U$ under the independent site law. Each singleton whose mark has mean zero requires its own positive power of $\varepsilon$. Each coefficient is a polynomial of bounded degree with polylogarithmically bounded coefficients for fixed order.

For $Y\sim N(0,\Sigma)$, including singular laws, define
$$
          \mathcal L_T(p)=p(\partial_a)\,
                    \mathbb E T(Y+a)\big|_{a=0}.
$$
For every fixed $q$ and all sufficiently large fixed integers $J$,
$$
       \mathbb E[U T(X)]
       =\sum_{j=0}^J\varepsilon^j\mathcal L_T(C_j)+O(n^{-q}).         \tag{2}
$$
The error is uniform under the indicated bounds. Only the order range corresponding to a specific $q$ is asserted. We will prove separate bounds on $\mathcal L_T$ for the applications.

### Proof of the decay estimate

For a scalar linear combination
$$
     f_i=(M^\top\theta+\beta)^\top g_i,\qquad
                 |\theta|=1,\quad |\beta|\le n^{-\eta}
$$
with fixed $\eta>0$, the average of the site variances is bounded below by an inverse power of $L$, by the assumed covariance and triangle inequality. The maximum of the variances is bounded by a power of $L$. Thus at least $n/L^{C}$ sites have variance at least $L^{-C}$, increasing $C$ and assuming large $n$. This holds separately for every choice of direction, which is sufficient for a pointwise bound uniform in the direction. Deleting any fixed number of sites is harmless.

On any such site two points in the box of radius $A\sqrt{\log L}$ have $f_i$ values separated by at least $L^{-C'}$. Indeed, the second moment of their difference for two independent draws is twice the variance, and the contribution outside this box is smaller than half that bound for large fixed $A$, by Gaussian tails and the growth bound. Join the points by coordinate segments. On at least one segment the endpoint difference is still inverse polylogarithmic. By the Lipschitz bound this remains true for all parallel segments with transverse parameter in a ball of inverse polylogarithmic radius. Their images contain a common interval of inverse polylogarithmic length. On the enlarged box Gaussian density has an inverse polylogarithmic lower bound. A continuous function of Lipschitz constant $D$ along a segment mapping onto an interval sends length measure to a measure dominating $D^{-1}$ times length on that interval. Indeed for any measurable subset of the interval apply the Lipschitz outer-measure inequality to its preimage. Integrating over the transverse ball shows that the site distribution dominates inverse polylogarithmic mass times a uniform law on the interval. This argument also works for one-dimensional sites.

Since $1-|\sin x/x|\ge c\min(x^2,1)$, at each of these sites
$$
        |P_i e^{i a f_i}|\le1-L^{-C''}\min(a^2,1)
$$
with a uniform larger exponent. For the characteristic function $\chi_U(s,t)=\mathbb E[U e^{i(s^\top M X+t^\top X)}]$, taking the marked sites out of the product gives
$$
 |\chi_U(s,t)|\le \widetilde O(1)
          \exp\{-L^{-C'''}\min(|s|^2,n)\},\qquad
                      |t|\le n^{-\eta}|s|,\quad s\ne 0.             \tag{3}
$$
The marked-site factors are controlled by their absolute moments. This proves the required decay independently of near-dependencies among the other coordinates.

### Proof of (2)

Put $\Gamma=M\Sigma M^\top$ and $D=\Sigma M^\top\Gamma^{-1}$ (empty if $r=0$). Then $Y=DZ+Y_0$ for $Z=MY\sim N(0,\Gamma)$ independent of $Y_0$, with $MY_0=0$. Change variables in $Z$ to obtain
$$
 \mathbb E T(Y+a)
 =\int H(z)\phi_\Gamma(z-Ma)\,
               \mathbb E W(Dz+Y_0+(I-DM)a)\,dz .                    \tag{4}
$$
This is smooth in $a$. Its derivatives at zero are expectations of $H(MY)$ times derivatives of $W(Y)$ and polynomials in $MY$ with coefficients bounded by powers of $L$. More precisely the derivatives on the density give its usual Hermite factors, including the columns of $M$ and $\Gamma^{-1}$. No inverse of the rest of $\Sigma$ occurs. Replacing $H$ by a uniformly $\delta$-close bounded function costs at most $\widetilde O_\alpha(n^B\delta)$ per fixed derivative at zero by (4).

First convolve $H$ with the Gaussian of covariance $n^{-2D_0}I$ with $D_0$ fixed much larger than $2B+q+1$. The uniform change is $O(n^{B-D_0})$, sufficient on both sides by (4) and the moment bound. The case of no rough coordinates simply omits this step. Take the Fourier convention $\widehat H(s)=\int H(z)e^{-is^\top z}dz$. The Fourier transforms of $W$ and the smoothed $H$ are bounded by $\widetilde O(n^B)$ times respectively $O_m((1+|t|)^{-m})$ for each fixed $m$, and $\exp(-n^{-2D_0}|s|^2/2)$. All following Fourier integrals therefore converge absolutely, including after fixed polynomial multipliers.

Take $\eta=1/100$. At $|t|\le n^\eta$, $|s|\le n^{2\eta}$, write $\xi=M^\top s+t$. We claim that for any fixed $A$ the approximation
$$
 \chi_U(s,t)=e^{-\xi^\top\Sigma\xi/2}
               \sum_{j=0}^J \varepsilon^j C_j(i\xi)+O(n^{-A})        \tag{5}
$$
holds uniformly for sufficiently large fixed $J$. In fact $|\xi|\le\widetilde O(n^{2\eta})$. The site characteristic functions are uniformly close to one. Expand their logarithms in the real scalar frequency scaling the fixed direction. At order $\ell$ each term before summation is bounded by a fixed constant times $L^{O_\ell(1)}(\varepsilon|\xi|)^\ell$ by the fixed moment bounds and the lower bound on the moduli near zero. Taylor remainders satisfy the next-order estimate by the same derivative argument, also on sites with a fixed product of marks in the numerator of a ratio. The linear terms in the unmarked logarithm vanish. After summation the quadratic term gives the exponential displayed in (5), and each $\varepsilon^j$ term for $j\ge1$ is at most $\widetilde O_j(n^{-j(1/2-6\eta)})$, since $j+2\le3j$. Products of such terms have the bound with the orders added. The total correction in the exponent tends to zero, so the exponential remainder after $J$ powers also has this bound at $J+1$. The factors on marked sites result from dividing their joint marked characteristic function by the unmarked one. The moment-cumulant formula applied under the tilted product measure gives (1), as its logarithm has no mixed cumulants between different sites. These corrections of positive order obey the same estimates. This proves (5) without an exponential moment hypothesis.

Integrate against the transforms above, with factors $(2\pi)^{-r-d}$. Choose $A$ larger than $q+2B+rD_0+2$ and then $J$ as required for (5). Outside $|t|\le n^\eta$ the actual and approximating integrals are negligible to the required order by choosing $m$ sufficiently large, after allowing polynomial growth in $s,t$ from (5) and integrating the smoothing factor. Inside this $t$ range and outside $|s|\le n^{2\eta}$ use (3). For the approximant there, $\xi^\top\Sigma\xi\ge L^{-C}|s|^2$ for large $n$ by the same variance argument. Both tails beat every polynomial, including the smoothing volume and all coefficient bounds. The integral on the inner region has error $O(n^{-q})$. Fourier inversion of each polynomial multiplier is exactly (4) differentiated as indicated in (2), by inserting $e^{i\xi^\top a}$ in the Gaussian integral before differentiation. Remove the smoothing using (4). This proves (2). $\square$

The lemma permits a narrow density or a Lipschitz clamp in $H$ with polynomially growing constants. The apparent variation cost of such tests need not occur in the coefficient estimates. Formula (4) leaves the test intact and differentiates only the ambient smooth likelihood and a regular marginal Gaussian.

<a id="conditioned-half-budget"></a>

## Half-budget estimation after Gaussian observations and finite-rank updates

### Statement

Put $n=N$, $\epsilon=n^{-1/2}$, $L=1+\log n$, $[D,E]=D^\top E/n$, $\langle D,E\rangle_0=n^{-1}\sum_i P_i D_i E_i$ for real scalar site fields (and entrywise for lists). Here $P_i$ means integration in independent standard Gaussian site variables. Write $\widetilde O$ for bounds allowing fixed powers of $L$ and $\nu$ for $O_q(n^{-q})$ for every fixed $q$. The dimensions below may depend on the program. All quantitative bounds in a hypothesis are uniform over good public data, with fixed constants, for sufficiently large $n$.

Here is an analytic criterion for a conditioned model. It uses private inputs as in [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md), with a different coefficient algorithm. A proof of the Hermite cutoff is available from [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md), so only a **single** transcript has to be expanded. The rough part of its test consists of the exact transpose constraints and the readout. There is no joint rank condition on nuisance scores.

**Conditioned operators.** Given public data $C$, each model square operator in a prescribed orientation is
$$
       W=K+\epsilon Q_{V_0}G Q_{U_0},\qquad
       K=\sum_{\alpha=1}^{a} B_\alpha A_\alpha^\top/n .               \tag{1}
$$
Here $Q_D=I-\Pi_D$ projects off the columns, $U_0,V_0$ have empirical Gram identity, and the displayed vectors are public, with all list lengths bounded. Each matrix name uses a separate iid standard normal table $G$ independent of $C$. The opposite orientation transposes (1), exchanging the frames and the two lists of factors. Fresh square operators have empty frames, $K=0$ and independent fresh tables. Work with a fixed schedule with either orientation allowed. Initial fresh site variables are independent standard normals at the $n$ sites. All fresh draws and residual tables are independent given $C$.

**Private program.** Use a fixed list of private square queries in addition to already supplied public quantities. The input $h$ of each is a site field in the initial fresh variables and preceding response variables. Write the answer as $r+y$, where at the reference law
$$
          r=\sum_{l\perp j} h_l m_{jl},\qquad
          m_{jl}=\langle h_j,y_l\rangle_0 .                          \tag{2}
$$
Here $j$ is the query and $l\perp j$ denotes earlier private calls to the same matrix in the opposite orientation. Each $y$ is a new independent standard normal field in the reference law. In the actual program $y$ denotes the true answer minus $r$. The formulas using these actual variables must compute the target. Input fields for the same matrix and orientation are orthonormal under $\langle\, ,\,\rangle_0$. At model queries $P_i h_i=0$ at **each site**. At fresh queries no such assumption is imposed. Thus $r$ for model queries is centered sitewise too. Identity (2) has fixed public coefficients for each $C,n$. The final scalar is
$$
  S=s_C+\rho T,\quad T=\epsilon\sum_i(o_i-P_i o_i),\quad
     \rho\in\{\epsilon,1\},\quad
  F=\psi(T)=\frac{\operatorname{cl}(s_C+\rho T)-\operatorname{cl}(s_C)}{\rho},
                                                                    \tag{3}
$$
where $o$ is a site field and $\operatorname{cl}$ clips to $[0,2]$. In a mean $s_C=n^{-1}\sum_iP_i o_i$ and $\rho=\epsilon$, in a row readout $s_C=\epsilon\sum_iP_i o_i$ and $\rho=1$. The conditional mean to recover is $\operatorname{cl}(s_C)+\rho f_C(G)$ with $f_C=\mathbb E[F\mid C,G]$. We allow conditioning on a history richer than the actual weight bits, with transfer specified below.

**Size assumptions.** Require that all entries of the vectors in (1) and all site formulas for $h,o$ have polynomial growth and polynomial Lipschitz bounds on balls in the private arguments, with the constants bounded by a common site envelope $D_i\ge1$. Allow $\max_i D_i=\widetilde O(1)$ and $n^{-1}\sum_i D_i^p=O_p(1)$ for all sufficiently large fixed powers needed for the concentration induction (7) below. An alternative sufficient hypothesis is bounded public factor empirical norms, bounded variances of the score list, polylogarithmic envelopes and all conclusions of the concentration induction through (7), including its estimates for every bracket and for the reference fields. The number of moments in these assumptions can be fixed independently of the requested precision. Require polynomial magnitude and Lipschitz constants on polynomial boxes for the actual program as a function of the raw Gaussians. This follows for the fixed formulas above with polynomial public data. The good public event may be chosen with failure $O(n^{-q})$ for arbitrarily large fixed $q$.

**Readout assumption.** In the independent reference law form the covariance of $(u_j-w_j)_j$ and $T$, linear functions of the centered sums defined below. Assume that the Schur complement of the constraint block in this covariance is bounded below by an inverse polylogarithm. This is the residual variance of linear least-squares prediction of $T$ from the constraints. If $T$ is an exact linear combination of the constraints with known public coefficients, the output is public and can be handled separately. Small positive Schur complements require a separate estimate.

**Conclusion.** For any integer $k\ge0$ there is an approximation to the conditional mean with mean squared error $\widetilde O(\rho^2 n^{-k-1})$ using $\widetilde O(n^{2+\lceil k/2\rceil})$ work, given (1) and the realized residuals. The degree-zero calculation and site coefficient tables alone take $\widetilde O(n)$ after public preparation, assuming the local computations below. The positive-degree part has the form and the cancellation and degree-one bounds of [random wide networks are mechanistic at every order](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md). In particular the result implies the budget of that theorem for dense [order](../definitions/MECHANISTIC_TO_ORDER_K.md) claims with $V_N\gtrsim\rho^2/\operatorname{polylog}(n)$ and the transfer, advice and computation hypotheses specified at the end.

The proof needs no assumption about how close training is to initialization. In particular $K$ can act on the complements of the observed spaces.

### Conditional Gaussian step and linear constraints

For each private query orient its matrix forward. Append the earlier private inputs on the same and opposite sides to $U_0,V_0$ respectively, obtaining $U,V$. Write $Y,Z$ for the corresponding full earlier answers of the **random part** $W-K$ in those orientations, including zero columns for the frames. At the current input $h$ put
$$
 \begin{split}
    \Lambda&=[V,V],\quad a=[U,U]^{-1}[U,h],\quad
    h^\circ=h-Ua,\qquad v=[h^\circ,h^\circ],\\
    w&=\epsilon^{-1}([Z,h]+[V,Kh]-[V,r]),\qquad
    u=\epsilon V^\top y,\\
    b&=Q_V(Ya+Kh),\qquad d=\epsilon V\Lambda^{-1}w+b .              \tag{4}
 \end{split}
$$
Empty lists are omitted. Orthogonal Gaussian conditioning as in [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md) gives
$$
                y=d+\sqrt v\, Q_V \xi,\qquad u=w,                   \tag{5}
$$
where $\xi$ is iid standard normal independent of the past. Indeed the random part has prescribed value on $U$ and its transpose on $V$, and independent residual $\epsilon Q_V G' Q_U$. Use $[Z,U]=[V,Y]$ and $r\in\operatorname{span}V$. Each query is chosen from the past. Conditioning successively gives this description also with reused and transposed matrices. Work near the full rank reference Grams, using true spans elsewhere.

Write
$$
            X(g)=\epsilon\sum_i(g_i-P_i g_i),\qquad
            [g,f]=\langle g,f\rangle_0+\epsilon X(g f) .            \tag{6}
$$
For an opposite private input $h_l$, the corresponding component of $w$ is
$$
        \epsilon^{-1}([r_l+y_l,h]-[h_l,r]).
$$
Indeed the $K$ terms cancel by transposition. Its reference numerator is zero by (2) and orthogonality of $h$ to the earlier same-orientation inputs in $r_l$. For the frame $V_0$ the corresponding vector is
$$
    \epsilon^{-1}\left(\sum_\alpha[V_0,B_\alpha][A_\alpha,h]-[V_0,r]\right).
$$
All brackets with $h,r$ have population value zero by sitewise centering. Thus $w$ is **exactly** a linear combination of earlier $X$-coordinates, with bounded coefficients. Also $u=X(Vy)$ exactly. These facts are the reason to keep the projection on one public frame separate from the deterministic operator.

Collect a fixed list $\mathcal X$ of centered sums sufficient to express $T$, all brackets and projections, and later inner products. In forming the list expand each column of $Y,Z$ into site columns with scalar bracket coefficients by $Y_l=r_l+y_l-Kh_l$, or its transpose version. Thus at the current step $b$ is a linear combination, with rational coefficients in earlier brackets, of fixed site columns $R$ available before $y$. Include in $R$ the columns of $V$, earlier full private answers in $Y$'s orientation and the $B_\alpha$. Include all products needed for the Gram matrices and all projected norms, adding $X(yR)$ and $\zeta=X((y^2-1)/\sqrt2)$ at each new $y$. Extra fixed linear combinations or repeated sums cause no problem. The size assumptions apply to these fields. At reference brackets, $[U,U]=[V,V]=I$, $[U,h]=0$, $v=1$. For a fresh query these identities follow from the private input orthonormality alone.

### Concentration and tail in the residual matrices

For any fixed accuracy exponent $q$, condition on good public data. With probability $1-O(n^{-q})$ all independent normal innovations have maximum $O_q(\sqrt L)$, and $\mathcal X=O_q(\sqrt L)$ under the actual as well as the independent reference law. To prove this, truncate the independent site variables at a sufficiently large multiple of $\sqrt L$. The growth and envelope bounds give errors below any fixed inverse power, and bounded variances of the normalized sums give the estimate by Bernstein's inequality. Include also the scores $X(V\xi)$ for the projection of each independent innovation on the actual previous columns. More precisely, coefficients of this projection conditional on those columns are Gaussian with covariance $\Lambda^{-1}/n$.

Here is the propagation argument with constants. One can assume the empirical moments of $D_i$ needed for products of a fixed number of site envelopes are bounded, as specified in the size assumption. Alternatively only bounded second moments of the scores and bounded empirical norms of the factors are needed if the following propagation is verified separately. At each step the errors between previous $y_i$ and their independent innovations are bounded by
$$
                C_q\epsilon\sqrt L\, (D_i+1+\|\Xi_i\|)^{C} ,         \tag{7}
$$
where $\Xi_i$ collects the independent draws at site $i$. Tame growth and Lipschitz bounds transfer this to each fixed site product, increasing $C$. Averages of the indicated powers are bounded by constants with the required failure probabilities, by the empirical envelope moments, Gaussian truncation and bounded-variable concentration. Thus the earlier brackets deviate by $O_q(\epsilon\sqrt L)$. Formula (4) gives stable inverses, $a=O_q(\epsilon\sqrt L)$, $v=1+O_q(\epsilon\sqrt L)$, $w=O_q(\sqrt L)$, and coefficients of $d$ of order $O_q(\epsilon\sqrt L)$ on the earlier columns. The projection coefficient bound in (5) proves (7) at the new step. This closes the induction with only finitely many envelope moments. Throughout the rest of the proof we use the version requiring these finitely many moments, or the explicit concentration and propagation conclusions just proved.

This also verifies the overlap hypothesis (2) of [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md). In a call to a residual matrix, query the unit vector $h^\circ/\sqrt{nv}$ of (4) on the full $G$ in the chosen orientation. Earlier same-side private unit directions span the private part of $U$ orthogonal to $U_0$. The response of the adaptive query lemma reveals the innovation on the complement of the previous opposite private input span, padded on that span. Apply $Q_V$ to this padded response, removing both the padding on the private directions and the part on $V_0$. This gives exactly $Q_V G h^\circ/\sqrt{nv}$ for (5). The earlier answers supply the prescribed mean. Thus the simulation uses only the allowed query information. Fresh operators may be simulated via independent innovations (5) as part of the seed. In rank failures one can orthogonally complete a dummy input to continue the fixed query schedule, or stop with a bounded fallback on detected ill-conditioning. By the above estimates this changes any required norm by arbitrarily little. For definiteness, after stopping use arbitrary unit directions orthogonal to all previous same-side query directions and ignore the corresponding answers. For large $n$ this is always possible.

In independent simulations at the same $C$, the reference inputs are independent from run to run. In each simulation the actual unit direction differs from $h_{\rm ref}/\sqrt n$ by $\widetilde O(\epsilon)$ in Euclidean norm by (4), (7) and the independent moment bounds. The reference overlap is $\widetilde O(\epsilon)$ except on arbitrarily small inverse powers, by sitewise centering, independence and truncation. Unit norms give the required moment estimates with $\gamma=1/2$. All failures can be made $O(n^{-q})$ for each fixed $q$ by adjusting the analysis thresholds. For applying the moment hypothesis at every fixed power simultaneously, stop at a fixed Gram threshold, for instance a least eigenvalue below $1/2$, and take good public data with fixed bounds and failure $\nu$, or apply the lemma conditionally on the good public set. On this conditional law all simulation bounds hold to arbitrary fixed powers with constants uniform in the good data.

Use the bounded clipped output, with the public constant in (3) subtracted and divided by 2. Polynomial Lipschitz control of the original program on Gaussian boxes yields negligible smoothing error to any prescribed inverse power by choosing $1-\rho_{\rm sm}=n^{-C_*}$ with sufficiently large fixed $C_*$. For a stopped simulation compare first to the original unstopped output in $L^2$ and use contraction of smoothing. Applying [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md) and allowing for the factor $2/\rho\le 2\sqrt n$ gives a fixed $D_*$ with
$$
            \mathbb E\|(I-P_{\le D_*}^G) f_C\|_{2,G}^2
                          =O(n^{-k-1})                               \tag{8}
$$
on the good public law. This step obtains no coefficient tables.

### One-run likelihood with dependent scores

We will compute the expectation of $F$ or $F^2$ times a bounded number of local marks and a fixed regular rational expression in the empirical brackets. Marks have the growth and Lipschitz bounds of our fields. Denominators have fixed positive lower bounds near the reference brackets, using a smooth cutoff to enforce this condition if needed. It suffices to handle $F$ and $F^2$ as the factors in (3) and polynomial coefficients on a window $\|\mathcal X\|\le 2K_*\sqrt L$. Choose a smooth cutoff equal to one on the half-radius window. Its omission outside the window costs arbitrarily little at sufficiently large $K_*$ by the concentration estimates, Cauchy–Schwarz and polynomial moments of the actual fields. Such moments on the full probability space follow by polynomial growth of the fixed original program with Gaussian inputs and fixed public coefficients. When only good public data are used all bounds are uniform.

Perturb (5) by adding $\epsilon V\Lambda^{-1}\delta\eta$, $\delta=n^{-D_0}$, for an independent standard normal $\eta$ of dimension $a_V$, the number of columns of $V$. Thus $u=w+\delta\eta$. Continue using (4) on the perturbed past, with the displayed *affine* formula for $w$. Use independent standard reference responses if any required Gram or $v$ leaves $[1/2,2]$ in spectrum. This is a well-defined process, and the fallback cannot intervene on the cutoff support. The perturbed version has polynomial bounds on fixed moments, by the safeguarded inverses and polynomial growth. Coupling to (5) on the ordinary concentration event with bounded innovations, all changes are $n^{O(1)}\delta$ by induction on the fixed schedule using the Lipschitz bounds, since previous Grams stay well inside the guards. Choosing the exceptional probability first and then $D_0$ sufficiently large gives any required inverse-power accuracy.

Under the independent reference measure, conditionally on the past $u$ has covariance $\Lambda$. Its orthogonal complement in $y$ is independent of $u$. The perturbed process has mean $b$ and covariance $vI$ on that complement. At this query the likelihood ratio is therefore
$$
 \frac{\phi_{\delta^2 I}(u-w)}{\phi_\Lambda(u)}
 \exp\left(-\frac{n-a_V}{2}\log v+
 \frac{1-v^{-1}}2(n+\sqrt{2n}\,\zeta-u^\top\Lambda^{-1}u)
       +\frac{b^\top y-\|b\|^2/2}{v}\right).                         \tag{9}
$$
Omit the ratio for empty $V$. This extends (12) in [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md) to (1) because the deterministic operator enters the orthogonal mean in (4) and preserves the linear constraints. One need not impose previous constraints to define the density recursion on a perturbed history.

In all these formulas use raw score coordinates $x$ corresponding to $\mathcal X$ and their covariance $\Sigma$ in the independent law. Do not remove any linear dependencies. Put $M x=((u-w)_j,T)$, omitting $T$ for tests without the readout. The constraint coordinates have uniformly bounded covariance and a uniform positive lower bound. Indeed each $u_j$ has identity covariance by $\langle V,V\rangle_0=I$ and is orthogonal to all earlier scores because $y_j$ is new. Restriction of the linear forms $u_j-w_j$ to the orthonormal list of all $u_l$ is block unit lower triangular with bounded entries. This has bounded inverse in fixed dimension. The readout assumption and the Schur complement formula now give an inverse polylogarithmic lower bound for $M\Sigma M^\top$.

Use [partial smoothing](local-integrals.md#partial-smoothing) with $H$ the product of narrow normal densities on the constraints and the unchanged factor $\psi(T)$ or $\psi(T)^2$, cut off in a slightly larger box than the image of the score cutoff. The smooth $W$ contains the original cutoff, the rational factors and the product of (9) with every numerator density removed. On the window the logarithm of this latter product is $O(L)$ as a function of the raw scores. This uses the cancellation of the $n(v-1)$ terms, the bound on $u,\zeta$, coefficients of $b$ of order $O(\epsilon\sqrt L)$ and $R^\top y=\epsilon^{-1} X(Ry)$ for each earlier column. Each fixed derivative of this logarithm is polylogarithmic there. In differentiating off the linear support of $\mathcal X$, always use (4) with the explicit affine $w$, the product bracket coordinates and the formulas $X(Ry)$, rather than defining a function only on the support. All inverses remain uniformly regular throughout the full window. Taylor expansion about $\epsilon=0$ of these rational and logarithmic expressions gives the derivative bounds directly since the apparent negative powers cancel identically in those coordinates. Extend the smooth factor by zero across its compact cutoff. Thus its derivatives have the common polynomial exponent required in [partial smoothing](local-integrals.md#partial-smoothing). Apply that lemma to arbitrarily high accuracy.

Each resulting differentiated Gaussian integral is given by (4) of [partial smoothing](local-integrals.md#partial-smoothing). It involves $\psi$ unchanged. The derivatives hitting $W$ simply multiply the likelihood by smooth functions of the scores and may differentiate the cutoff or the other regular factors. Those hitting the density give polynomials in the constraints and readout involving only the inverse of $M\Sigma M^\top$. These representations also hold when $M$ omits the readout. In these integrals we can replace the narrow densities by evaluation at zero constraints. To see this integrate in the marginal $z$ of (4) there. After removing the narrow densities, for each fixed derivative order the integrand is bounded and Lipschitz in the constraint variables by $n^{B_0}$ times a polylogarithm, supported on a polylogarithmic box for the readout. The bound holds after integration over $Y_0$ and follows from (4), the covariance bounds, the smooth cutoff and the preceding derivative bounds. The exponent $B_0$ is independent of $D_0$ and of the derivative order. The Gaussian mass outside the larger box is negligible for the narrow variables, and $O(\delta)$ times this Lipschitz bound times the readout-box length suffices on the box. Thus $D_0$ can be chosen first sufficiently large for both the perturbation and this replacement, and the accuracy and series length in [partial smoothing](local-integrals.md#partial-smoothing) afterwards. Equivalently the Gaussian expectation is now evaluated against $\prod_j\delta_0(u_j-w_j)$, in the sense of this marginal density. No singular ambient Gaussian is assigned a Lebesgue density.

### Removing the leading quadratic tilt without a small pivot

Denote by $X^*$ the centered Gaussian with covariance $\Sigma$. Every score name in this section denotes the corresponding linear form on $X^*$ unless an empirical realization is specified. For query $j$ write
$$
      v=1+\epsilon v_1+O(\epsilon^2\operatorname{poly}(L)),
       \quad v_1=X(h^2),\qquad
      b=\epsilon R_\perp\theta+O_{\rm coef}(\epsilon^2\operatorname{poly}(L)),
                                                                    \tag{10}
$$
where $R_\perp=R-V\langle V,R\rangle_0$. The linear vector $\theta$ of earlier scores puts $X(Uh)$ on the nonpublic earlier same-orientation answers $r_l+y_l$, and $X(A_\alpha h)$ on $B_\alpha$. Indeed $[U,h]$ starts at zero, and the difference between a random-part earlier answer and its full answer is $-Kh_l$ with coefficients of order $\epsilon$ at a model call. Projection on $V$ in the leading coefficient uses only population brackets. Define $\tau=X(yR_\perp)$ and $\Gamma=\langle R_\perp,R_\perp\rangle_0$. The score block $(u,\tau,\zeta)$ has covariance $\operatorname{diag}(I,\Gamma,1)$ and is orthogonal to the preceding scores, by independence of $y$ in the reference law. In particular $\Gamma$ need not be invertible. For duplicated coordinates always form $\tau$ by subtracting $\langle V,R\rangle_0^\top X(yV)$ from $X(yR)$, using the same raw entries as in $b^\top y$. More generally, if a linear combination of centered sums has zero variance, the corresponding centered field vanishes almost surely at every site by independence. Thus the unmarked and tilted marked polynomials in (1) of [partial smoothing](local-integrals.md#partial-smoothing) depend on dual arguments only along $\operatorname{range}\Sigma$. Their differential operators are tangent to this support. Smooth extensions agreeing there give identical final derivatives.

After removing the narrow numerator, (9) has leading factor
$$
 \phi_I(u)^{-1}
    \exp\left(\theta^\top\tau-\tfrac12\theta^\top\Gamma\theta+
                   v_1\zeta/\sqrt2-v_1^2/4\right).                  \tag{11}
$$
The variance terms follow from $-\tfrac n2(\log v-1+v^{-1})=-n(v-1)^2/4+O(n|v-1|^3)$. The ratio to (11) has through each fixed order $J$ a power series in $\epsilon$ with polynomial score coefficients and remainder $\widetilde O(\epsilon^{J+1})$ uniformly on the window. The same holds after any fixed number of derivatives of this ratio, by direct Taylor expansion of the bounded inverses, log and exponential, using two additional orders for $n=\epsilon^{-2}$. For $b^\top y$ use (10) and the products in the raw score list. These expansions are computed holding the site law and its $n$-dependent public constants fixed. They do not expand a training rate in powers of width.

Here is an exact identity for integrating against the product of (11) and the delta constraints. In chronological order start with $X^*$ and make the following updates to the **entire** current vector $x$, using covariances under the original centered law:
$$
 \begin{split}
 x\ \leftarrow\ x
     &+\operatorname{Cov}(X^*,u)\,(w(x)-u(x))\\
     &+\operatorname{Cov}(X^*,\tau)\,\theta(x)
             +\operatorname{Cov}(X^*,\zeta)\,v_1(x)/\sqrt2 .           \tag{12}
 \end{split}
$$
This linear transformation yields a Gaussian law of total mass one, with possibly singular covariance. The identity holds for all integrable tests of the updated vector. For verification realize all the scores in a finite-dimensional standard Gaussian space. The spaces spanned by the successive new blocks $(u,\tau,\zeta)$ are mutually orthogonal. Each is orthogonal to all earlier raw scores. Project the underlying standard normal onto these spaces and the remaining orthogonal complement. Eliminating $u$ sets it equal to $w$, a linear form of earlier variables, with Jacobian one for the triangular constraint and density exactly canceled by $\phi_I(u)^{-1}$. Conditional on the earlier variables, the two exponential factors in (11) translate the underlying standard normal by the coefficient vectors of $\theta^\top\tau$ and $v_1\zeta/\sqrt2$. Their images in the full score vector are precisely the last two shifts in (12), even if $\tau$ has dependencies. Integrating in reverse chronological order or using a triangular change of variables gives the stated joint law. This proof uses no inverse of $\Gamma$.

The updated vector has bounded variances by (12) and the fixed number of operations. The variance $\lambda_C^2$ of $T$ in this law is comparable by fixed factors to its Schur complement in the hypothesis. In the underlying standard space split variables into the constrained $u$ blocks and the free orthogonal complement. Solving the constraints expresses the former in terms of the latter by a linear map of bounded norm, since the triangular system has bounded inverse. Before applying (11), the Gaussian conditioned at zero constraints has free covariance $(I+D^\top D)^{-1}$ when the solved variables are $D$ times the free variables. This covariance is bounded above and below by positive constants. After (11), the transformation on free variables is triangular with identity diagonal, with bounded coefficients and bounded inverse, ordering the orthogonal remainder before all query blocks. Both laws restrict $T$ to the same linear form on the constrained subspace, proving the comparison. This gives a direct test using (12) for the readout condition.

Every differentiated integral after substitution is therefore the integral of the unchanged output test times a polynomial, up to the cutoff, Taylor remainders and terms with derivatives on the cutoff. All derivatives of (11) are polynomial multiples of (11). Gaussian tails in (12) make the removed part outside the half-radius and cutoff derivative terms smaller than any required inverse power by taking the original $K_*$ sufficiently large. This choice needs only the target accuracy and a bound on variances in (12), since fixed polynomial factors on these tails cost only powers of $L$ times the tail exponential. The relative remainders integrate to $\widetilde O(\epsilon^{J+1})$ because (12) has mass one and $|\psi(T)|\le |T|$. In particular every differentiated integral in [partial smoothing](local-integrals.md#partial-smoothing) after removing the narrow density is bounded by a polylogarithm for fixed derivative order. One can now discard all orders above the desired $J$, including higher auxiliary orders first used to apply that lemma, with error $\widetilde O(\epsilon^{J+1})$. This justifies truncation despite the original polynomial size of the narrow likelihood.

For each output polynomial integral use (12) to compute covariances. Conditional on $T$ the other coordinates have affine means and fixed Gaussian covariance using only division by $\lambda_C^2$. Compute moments by Gaussian pairings and integrate a polynomial times $\psi$ or $\psi^2$ in one dimension. The leading unmarked integral is exactly $\mathbb E\psi(\lambda_C Z)$ or $\mathbb E\psi(\lambda_C Z)^2$ for a standard normal $Z$. For marked calculations the leading answer is this value times the product-reference joint moment of the marks at their stated sites, times any extra rational factor at reference brackets. At **every order** each marked block in (1) of [partial smoothing](local-integrals.md#partial-smoothing) keeps just the equality of its own labels and a function of the data at its site. Different blocks impose no restriction. Each centered singleton costs an extra $\epsilon$. All the derivative and translation operations act on fixed-dimensional sums, preserving this rule.

### Reconstructing a polynomial of the residual matrix entries

Write $\alpha$ for an ordered list of $e$ entries of residual model tables, including names and repetitions. The degree-$e$ component of $f_C$ is
$$
     \frac1{e!}\sum_\alpha M_\alpha :G_\alpha:,\qquad
             M_\alpha=\mathbb E[F:G_\alpha:\mid C].                 \tag{13}
$$
By the Wick inner product a coefficient error $D_\alpha$ costs squared norm at most $\sum_\alpha |D_\alpha|^2/e!$. We follow [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion), §4, recording the points needed for trained operators.

The new observation of the full standard matrix $G$ at each model query reveals its remaining Gaussian projection on the unit input $h^\circ/\sqrt{nv}$ in the output complement of $V$. Thus its conditional mean increment and covariance decrement are
$$
 \Delta_{ij}=\epsilon(y-d)_i h^\circ_j/v,\qquad
 \Omega_{ij,i'j'}=\epsilon^2(\mathbf1_{i=i'}-(\Pi_V)_{ii'})
                                      h_j^\circ h_{j'}^\circ/v .    \tag{14}
$$
Swap ends at a transpose query. At a fresh query the corresponding increments on model tables vanish conditionally on the past. Differentiating the conditional generating function
$$
         \exp\sum_{\text{model calls}}
              \left(\langle t,\Delta\rangle-\tfrac12 t^\top\Omega t\right)
$$
gives (13) by allocating positions to calls, then into singletons and pairs there, and averaging these factors times $F$ over transcripts. On the excluded part of the transcript bound the original $F:G_\alpha:$ by Cauchy–Schwarz with fixed Wick moments and $|F|\le2\sqrt n$, for arbitrarily small inverse polynomial errors. The cutoff is measurable in the transcript.

After extracting $\epsilon^e$, (14) requires only local marks and regular bracket factors. In particular $\epsilon w$ is a bracket expression, $a$ starts at order $\epsilon$, and $d$ has coefficients starting at that order. Each projection $\Pi_V=\epsilon^2 V[V,V]^{-1}V^\top$ pays one extra $\epsilon$ for each endpoint, while its identity alternative in (14) joins two ends without a mark. Apply the one-run expansion to order $2D_*+k$. With $O(n^{2e})$ ordered lists, even ignoring the extracted $\epsilon^e$, the total squared error at each $e\le D_*$ is $\widetilde O(n^{-k-1})$. For degree zero this computes the public term as well. The formulas are collected on fixed patterns of marks and entry positions before evaluation. No circuit loops over the full lists of entries.

Draw a directed named edge for each assigned entry. Each identification from an identity in (14) or the partition of the site marks makes a vertex. All surviving vertex labels are summed without restrictions. At a model query both leading factors $h$ and $y$ in (14) are centered sitewise. Every correction to a single end already costs an extra $\epsilon$ or comes from an identity joining two ends. Therefore each term has the form
$$
        \epsilon^{e+p} A_C
          \sum_{i_1,\ldots,i_v}
             \prod_{a=1}^v w_a(i_a)
             :\!\prod_{j=1}^{e}G^{(m_j)}_{i_{s_j}i_{t_j}}\!:,
             \qquad p\ge\ell,                                      \tag{15}
$$
where $\ell$ counts the degree-one vertices. Scalars and unary weights are bounded by polylogarithms. At $p=0$ the leading expectation of $F$ is a common multiplier. For the last call with at least one entry, singles and pairs at this order are the derivatives of
$$
       \exp\{\langle t,yh^\top\rangle-\|th\|^2/2\}.
$$
In the product reference law $y$ is a new independent standard normal field, so the conditional expectation over $y$ is one. This cancels every such derivative of positive degree for every assignment of endpoint labels, even with coincidences. Use the full group of terms before any graph truncation.

Every remaining term has $p\ge\max(1,\ell)$. By (5) of [open wick interface](graph-bounds.md#open-wick-interface) the squared norm is at most $\widetilde O(n^{-(e-v+p)})$. Keep only $e-v+p\le k$. The omitted terms have total squared norm $\widetilde O(n^{-k-1})$ by their bounded count. The work bound for the remaining terms is exactly [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md) for $k\ge1$. For $k=0$ no term of positive degree remains. Together with (8) and (13) this proves the asserted accuracy after scaling by $\rho$ and clipping.

### Relative accuracy even near the clamp

In fact no natural-scale lower bound is needed for the estimation conclusion if [regular](../definitions/REGULAR.md) and the readout and transfer assumptions hold. Put
$$
 m_C=\mathbb E\psi(\lambda_C Z),\qquad
 v_C=\operatorname{Var}\psi(\lambda_C Z).
$$
Use the entire calculation with $F-m_C$ and $(F-m_C)^2$, adding $m_C$ back once. The constant is bounded because $|\psi(t)|\le |t|$ and $\lambda_C$ is bounded. For every fixed order in the expansion, the final integral is a polynomial in the transformed Gaussian (12) times the unchanged test. For $F-m_C$ this bounds each scalar coefficient by $\widetilde O(\sqrt{v_C})$ by Cauchy–Schwarz. In a marked term it applies after separating any local factors. For the square the bound is $\widetilde O(v_C)+O(n^{-D})$ for any requested $D$, by truncating at a large multiple of $\sqrt L$ and using Gaussian tails. To apply these estimates to a remainder, first expand to a sufficiently high fixed order chosen in terms of $D$. The final absolute error is then $O(n^{-D})$. Every individual coefficient of the intervening finite orders enjoys the displayed bounds. The leading term for the centered test vanishes, so after coefficient extraction there is no $p=0$ contribution even before the last-call calculation. This also provides an alternative cancellation proof.

Estimate the scalar coefficient to absolute accuracy $O(n^{-D})$ by keeping sufficiently many orders there. Choose the Hermite cutoff to make the squared tail at most $O(n^{-D})$ in expectation, and the coefficient expansion through a sufficiently high order for each of the remaining degrees so that the summed numerical and analytic residual is equally small. These choices change the fixed number of graphs, never the contraction power for the retained graphs. Now (15) and the bound on its scalar give, on averaging over the good public law,
$$
 \begin{split}
   \mathbb E(F-m_C)^2
             &=(1+\widetilde O(\epsilon))\mathbb E v_C+O(n^{-D}),\\
   \mathbb E(f_C-m_C)^2
             &\le\widetilde O(n^{-1})\mathbb E v_C+O(n^{-D}),\\
   \mathbb E(\widehat f_C-f_C)^2
             &\le\widetilde O(n^{-k-1})\mathbb E v_C+O(n^{-D}) .       \tag{16}
 \end{split}
$$
For the middle line use the absence of a constant-order scalar correction and the positive loss of every nonzero graph. Subtract the second expression from the first to identify the average conditional variance of $F$ given $C,G$. After scaling by $\rho^2$, and allowing for exceptional probabilities and the assumed coupling, $\rho^2\mathbb E v_C=(1+o(1))V_N$ whenever $D$ is chosen beyond the regularity exponent. In particular regularity alone absorbs the extra absolute error. This is useful if the leading conditional mean is often near or outside a clipping threshold. The proof also permits effectively known positive data-dependent scales $\rho_C$ of polynomial size and inverse size with $\psi$ as in (3), by doing the estimates conditionally and inserting $\rho_C^2$ inside the averages. For the absolute Hermite tail one takes $D$ larger to compensate for the largest such scale.

### Uniform implementation criterion

For a dense architecture assume $t_I=\Omega(n^2)$ and the following.

1. A valid [explainer](../definitions/EXPLAINER.md), possibly empty, and public preparation with printing and size $\widetilde O(n^2)$ provide numerical versions of $C$ and the realized independent tables of (1), possibly by adding independent Gaussian fillers. Given any fixed $D$, there is a coupling with expectation outputs differing in $L^2$ by $O(n^{-D})$ and noise differing by $O(n^{-D})$ between the original problem and (3) on the good set, including discarded probability. It suffices to couple the outputs to this accuracy with the original fresh seeds independent of all coupled model-side data, and the reference fresh seeds conditionally distributed as prescribed given those data. Indeed conditional Jensen transfers the means and the two-copy variance identity transfers the noise. Public preparation attains any required inverse-polynomial coordinate accuracy on this coupling, except with probability $O(n^{-D})$. Polynomial caps may be used on exceptional data. The precision statements for input data, local numerical calculation and output transfer must be simultaneously achievable. An application below verifies this from training bits.
2. Every required local site moment of the fixed fields can be evaluated to any fixed inverse-polynomial accuracy in $\operatorname{poly}(L)$ time per site with the same bound on printing and circuit size, with polynomial sensitivity to the supplied data on the good boxes. This holds for fixed formulas of sums, products and maxima in local normals and public parameters by [local computation](../theorems/LOCAL_COMPUTATION.md), using polynomially accurate parameters, the Lipschitz bounds and Gaussian tails. Public inversions at known lower bounds can be done separately by elementary arithmetic. The same fixed-dimensional integration gives the readout moments, including the centered ones. One can use the piecewise linear clamp and a dyadic approximation of $\lambda_C$ after bisection. This avoids any use of discontinuous dependence on the location of a breakpoint.
3. The public program and the preparation and local calculations are fixed uniform algorithms, with the schedules, degrees and numerical exponents allowed to depend on the architecture and $k$. In particular the hypotheses do not supply an exponentially large table or a real constant as advice.

With these assumptions, (1) in [partial smoothing](local-integrals.md#partial-smoothing) needs only fixed arithmetic on empirical averages of local moments, and local coefficients at each endpoint block. The linear substitution (12) and the derivative factors from (4) there use matrices of fixed dimension. The only covariance inversions involve the stated marginal lower bounds. All power series are finite to the fixed orders. Each scalar or unary table thus costs $\widetilde O(n)$ after preparation. Public and site errors propagate with polynomial amplification, since the number of stages is fixed and each stage uses arithmetic on polynomially bounded data, inverses bounded by powers of $L$, and sums of polynomial length. The domain of the smooth cutoff is used for analysis only. No test for membership in that domain or on a small nuisance eigenvalue is needed in the circuit. Safety tests with slack on explicit inverse and magnitude bounds permit a bounded fallback. The exact polynomial (15) on the exact coupled data is used for the probability analysis. Numerical errors are bounded pointwise by polynomial amplification on the Gaussian boxes even if the error in an approximate public quantity is correlated with the residuals. No independence of those numerical errors is asserted.

The graph computation uses the fixed stages of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md), hence the same polynomial sensitivity by fixed depth of products and polynomial fan-in of sums, including ordinary Wick inversion. Guard bits and a sufficiently large multiple of $\log(n+1)$ bits after the point attain the required accuracy here. More working precision polynomial in $L$ is allowed during preparation and integration. Return the answer clipped to $[0,2-2^{-b}]$ on the output grid for $b$ of [wide architecture](../definitions/WIDE_ARCHITECTURE.md). The endpoint and rounding losses are $O(2^{-b})$, and clipped failures cost at most four times their probability in squared error. Taking $D$ sufficiently large in (16) and the three assumptions gives
$$
                \mathbb E(\widehat\mu-\mu_N(W))^2
                      \le \widetilde O(V_N n^{-k-1}).               \tag{17}
$$

A fixed-dimensional local algorithm in polylogarithmic time can be unrolled into NAND with polylogarithmic overhead, using worst-case loop bounds. The long evaluation loops have fixed address formulas depending on the graph, $n$ and the fixed program. Exact dyadic additions with guard bits and arithmetic with truncation at sufficiently high precision give the indicated Boolean bounds. Generate constants from a private bit, prune backwards and copy the outputs in order. Both printing and edge count are at most $C t_I\lceil\log_2(n+1)\rceil^{C'} n^{\lceil k/2\rceil}$. Above that threshold divided by $t_I$, print this estimator ignoring surplus budget. Compare with $m$ using capped integer products or successive divisions. At smaller budgets and finitely many small widths print one inference copy, with the uniform convention of [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion), §6. Increasing the fixed constants gives the required [estimator](../definitions/ESTIMATOR.md) budget for all $n,m$ and (17) for all budgets above the threshold. This proves the criterion. $\square$

### Perturbed Gram matrices and shifts

The same conclusion holds if the orthonormality and regression identities for the **private** input lists and the $m_{jl}$ in (2) are valid only up to $O(\epsilon\sqrt L)$ under $\langle\, ,\,\rangle_0$, with the following convention. The coefficients $m_{jl}$ in use are fixed given $C$, $r$ is defined exactly by (2) with those coefficients, the pointwise input decomposition computing the target is still exact and $P_i h_i=0$ at model calls is exact. The frames are empirically orthonormal as before. Bracket discrepancies must be computable to the accuracy of the public calculation. Use the covariance of the **linear parts** of the constraint variables and $T$ in the readout assumption.

Here is a detailed check. In (4) replace $[U,h]$ by $\epsilon (X(Uh)+\epsilon^{-1}\langle U,h\rangle_0)$, and use $v_1=X(h^2)+\epsilon^{-1}(\langle h,h\rangle_0-1)$. The offset in $w$ at position $l\perp j$ is
$$
                 \epsilon^{-1}\big(\langle r_l+y_l,h\rangle_0
                                      -\langle h_l,r\rangle_0\big).
$$
It is $O(\sqrt L)$ because $r_l$ is in the earlier same-side span of $h$, the opposite Gram is close to identity and the coefficient error in (2) is $O(\epsilon\sqrt L)$. Public constraint offsets vanish by sitewise centering. Inverses and all other coefficients have the same bounds. Formula (7) and the overlap estimates use only this accuracy. In (9) the density now localizes the linear constraints at the prescribed offsets. The support and Lipschitz requirements remain polynomial. Formula (4) of [partial smoothing](local-integrals.md#partial-smoothing) applies unchanged, evaluating the constraint coordinates at these offsets instead of zero.

Put $\bar\Lambda=\langle V,V\rangle_0$. The covariance of $u$ is $\bar\Lambda$, within $O(\epsilon\sqrt L)$ of $I$. Its orthogonality to the past is exact. For the covariance lower bound use the orthonormal list $\bar\Lambda^{-1/2}u$. There is no need to compute this square root. Take $R_\perp=R-V\bar\Lambda^{-1}\langle V,R\rangle_0$. In (10) the leading coefficient of $a/\epsilon$ may be taken as $\langle U,U\rangle_0^{-1}(X(Uh)+\epsilon^{-1}\langle U,h\rangle_0)$. The power series in (9) expands the empirical input and projection Gram matrices about their actual population versions, and $v$ still about one as just specified. All coefficient bounds and Taylor orders remain valid. In (11) use $\phi_{\bar\Lambda}(u)^{-1}$, and in (12) replace the first increment by
$$
             \operatorname{Cov}(X^*,u)\bar\Lambda^{-1}(w(x)-u(x))
$$
with affine $w$. This solves the same chronological Gaussian integral. The free linear map is unchanged in triangular form and has bounded inverse. There is now a shift $O(\sqrt L)$ in the transformed law. The cutoff estimates hold with a radius larger than a fixed multiple of the shift bound plus the Gaussian tail radius. In each test and in (16) the leading output is $\psi(\mu_C+\lambda_C Z)$ with this affine mean $\mu_C$. Polynomial multipliers have at most polylogarithmic growth on the shifted Gaussian boxes. The bounds on the readout variance and the coefficient estimates thus hold verbatim using its shifted mean. Leading single-end factors in (14) are unchanged, as are the centered-site and calculation rules. This proves the extension. $\square$

<a id="tilted-site-expansion"></a>

## A marked expansion with large likelihoods and small exceptional sets of sites

This strengthens [partial smoothing](local-integrals.md#partial-smoothing) in two ways. The smooth factor in a test can grow like the exponential of a power of $\log n$, which can exceed every polynomial. Also a few site score contributions may be enlarged by a small fixed power of $n$. The expansion remains a finite polynomial in the derivatives of **one** Gaussian integral. The proof uses localized exponential tilts. The localization is for error analysis and does not enter the coefficient algorithm.

### Statement

Use the notation of [partial smoothing](local-integrals.md#partial-smoothing), in particular $L=1+\log n$, $\epsilon=n^{-1/2}$, independent standard Gaussian site arguments of fixed dimension $a$, centered site functions $g_i\in\mathbb R^d$, $X=\epsilon\sum_i g_i$, $\Sigma=\operatorname{Cov}(X)$, $Y\sim N(0,\Sigma)$ possibly singular. A product $U$ of $m$ marks uses fixed indicated sites, permitting arbitrary repetitions. The functions and labels can depend on fixed conditioning data. All dimensions, numbers of marks and growth degrees are fixed.

**Lemma.** There is $\zeta_*>0$ depending only on the site dimension and fixed growth bounds such that the following holds for $0<\zeta\le\zeta_*$. Suppose the $g_i$ and individual marks have polynomial growth on balls of radius $R$ with bounds
$$
                        n^\zeta L^C(1+R)^C,                        \tag{1}
$$
and the $g_i$ have this bound also for their Lipschitz constants there. Suppose $\|\Sigma\|,\|M\|=\widetilde O(1)$ for a fixed-size matrix $M$, and $M\Sigma M^\top$ has least eigenvalue bounded below by an inverse polylogarithm. The empty $M$ is allowed. Put $T(x)=W(x)H(Mx)$. Assume $H$ is compactly supported in a polylogarithmic box with supremum and Lipschitz constant at most $n^B$ for fixed $B$. The smooth function $W$ is supported in a polylogarithmic box. On a box larger by one in each direction there is a function $\ell(x)$ of polylogarithmic magnitude and Lipschitz constant with
$$
       |\partial^\beta W(x)|\le n^{B_W}\widetilde O_\beta(1)
                    \exp\big(\ell(x)^\top x-\ell(x)^\top\Sigma\ell(x)/2\big)
                                  \quad\text{for each fixed }\beta. \tag{2}
$$
The constant $B_W\ge0$ is independent of $\beta$. All tilde bounds mean fixed powers of $L$ with constants uniform in the specified data.

Use the same coefficient polynomials $C_j$ as in (1) of [partial smoothing](local-integrals.md#partial-smoothing) and write
$$
     \mathcal L_T(p)=p(\partial_b)\mathbb E T(Y+b)|_{b=0} .
$$

For every fixed $D$ and every sufficiently large fixed $J$,
$$
           \mathbb E[U T(X)]
                =\sum_{j=0}^J\epsilon^j\mathcal L_T(C_j)
                                           +O(n^{-D}).             \tag{3}
$$
The necessary lower bound on $J$ can be chosen uniformly for $0<\zeta\le\zeta_*$ with the other bounds fixed. For fixed monomials $p$,
$$
       |\mathcal L_T(p)|\le\widetilde O_p(n^{B_W}\|H\|_\infty).
                                                                    \tag{4}
$$
There is a further refinement when $H$ is a narrow Gaussian density times another bounded test, given in §4 below.

### 1. Localizing the weight

Cover the support of $W$ by a smooth partition of unity $\chi_j$ with $\operatorname{polylog}(n)$ pieces of diameter $O(L^{-A})$ and derivatives of any fixed order bounded by polylogarithms. One can use translates of a smooth bump on the unit cubes of a rescaled grid normalized by the sum of the translates, whose lower bound is fixed. For a center of each piece take $\lambda=\ell(x_j)$. On that piece the exponent in (2) differs from $\lambda^\top x-\lambda^\top\Sigma\lambda/2$ by $O(1)$ by choosing $A$ sufficiently large. Thus
$$
      W_j(x)=\chi_j(x)W(x)
                   \exp(-\lambda^\top x+\lambda^\top\Sigma\lambda/2)
$$
has supremum and every fixed derivative at most $n^{B_W}\widetilde O(1)$. We use $j$ here only as a partition index.

First restrict each site argument to a ball of radius $L^F$ by independently conditioning each Gaussian there. Use a sufficiently large fixed $F$. The total error on the left of (3) is smaller than every inverse polynomial by (1), (2), Gaussian tails and the bound on $H$. In fact $F$ can be taken to dominate the exponent of every polylogarithmic magnitude **in the logarithm** of (2). The truncated site laws change each fixed moment, including means, by a quantity smaller than every inverse polynomial. Write $\mathbb E_b$ for this boxed expectation, still using the original centered $g_i$.

On this piece the measure to use in the left side of (3), with smooth factor $W_j$, has density
$$
                  \exp(\lambda^\top X-\lambda^\top\Sigma\lambda/2)
                                                                    \tag{5}
$$
against the boxed product. Its mass is $1+o(1)$. Indeed each site exponent $\epsilon\lambda^\top g_i$ is uniformly $\widetilde O(n^{-1/2+\zeta})$. The sum of their log moment-generating functions through second order cancels the normalizing term up to negligible errors. The bound on the sum of the third remainders is $\widetilde O(n^{-1/2+3\zeta})$. Conditional normalization at each site gives independent variables whose relative densities against their boxed site laws are $1+o(1)$ uniformly. No exponential moment under the original unbounded law is required.

For the Gaussian integral use the exact identity
$$
 \mathbb E[(\chi_j T)(Y+b)]
       =e^{\lambda^\top b}\,
           \mathbb E\!\left[(W_j\cdot(H\circ M))(Y+\Sigma\lambda+b)\right].
                                                                    \tag{6}
$$
It follows by completing the square on an underlying standard normal space, even when $\Sigma$ is singular. The right side can be differentiated at zero without differentiating $H$, by the marginal formula (4) of [partial smoothing](local-integrals.md#partial-smoothing), with the fixed translation $\Sigma\lambda$ included. Indeed split $Y$ into a linear image of $MY$ plus an independent residual and translate the $MY$ integration variable. The derivatives hit the smooth factor and the marginal density. All resulting moments and inverse factors are polylogarithmic for fixed orders. This proves (4) after summing the pieces. It also proves the same difference bound under a uniform change of $H$.

### 2. Frequencies on a tilted box

Use fixed $\eta=1/100$ and let $\xi=M^\top s+t$ for Fourier arguments on the rough and smooth functions respectively. Set
$$
     \chi_{\lambda,U}(s,t)
       =\mathbb E_b[U\exp((\lambda+i\xi)^\top X-\lambda^\top\Sigma\lambda/2)] .
$$
We need a decay estimate when $|t|\le n^{-\eta}|s|,\ s\ne0$. For $f_i=\xi^\top g_i/|s|$, the average over sites of the variances is bounded below by an inverse polylogarithm by the hypotheses on $M\Sigma M^\top$ and $\Sigma$. Individual variances are $\widetilde O(n^{2\zeta})$. The same average lower bound up to constants holds on the truncated sites. Thus at least $n^{1-2\zeta}/L^{C'}$ sites have variance at least $1/L^{C'}$, increasing $C'$ as needed. We may discard the fixed number of marked sites.

For each such site there are two points in the ball of radius
$$
                   R_0=C_0\sqrt{\zeta\log n+C_1\log L}
$$
whose $f_i$ values differ by at least $L^{-C_2}$. This follows by the variance identity with an independent copy, using (1) and Gaussian tails. The constant $C_0$ may be taken fixed independently of the polylogarithmic powers, and $C_1,C_2$ sufficiently large. Join the points along coordinate segments. One segment has endpoint separation in value at least $L^{-C_2}/a$. By (1) this continues to hold with a common image interval of length $L^{-C_3}$ on all parallel segments within transverse radius $n^{-\zeta}L^{-C_3}$, for sufficiently large $C_3$. The Gaussian density on this enlarged box is bounded below by $n^{-C_4\zeta}L^{-C_5}$ by the bound on $R_0$, with $C_4$ depending only on the fixed dimension and $C_0$. The boxed, normalized tilt has the same bound up to constants by §1.

A Lipschitz function of constant $D_1$ on a segment whose image contains an interval sends length to a measure dominating $D_1^{-1}$ times length on that interval, by the outer-measure inequality for images. Integrating in the transverse coordinates, the law of $f_i$ thus dominates a mass $n^{-C_6\zeta}L^{-C_7}$ times a uniform law on the common interval. As in [partial smoothing](local-integrals.md#partial-smoothing), the uniform characteristic function has modulus bounded away from one by at least $c\min(1,x^2)$ at scaled frequency $x$. Multiplying the site bounds now gives
$$
      |\chi_{\lambda,U}(s,t)|
       \le \widetilde O(n^{m\zeta})
             \exp\{-n^{-C_8\zeta}L^{-C_9}\min(|s|^2,n)\}.            \tag{7}
$$
The estimate for each marked site uses just (1) and the absolute moments of the tilted, truncated law. The exponent $C_8$ can be chosen independently of the order of approximation, of $m$, and of the powers in the polylogarithmic constants. Choose $\zeta_*$ so small that $C_8\zeta_*<2\eta$ and $\zeta_*<1/100$. Then (7) suffices above $|s|=n^{2\eta}$ when $|t|\le n^\eta$.

On $|s|\le n^{2\eta}$, $|t|\le n^\eta$, Taylor expansion on the independent boxes gives, for any prescribed $A_1$ and all sufficiently large fixed $J$,
$$
 \chi_{\lambda,U}(s,t)=
 e^{i\xi^\top\Sigma\lambda-\xi^\top\Sigma\xi/2}
        \sum_{j'=0}^J\epsilon^{j'} C_{j'}(\lambda+i\xi)+O(n^{-A_1}).
                                                                    \tag{8}
$$
To verify (8), the site factors are uniformly close to one and their Taylor remainder at order $l-1$ is $\widetilde O_l(n^{l(-1/2+\zeta+2\eta)})$ in the log expansion. This follows by differentiating in the scalar multiplying $\lambda+i\xi$ on the unit segment and using the boxed uniform bound and lower bound on the moduli. For the site ratios with mark products allow a prefactor $\widetilde O(n^{m_i\zeta})$ at sites with $m_i$ marks. Replacing boxed moments by original ones in the fixed coefficients costs less than every inverse polynomial. The quadratic log term on summing gives exactly the displayed leading factor after the real normalization in (5). Its modulus is at most one.

At positive order $j'$ in the log we have $l=j'+2\le3j'$, so after summing sites the bound is $\widetilde O_{j'}(n^{-j'(1/2-3\zeta-6\eta)})$. Each power from a fixed marked site ratio costs no more, in addition to the single common prefactor $\widetilde O(n^{m\zeta})$. The positive log terms tend to zero. Taylor expansion of their exponential, multiplying out the marked ratios by the formal moment-cumulant identity, gives precisely the stated $C_{j'}$ and an error bounded by the same order estimate at $J+1$ times that prefactor. This proves (8). In particular the coefficients of $C_{j'}$ alone have bounds $\widetilde O_{j'}(n^{(m+3j')\zeta})$ from (1).

### 3. Integrating and undoing the tilt

Convolve $H$ with a Gaussian of standard deviation $n^{-D_0}$ with $D_0$ sufficiently large in terms of $D,B,B_W,m$ and the fixed bounds. The uniform change is $O(n^{B-D_0})$, sufficient on the left side of (3) by (5), the tilted absolute moments and the polynomial bound on $W_j$. On the right use (4) and the coefficient bounds at the end of §2 with the factors $\epsilon^{j'}$. The loss in these bounds is at most $\widetilde O(n^{m\zeta_*})$ for any fixed truncation since $3\zeta_*<1/2$. Thus $D_0$ can be chosen before $J$.

Apply Fourier inversion to $W_j$ and the smoothed $H$, with the characteristic function on the left of (8). The transforms have bounds $\widetilde O_l(n^{B_W})(1+|t|)^{-l}$ for arbitrary fixed $l$, and $\widetilde O(n^B)\exp(-n^{-2D_0}|s|^2/2)$ respectively. Use (8) with $A_1$ large enough for the errors after integration, for example greater than $D+B+B_W+D_0\dim s+3$ with $D_0\ge1$. The portion $|t|>n^\eta$ costs arbitrarily little by choosing $l$ sufficiently large, allowing for the polynomial factors of (8) and integrating the smoothing Gaussian. The portion $|t|\le n^\eta,\ |s|>n^{2\eta}$ is negligible by (7), and for the approximant by $\xi^\top\Sigma\xi\ge L^{-C'} |s|^2$ there. Both estimates beat all powers even after integrating over the smoothing frequencies.

The polynomial $C_{j'}(\lambda+i\xi)$ in the resulting Gaussian Fourier integral is obtained by applying $C_{j'}(\partial_b)$ to the right side of (6) at zero. Indeed the Gaussian characteristic factor is the one for $Y+\Sigma\lambda$ and the differentiation produces the multiplier $\lambda+i\xi$. By (6) this is exactly the desired derivative on the unweighted contribution $\chi_j T$. Sum over all pieces and remove the smoothing. Using a fixed extra inverse power in intermediate errors absorbs the polylogarithmic number of pieces. This proves (3). $\square$

### 4. A narrow density and a triangular likelihood

Suppose $Mx=(u,t)$ and $H(u,t)=\phi_{\delta^2 I}(u-u_*)\psi(t)$, with $\phi$ a Gaussian density, $\delta=n^{-D_1}$ and $\psi$ bounded on the polynomial-logarithmic box in question. One may cut $H$ off outside a larger box with a buffer of one from the image of the support, taking $u_*$ of polylogarithmic magnitude. Use a continuous Lipschitz extension of the readout test where needed for (3). For every fixed monomial $p$, the derivative integral $\mathcal L_T(p)$ changes by at most
$$
                  \widetilde O_p(\delta n^{B_W}\|\psi\|_\infty)     \tag{9}
$$
upon replacing the narrow Gaussian density by evaluation at $u=u_*$ in the regular marginal integral. In particular each such derivative is bounded by $\widetilde O_p(n^{B_W}\|\psi\|_\infty)$ independently of the width of the density.

To prove this, use (6) on each piece and the translated marginal integration in (4) of [partial smoothing](local-integrals.md#partial-smoothing). After taking the derivatives the factors other than the narrow density and $\psi$ are bounded and Lipschitz in $u$ with constants at most $\widetilde O_p(n^{B_W})$ on the whole integration box, also after integration over the independent residual Gaussian. This follows from the derivatives of $W_j$, the covariance and marginal inverse bounds and the polynomial density derivatives. The chosen cutoff can be absorbed into the smooth part, or one can integrate over all $u$ since the smooth factor has compact support. The remaining $t$ box has polylogarithmic volume. Gaussian averaging of a Lipschitz function at scale $\delta$ costs its Lipschitz bound times $O(\delta)$. The evaluated integrals recombine by the same identity (6), or first by taking the limit as $\delta\downarrow0$ at a fixed $n$. This proves (9). It is an estimate on the Gaussian side of (3), used only after the independent-site expansion.

For a useful sufficient condition for (2), let the raw scores contain linear forms $u_j,\tau_j,z_j$ with the complete joint covariance block diagonal in these groups and equal to $I,\Gamma_j,1$ respectively. Let $\theta_j(x),v_j(x)$ be affine in the scores with polylogarithmic coefficients. The leading factor
$$
     U_0(x)=\prod_j \phi_I(u_j(x))^{-1}
       \exp\{\theta_j(x)^\top\tau_j(x)
               -\theta_j(x)^\top\Gamma_j\theta_j(x)/2
               +v_j(x)z_j(x)/\sqrt2-v_j(x)^2/4\}
$$
equals a fixed constant times the exponential in (2) by taking
$$
 \ell(x)=\sum_j\left\{U_j^\top u_j(x)
           +T_j^\top\theta_j(x)+Z_j^\top v_j(x)/\sqrt2\right\}
$$
where $U_j,T_j,Z_j$ are the matrices of the linear forms. This calculation holds in the ambient coordinates, even when some $\Gamma_j$ are singular. All coefficients are assumed polylogarithmic. Thus any smooth factor whose ratio to $U_0$ and all fixed derivatives of that ratio have polylogarithmic bounds on the support box of a smooth cutoff satisfies (2) with $B_W=0$. This includes the conditional likelihood (9) of [conditioned half budget](local-integrals.md#conditioned-half-budget) on a window of any fixed logarithmic power whenever its centered score and bracket assumptions hold with polylogarithmic upper bounds. In particular the determinant and variance cancellation is used before estimating derivatives of the ratio. One need not bound the likelihood itself by a polynomial on this larger window.

<a id="tilted-range"></a>

## Range of the tilted expansion

Use the notation of [tilted site expansion](local-integrals.md#tilted-site-expansion) and [conditioned half budget](local-integrals.md#conditioned-half-budget).

### 1. A dimension-free lower gap for a Lipschitz phase

Let $Z$ be a standard Gaussian on an arbitrary finite-dimensional Euclidean space. If $f$ is real and Lipschitz with constant $D$, then
$$
        1-\left|\mathbb E e^{it f(Z)}\right|
               \ \ge\ \frac{\operatorname{Var} f(Z)}
                                    {2(D+1/|t|)^2}
                     \qquad(t\ne0).                                 \tag{1}
$$
Indeed choose a phase $\theta$ so that $\mathbb E\cos(tf-\theta)=|\mathbb E e^{itf}|$. Write
$$
             h=f-\frac{\sin(tf-\theta)}{t}.
$$
For smooth $f$ the derivative of $h$ is $(1-\cos(tf-\theta))Df$. The Gaussian Poincaré inequality gives
$$
       \operatorname{Var} h\le D^2\mathbb E(1-\cos(tf-\theta))^2
                           \le 2D^2(1-|\mathbb E e^{itf}|).
$$
Also $\|f-h\|_2^2\le 2t^{-2}(1-|\mathbb E e^{itf}|)$ by $\sin^2 x\le2(1-\cos x)$. Use the triangle inequality for the centered variables. Smooth approximations by convolution preserve the Lipschitz constant and converge in $L^2$, proving (1) in general. For completeness the Gaussian Poincaré inequality used here follows by differentiating $\mathbb E[h(Z)h(sZ+\sqrt{1-s^2}Z')]$ in $0<s<1$ for an independent $Z'$. Gaussian integration by parts gives derivative $\mathbb E\langle \nabla h(Z),\nabla h(sZ+\sqrt{1-s^2}Z')\rangle$. Integrating and applying Cauchy–Schwarz proves the inequality. The formula follows first for smooth approximants of bounded gradient and bounded Hessian, which suffice here.

An equivalent lower bound with absolute constants is $c\operatorname{Var}(f)\min(t^2,D^{-2})$. In particular it makes no appeal to a density for a site, monotonicity on good intervals or a bound on the dimension. The map $x\mapsto x-\sin(tx-\theta)/t$ simultaneously approximates the original variable and has small gradient wherever its characteristic phase is close to the chosen phase.

### 2. Tilted decay on a box

In the notation of the tilted expansion fix **any** $\zeta_*<1/2$, and $0\le\zeta\le\zeta_*$. Write $L=1+\log n$. Use the same polynomial-local bounds there, the same spectral hypotheses, and the same radius $L^F$ for the independent Gaussian boxes. On a frequency cone $|t|\le n^{-\eta}|s|$ with fixed $\eta>0$ and $s\ne0$, put
$$
              f_i=(M^\top s+t)^\top g_i/|s|,\qquad a=|s|/\sqrt n .
$$
On the ball of radius $L^F$ these functions have a common Lipschitz bound $D=n^\zeta L^C$, increasing $C$ as needed. Extend each to the whole space by composing with the nearest-point projection onto the closed ball. This preserves the bound. The change in all first and second moments under the untruncated law is smaller than every inverse power. The sum of the variances of the extended functions over unmarked sites is at least $n/L^{C'}$. Indeed the full sum has this bound by the covariance in the rough directions and the triangle inequality. The total variance removed on finitely many marked sites is $\widetilde O(n^{2\zeta})=o(n/L^{C'})$.

The normalized, truncated single-site tilt has density at least $1/2$ times the full ordinary Gaussian density on its truncation ball for large $n$, since $|\lambda^\top g_i|/\sqrt n\le n^{-1/2+\zeta_*}L^C$. The quantity $1-|\mathbb E e^{ia f}|$ is the infimum over $\theta$ of $\mathbb E(1-\cos(af-\theta))$. By nonnegativity the tilted gap is at least half the ordinary Gaussian gap for the extension, minus a superpolynomial Gaussian tail uniform in $a$. Apply (1) at each unmarked site, sum the lower bounds and use $1-x\le e^{-x}$. The absolute moments at the marked sites and the full tilt mass are bounded as in §3 below. The resulting characteristic function satisfies
$$
   |\chi_{\lambda,U}(s,t)|
       \le \widetilde O(n^{m\zeta})
             \exp\{-c L^{-C''}\min(|s|^2,n^{1-2\zeta})\}.         \tag{2}
$$
The superpolynomial additive tail in the exponent is absorbed in the leading constant. This improves the earlier high-frequency estimate. It also works for the empty list of marks.

### 3. Coefficients with two square-integrable factors

The small-frequency expansion extends to the same range. Put $q=1/2-\zeta_*>0$ and take $0<\eta<q/8$. On $|s|\le n^{2\eta}$ and $|t|\le n^\eta$ write
$$
          b_i=n^{-1/2}(\lambda+iM^\top s+it)^\top g_i
$$
on the independent boxes, with original centered $g_i$. Let $B=\max_i\sup|b_i|$. We have
$$
           B\le n^{-q+2\eta}L^C,\qquad
           \sum_i\mathbb E_b |b_i|^2\le n^{4\eta}L^C .             \tag{3}
$$
The latter uses the trace bound on $\Sigma$. The boxed expectation notation here means ordinary truncation before any tilt. For a fixed $l\ge2$, the $l$th derivative of $\log\mathbb E_b e^{u b_i}$ along $0\le u\le1$ has magnitude at most
$$
                       C_l B^{l-2}\mathbb E_b |b_i|^2 .
$$
Indeed the denominator has modulus at least $1/2$, each numerator product has $l$ total factors of $b_i$, and two factors may be bounded in $L^2$ either together or separately, with all others bounded by $B$. For the Taylor remainder one uses this bound at the first omitted derivative. Thus the summed log term of order $j=l-2\ge1$ is bounded by
$$
                  \widetilde O_j(n^{-j(q-6\eta)}).
$$
This proves in particular that the total mass of the real tilt on the independent boxes is $1+o(1)$ after subtracting $\lambda^\top\Sigma\lambda/2$. For that assertion take $s=t=0$ and use the estimate with $\eta=0$. Linear and quadratic truncation errors are smaller than every inverse power by Gaussian tails and the original centering.

For the ratios at marked sites, an order $j$ term or remainder uses the bound $C_j B^j$ times the absolute moment bound of that site's marks, uniformly on the same unit segment. The total mark prefactor is $\widetilde O(n^{m\zeta})$. After exponentiation, the absolute error after degree $J$ of the marked expansion is at most
$$
               \widetilde O_J(n^{m\zeta-(J+1)(q-6\eta)}).
$$
All fixed coefficients still use the original moments up to superpolynomial errors. At the coefficient level alone one has
$$
       \|C_j\|_{\rm coeff}
                  \le \widetilde O_j(n^{(m+j)\zeta})                \tag{4}
$$
in place of $n^{(m+3j)\zeta}$. To see this apply the same two-factor argument to the averaged cumulant of order $l=j+2$ in unscaled site units. A product of its moments contains two factors controlled by the average second moment. For unboxed moments use truncation and the superpolynomial approximation. Coefficientwise expansion in coordinate directions has only fixed factors. Each marked-ratio order $j$ uses $j$ additional site factors. Multiplying the series gives (4).

### 4. Conclusion and endpoint

The rest of the tilted expansion is unchanged after inserting (2)–(4) and our choice of $\eta$. At frequencies above $n^{2\eta}$ the minimum in (2) is a fixed positive power of $n$ or greater. At low frequencies the remainder decreases by the fixed positive power $q-6\eta$ per order. The series coefficients times their actual expansion powers have magnitude at most $\widetilde O_j(n^{m\zeta_*-jq})$. This permits the same smoothing width independent of the auxiliary order. The narrow-density conclusion in §4 of the tilted expansion also stays unchanged.

Thus the parent marked tilted expansion holds uniformly for every fixed range $0\le\zeta\le\zeta_*<1/2$. It also suffices that the **unmarked score functions** satisfy this range and that the total product of the fixed number of marks have polynomial growth with any fixed power of $n$, paying that power in place of $m\zeta_*$ throughout. The hypotheses on $M,\Sigma$ and on smooth and rough factors are unchanged.

The endpoint $\zeta=1/2$ fails even without tilt, marks or nuisance scores. Take $g_1(z)=\sqrt n(z^2-1)/\sqrt2$ and all other $g_i=0$. The scaled sum has variance one and is exactly $(Z^2-1)/\sqrt2$. A smooth compactly supported test supported in $(-2,-1)$ has true integral zero. Every fixed-order approximant is a Gaussian times a polynomial of integral one, independent of $n$ because each cumulant correction loses its entire expansion power at the single exceptional site. To obtain one test witnessing failure at every fixed order, take a nonnegative smooth bump supported in $(-2,-1)$ and positive on a subinterval, multiplied by $e^{a x}$ for a real $a$. For each fixed order the approximating integral is analytic in $a$ and not identically zero. Otherwise every polynomial moment against the bump times the approximating density would vanish, contradicting the integral of the square of its nonzero polynomial factor against the bump and Gaussian. The union of the zero sets over the countably many orders is countable. Any $a$ outside it proves failure simultaneously for all fixed orders. The test can be the smooth factor alone with $M$ empty, or the rough factor with $M=1$ and a smooth cutoff equal to one on its support.

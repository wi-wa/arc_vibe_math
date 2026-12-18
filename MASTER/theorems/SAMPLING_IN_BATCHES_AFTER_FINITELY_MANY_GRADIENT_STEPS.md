# STATEMENT

**Theorem 9.** For every $A\in\mathcal A_{\rm gd}$ and $r\ge1$ there is an advice-free estimator and constants $C,K,\gamma>0$ such that for all $N\ge1$ and $1\le m\le N^r$,

$$
a_{N,m}\le C(1+\ln N)^K\frac{V_N}{m\min(N,m)^\gamma}.
$$

The construction works uniformly over possible model values and uses no training history.

# PROOF

Use the real-inference reduction, vector and dense batches, and budget calculation of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. These require only polynomial bounds on the given weights, supplied by the fixed number of gradient steps. Write $\nu$ for negligible errors as there. It remains to handle scalar-only live inference. Its clipped real output $f_w$ is piecewise polynomial in a fixed number $d\ge1$ of independent normals with fixed degrees and piece count. Positive noise ensures $d\ge1$.

## Uniform evaluation and variation

A fixed-format formula has bounded variable count, degrees and length, with coefficients treated as parameters. Eliminate a real variable by branching on specialised degrees, recording zero polynomials and forming the product $P$ of nonconstant members. Each sign pattern occurs at a root of $P$, a root of $P'$ between consecutive distinct roots by Rolle’s theorem, or on a tail detected by leading terms. The all-constant case is immediate.

At roots of either nonconstant polynomial use the Hermite signatures in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] with $a=\prod_i p_i^{e_i}$ for $e_i\in\{0,1,2\}$. These give sums of sign monomials and determine all pattern counts because $1,x,x^2$ span functions on $\{-1,0,1\}$. Clear denominators to obtain polynomial signs. Iterate with complements for universal quantifiers. Each resulting description has fixed format, so one-dimensional slices contain boundedly many intervals and points. For bounded semialgebraic functions evaluate the whole composed graph by bisection on the output with quantified comparisons eliminated once, leaving coefficients and inputs as parameters. Precision $2^{-p}$ costs polynomial time in $p$, input bits and bound length, even across discontinuities.

For a function bounded by $C$, express each absolute increment along a line as the integral over $[-C,C]$ of absolute increments of superlevel indicators. Membership changes boundedly often by the slice bound. Summation and integration bound the variation uniformly. Products of finitely many bounded factors preserve this by telescoping, as do Lipschitz compositions.

## Rescaling narrow regions

Draw an independent pilot $c=Y_w$ from the original circuit. Estimate the integral of $g(z)=f_w(z)-c$ and add $c$ back exactly. By the coupling of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]],

$$
\mathbb E_{c,Z}[g(Z)^2\mid w]=2v(w)+\nu,\qquad v(w)=\operatorname{Var} f_w(Z).
$$

Restrict to $(-b,b)^d$ and $|g|\ge2^{-b}$, losing negligible integral. Split into layers

$$
a\le|g|<2a,\quad a=2^j,\ -b\le j\le1,\qquad
h\le\|z\|^2<h+1,\quad h\in\{0,\ldots,db^2\}.
$$

The density lies between $e^{-1/2}\rho_h$ and $\rho_h=(2\pi)^{-d/2}e^{-h/2}$. In each layer take last-axis fibres. Apart from finitely many points these consist of boundedly many disjoint open intervals. Ordered endpoints are fixed-format functions by expressing maximality and the bounded index in the formula. Select an interval index and width $s_d=2^j$, $-b\le j\le\lceil\log_2(2b)\rceil$, retaining base points with $s_d\le\ell_d<2s_d$. Repeat on this base down to dimension one. Each step keeps only a single index and width as parameters, so each of polynomially many choices has fixed format. Detect emptiness by the same formulas. Fubini bounds the volume lost to intervals shorter than $2^{-b}$ per choice by $O((2b)^{d-1}2^{-b})$. Endpoints and isolated points have zero volume.

Each remaining region $C$ has triangular coordinates $z=T(u)$ on $(0,1)^d$,

$$
z_i=l_i(z_{<i})+u_i\ell_i(z_{<i}),\quad s_i\le\ell_i<2s_i.
$$

The full interval lies in its base set. Successive one-dimensional substitutions give weight $\prod_i\ell_i$ and $S_C=\prod_i s_i\le\operatorname{vol}(C)\le2^d S_C$ without differentiating endpoints.

## Variance and bit cost

With $\phi_d$ the Gaussian density and $A_C=a\rho_h S_C$,

$$
\int_C g\phi_d=A_C\int_{(0,1)^d}F_C(u)\,du,\qquad
F_C(u)=\frac{g(z)}a\prod_i\frac{\ell_i(z_{<i})}{s_i}
\exp\left(-\frac{\|z\|^2-h}{2}\right).
$$

The bound is $2^{d+1}$. Each normalised factor and $\|z\|^2-h\in[0,1)$ has fixed-format graph, giving uniformly bounded coordinate variation. Since $p_C=\Pr(Z\in C)\ge e^{-1/2}\rho_h S_C$,

$$
A_C^2\le e a^2p_C^2\le e a^2p_C\le e\int_C g^2\phi_d.
$$

Partition the cube into $H^d$ equal subcubes, $H$ a power of two. Independently sample one point per subcube, choosing each coordinate uniformly among $2^b$ subdivision midpoints. With magnitude and variation bounds $M_0,M_1$, the expectation is the product midpoint rule with bias at most $dM_1/(H2^b)$ by summing oscillations and telescoping coordinates.

For independent grid points $U,V$ in one uniformly selected subcube, replace coordinates one at a time. Given the other coordinates, each changed coarse interval is uniform, with expected oscillation at most $M_1/H$. Hence

$$
\mathbb E(F_C(U)-F_C(V))^2\le2M_0\mathbb E|F_C(U)-F_C(V)|\le2M_0dM_1/H.
$$

Half the left side is the average within-subcube variance. Independence gives $O(H^{-d-1})$ variance for the average. Conditional independence across regions and the scale bound give total variance $O(H^{-d-1})\mathbb E_Z g(Z)^2$. Compute normalised factors to $2^{-b}$ by graph evaluation. Exponentials on $[-db^2,0]$ use $O_d(b^2+b)$ Taylor terms with polynomial guard bits. The scales are bounded and the region count polynomial in $b$, so all grid, omission and arithmetic errors remain negligible. Adding the pilot and averaging over it and $W$ gives error $O(V_N H^{-d-1})+\nu$ at cost $\widetilde O(H^d)$.

Take the largest power of two $H\le m^{2/(2d+1)}$. For $\beta=1/(2d+1)$ the cost is $\widetilde O(m^{1-\beta})$ and error $O(V_N/m^{1+\beta})+\nu$. Use the same cutoffs and uniform printing as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] with $\gamma=\beta$ here and $\gamma=\alpha/4$ in the vector cases. The small-budget fallback loses only a polylogarithmic factor, proving the statement.

# RELATION TO MOTIVATION

The exponent $\gamma$ here is small. At order-$k$ budgets and for large $k$, [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] reaches error $V_NN^{-\beta_k+\delta}$, short of order $k$ by the vanishing power $N^{1/(4\beta_k)}$.

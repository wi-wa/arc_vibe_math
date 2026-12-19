# STATEMENT

**Lemma 2.** This lemma gives the expansion of independent site sums needed in the Gaussian matrix calculation. It records the dependence on each marked label before any summation over labels. It develops the site expansion in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]].

Write $\varepsilon=N^{-1/2}$ and $L=1+\ln N$. Write $\widetilde O$ for a bound allowing a fixed power of $L$. In the reference law, $c$ and $z$ are independent standard Gaussian vectors of fixed dimensions. Write $P$ for expectation over $z$ at fixed $c$, and $E_0$ for full reference expectation. A function is called tame here if it has polynomial growth and satisfies
$$
|u(x)-u(y)|\le K(1+\|x\|+\|y\|)^K\|x-y\|
$$
for a fixed $K$. Sums, products, maxima and $P$ preserve this property.


Let $g=(g_1,\ldots,g_d)$ be tame with $Pg=0$ and $E_0gg^\top=I$. Suppose that for fixed $c$ it is continuous and piecewise polynomial in $z$, with a fixed finite collection of polynomial sign tests and polynomial formulas whose coefficients are continuous in $c$.

Fix $C=(c_1,\ldots,c_N)$. Under the product law, the $z_i$ are independent standard Gaussians. Put
$$
X=\varepsilon\sum_{i=1}^N g(c_i,z_i),\qquad
U=\prod_{\alpha=1}^a u_\alpha(c_{i_\alpha},z_{i_\alpha}),
$$
where $a$ is bounded, each mark $u_\alpha$ is from a fixed tame list and the indices may repeat. Assume $\max_i\|c_i\|=O(\sqrt L)$ and
$$
\frac1N\sum_i P(gg^\top)(c_i)=I+\varepsilon M_C,\qquad \|M_C\|=O(\sqrt L).
$$
Also assume bounded averages of sufficiently high fixed powers of $1+\|c_i\|$, and a fixed positive fraction of the sites in each of finitely many public boxes specified in the proof. All these requirements follow from concentration of the public data against finitely many tame tests, using Lipschitz bumps inside the boxes.

Fix constants $B,q>0$. For tests $H$ supported in $\|x\|\le B\sqrt L$ with supremum and Lipschitz constants at most $N^B$, uniformly in the indices,
$$
E[UH(X)]=\int H(x)\phi_d(x)\sum_{j=0}^{J}\varepsilon^j Q_j(x)\,dx+O(N^{-q}).
\tag{1}
$$
Here $\phi_d$ is standard Gaussian density, $J$ is a sufficiently large fixed integer, and the $Q_j$ are polynomials of bounded degree with $\widetilde O(1)$ coefficients. Increasing $J$ leaves the earlier coefficients unchanged. The following properties hold.

1. The coefficients are obtained by polynomial operations from $M_C$, empirical averages of conditional moments and products of conditional moments, and the local factors in the next item.
2. Mark dependence is a sum over partitions of $\{1,\ldots,a\}$. Each block requires equality of the indices within it and contributes a function of $c_i$ at that site. Different blocks impose no restriction on one another.
3. Each singleton block with $Pu_\alpha=0$ requires a separate power of $\varepsilon$. In particular the polynomial at order zero is $Q_0=E[U]$, a constant in $x$.

The case $d=0$ follows from the ordinary moment–cumulant identity applied to $U$, with independence between sites. We assume $d>0$ below.

# PROOF

## Characteristic function away from zero

Write $\chi_i(\omega)=P\exp(\mathrm i\omega^\top g)(c_i)$. For any unit vector $\theta$, the function $\theta^\top g(c,\cdot)$ has positive variance on a nonempty open set of $c$, since its average conditional variance is one and its conditional moments are continuous. Choose $c$ there off the boundaries of the finitely many closed sets where a sign polynomial vanishes identically in $z$. This is possible since these boundaries are nowhere dense.

At this $c$, on the open pieces where all nonidentical tests are nonzero, some private partial derivative of $\theta^\top g$ is nonzero somewhere. Otherwise any two points in those pieces could be joined by a segment along which there are only finitely many test zeros. The function would be constant between zeros and continuous across them, hence constant everywhere by density. In a product of small public and private boxes about the chosen point, the branch stays fixed and the derivative is bounded away from zero, with bounded second derivative in that variable. These bounds hold for a neighbourhood of $\theta$. Tests that vanish identically at the chosen $c$ still do so throughout the public box by the boundary choice.

Take a nonnegative smooth subdensity of the Gaussian supported in the private box with mass $\delta>0$. One integration by parts in that coordinate bounds its contribution to $\chi_i(r\theta)$ by $O(1/r)$ uniformly for the indicated public sites and directions. The rest has mass $1-\delta$. For $r$ on a compact interval in $(0,\infty)$ the modulus of the contribution is strictly less than $\delta$, because the phase is nonconstant on an open subset of the subdensity. Shrink to compact boxes and direction neighbourhoods with the derivative bounds intact to get a uniform gap.

A finite cover of the unit sphere gives the promised list of public boxes. Their positive fractions imply, for every fixed $\omega_0>0$ and some $c_0>0$,
$$
\prod_{i\notin D}|\chi_i(\omega)|\le \exp(-c_0N)\quad (\|\omega\|\ge\omega_0)
\tag{2}
$$
even after deleting any bounded set $D$ of sites.

For small frequencies expand $|\chi_i|^2$ using two independent private rows at the same $c_i$. The result is
$$
1-\omega^\top P(gg^\top)(c_i)\omega+O\big(\|\omega\|^3 P\|g\|^3(c_i)\big).
$$
After summing, the quadratic terms give at least $N\|\omega\|^2/2$ in magnitude and the absolute remainders are $O(N\|\omega\|^3)$. Deleting the marked sites changes the moment sums by at most $\widetilde O(1)$. Thus, for small enough fixed $\omega_0$, using $1+x\le e^x$ gives
$$
\prod_{i\notin D}|\chi_i(\omega)|\le\exp(-c_1N\|\omega\|^2)
\quad(\|\omega\|\le\omega_0).
\tag{3}
$$
On marked sites the absolute moments of the marks are $\widetilde O(1)$, including coincidences.

## Expansion near zero

For $\|\tau\|\le A\sqrt L$ with $A$ fixed, all $\chi_i(\varepsilon\tau)$ are uniformly close to one. Let $\kappa_{n,i}$ denote the cumulant of order $n$ at the site, defined by the formal logarithm of the moment series. Taylor expansion gives
$$
\begin{aligned}
\sum_i\log\chi_i(\varepsilon\tau)
={}&-\tfrac12\|\tau\|^2-\tfrac\varepsilon2\tau^\top M_C\tau\\
&+\sum_{j=1}^J
\frac{\varepsilon^j}{(j+2)!}\frac1N\sum_i
\kappa_{j+2,i}(\mathrm i\tau^\top g)
+\widetilde O(\varepsilon^{J+1}).
\end{aligned}
\tag{4}
$$
Indeed a remainder of size $\widetilde O(\varepsilon^{J+3})$ per site suffices. Finite absolute moments bound the Taylor remainders of the characteristic functions, and the logarithms are expanded about one. This uses no exponential moment of $g$. Exponentiate the terms after the leading Gaussian through order $J$.

To compute the factor from $U$, divide each row's tilted measure by $\chi_i(\varepsilon\tau)$, so it has mass one. The rows remain independent as complex measures. Under that product measure expand the moment of the marks as a sum over partitions of products of joint cumulants. For clarity, introduce formal variables $s_\alpha$ with $s_\alpha^2=0$ and take the logarithm of the tilted expectation of $\prod_\alpha(1+s_\alpha u_\alpha)$. This logarithm is a sum of single-site logarithms. Hence a coefficient for a block is zero unless all its indices agree. Exponentiating gives the partition formula, even when two distinct blocks have the same site. Each block has a Taylor expansion in $\varepsilon$ obtained from its site's tilted moments and reciprocal characteristic function. A singleton has constant term $Pu_\alpha(c_i)$. This proves the asserted label and power rules.

## Inversion

Convolve the signed law weighted by $U$ with a Gaussian of standard deviation $N^{-D_0}$. The change against $H$ is $\widetilde O(N^{B-D_0})$. The smoothed Fourier transform is integrable. On $\|\tau\|>A\sqrt L$, (2)–(3) with $\omega=\varepsilon\tau$ give an integral bounded by
$$
\widetilde O\big(e^{-c_2 A^2L}+N^{dD_0}e^{-c_0N}\big).
$$
Here $c_2>0$ is fixed. On the inner ball the smoothing multiplier differs from one by $\widetilde O(N^{-2D_0})$. Insert (4) and the mark expansion. Fourier inversion takes polynomials times $\exp(-\|\tau\|^2/2)$ to derivatives of $\phi_d$, hence to polynomials times $\phi_d$. The tails of these finitely many integrals are bounded by Gaussian tails times fixed powers of $L$.

Choose $D_0$ large compared to $B+q$, then $J$ with $(J+1)/2>B+q+1$, and $A$ large enough for the tails. The inverse-transform errors are uniform in $x$, and $\int |H|\le \widetilde O(N^B)$. This proves (1). $\square$

# RELATION TO MOTIVATION

This lemma is part of the proof of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]].

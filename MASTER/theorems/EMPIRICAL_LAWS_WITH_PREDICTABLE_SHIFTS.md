# STATEMENT

**Lemma 50.** This gives uniform estimates for the proofs of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] on scalar-free gradient architectures. All dimensions other than the number $n=N$ of sites are fixed. Write $b$ as in [[WIDE_ARCHITECTURE]], $\widetilde O$ for a bound with fixed powers of $b$ suppressed, $\nu=O_C(n^{-C})$ for all fixed $C$, and $h=n^{-1/2}$. Use $\mu$ for standard Gaussian measure on $\mathbb R^d$ and $P_n$ for the empirical measure of the site points. A semialgebraic description has fixed format if the numbers of polynomial tests and variables and the degrees have fixed bounds. Real coefficients can be arbitrary. Fixed-dimensional projections and Boolean operations a fixed number of times preserve fixed format by real quantifier elimination, as in the local integration argument of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]].


Generate $d$ independent columns $z_l^0$ of $n$ independent standard normals, in order. Before column $l$ have any fixed number of vectors $H_{lj}$ with empirical $L^2$ norms at most one, measurable in the preceding information. This permits independent auxiliary randomness and requires each new column to be independent of all the preceding information. Consider the shifted site points with columns
$$
          z_l=z_l^0+\sum_j \lambda_{lj}H_{lj},\qquad
                          |\lambda_{lj}|\le b^C h.                  \tag{1}
$$
The vectors here are those generated in the original process. They are held fixed while ranging over the shifts, which can even be chosen using the entire realization. Fix $C$ before applying the estimate.

Outside probability $\nu$, uniformly over (1) and all sets $E$ of any prescribed fixed format, one has
$$
        |P_n(E)-\mu(E)|\le
           \widetilde O\big(h\sqrt{\min(P_n(E),\mu(E))}+h^2\big).
                                                                    \tag{2}
$$
Consequently for any fixed-format functions $f$ bounded by $M$ in absolute value, meaning here that their level sets have uniformly fixed format,
$$
 |P_n f-\mu f|
    \le \widetilde O\big(h \min(\|f\|_{2,P_n},\|f\|_{2,\mu})+h^2 M\big).
                                                                    \tag{3}
$$
All site points are in a box of radius $\operatorname{poly}(b)$, with the power depending on $C$ and the number of vectors. Also, if $\lambda$ is restricted to any specified polynomial-size set of fixed shift tables satisfying (1), the estimate (2) holds simultaneously on those tables for any polynomial-sized list of additional fixed measurable tests of sets. The same conclusion for (3) on additional fixed bounded functions holds by the scalar Bernstein bound. The error coefficients in these assertions are allowed to depend on the prescribed powers and format.

# PROOF

## Independent points

Here are details of the uniform estimate for iid points. On $2n$ points the sets of the given format realize at most $n^{O(1)}$ subsets. For each polynomial test lift the points to their vectors of monomials up to the fixed degree. Tests then use homogeneous halfspaces in fixed dimension $D$, allowing equalities. The arrangement of $2n$ hyperplanes in coefficient space has at most $(1+2n)^{O(D)}$ faces of all dimensions. Indeed each supporting flat is specified by at most $D$ independent equations and on it the number of full-dimensional cells of the remaining arrangement is at most $\sum_{j=0}^D\binom{2n}j$ by adding hyperplanes one by one. Use the fixed Boolean combinations.

Use a second independent empirical measure $P_n'$ and swap each of the $n$ pairs of points independently with probability $1/2$. For each realized subset, conditional on these pairs the signed difference of counts has at most $n(P_n+P_n')(E)$ unit signs. Thus for every $u\ge 1$,
$$
   |(P_n-P_n')(E)|\le 4\sqrt{u(P_n+P_n')(E)/n}
$$
simultaneously except on probability $n^{O(1)}e^{-4u}$ by the exponential bound. For a set selected from the first sample, with conditional probability at least $3/4$ the second empirical probability is within $2\sqrt{\mu(E)/n}$ of $\mu(E)$ by Chebyshev. Combining the two bounds and solving the quadratic inequality gives
$$
     |(P_n-\mu)(E)|\le C_1\left(\sqrt{u\mu(E)/n}+u/n\right)
$$
with an absolute $C_1$. Thus failure on any set has probability at most twice the preceding exception, by selecting a violating set if present. The argument can use countable test lists. Indeed for each polynomial inequality one can approximate coefficients by rationals and move the threshold by a larger vanishing rational slack in the direction including or excluding equality as prescribed. This gives pointwise convergence on each fixed point and convergence in measure, including for constant polynomials. Use the resulting countable list with at most a fixed format enlargement for equality tests. Finally one may replace $\mu(E)$ in the bound by $P_n(E)$ upon increasing the constant, again by the quadratic inequality. Fixed additional tests need just a union bound.

## Uniformity in the shifts

For each fixed table of shifts the bound transfers by change of measure. In the original process let $v_l=\sum_j\lambda_{lj}H_{lj}$, of ordinary Euclidean norm at most $C_2 b^C$ deterministically. Change the measure by density
$$
                 \prod_l \exp\{-v_l^\top z_l^0-\|v_l\|^2/2\}.
$$
The predictable factors have conditional mean one, and the shifted columns are now iid standard normals. The second moment of the reverse density under this law is at most $\exp(d C_2^2 b^{2C})$ by successive normal integration. Apply Cauchy–Schwarz to the exceptional probability with $u$ a sufficiently large fixed power of $b$, then take a union bound over the prescribed polynomial-size list and also a mesh of spacing $n^{-6}$ on every shift. The additional fixed-function version follows by the same argument from the ordinary Bernstein estimate with $u$ as above.

For an arbitrary table, rounding to this mesh moves every point by at most $n^{-5}$ for large $n$, since every entry of an $H_{lj}$ is at most $\sqrt n$. Thicken and erode the given test set by $2n^{-5}$ using Euclidean balls, still at fixed format. The two new sets have Gaussian probabilities differing by $\widetilde O(n^{-5})$. Indeed the difference is contained in tubes around the zero sets of the nonzero defining polynomials. Apply the root and slicing proof of [[JOINT_INITIALIZATION_QUERIES]] on the box of radius $b$ and add the Gaussian tail. The constants in that proof are uniform in polynomial coefficients since the ratio estimate uses only degree and the finite polarization directions. Constant truth values can be removed from the tests. Now use the mesh estimate on the two sets sandwiching the desired count. This proves (2). The site box assertion follows from the Gaussian tail and (1).

For (3) integrate (2) over the positive and negative levels of $f$. For either probability $P$ the integral of $\sqrt{P(|f|>t)}$ up to $M$ is at most
$$
                  M/n+\sqrt{\log n}\ \|f\|_{2,P}
$$
for $n\ge2$, by splitting at $M/n$, using Cauchy–Schwarz with $dt/t$ above that point and integrating the squared norm by levels. This proves (3).

**Modulus extension.** For an additional fixed bounded function with Lipschitz constant $n^{O(1)}$ on the site boxes, use a finer polynomial shift mesh to obtain the same estimate with any prescribed additive $n^{-D}$. The same applies to functions given by fixed-format choices among polynomially Lipschitz branches, as follows. For an arbitrarily small position tolerance $\delta=n^{-D'}$, changed choices between the two shifts can occur only in the $\delta$-tubes of the finitely many nonzero polynomial tests. Their empirical mass by (2) is $\widetilde O(\delta+h^2)$, which suffices for (3) with the $h^2 M$ term. This argument can also use polynomially many parameter mesh points. In applications with changing polynomial tests one can instead impose unchanged branch labels as a fixed-format multiplier, as in the fixed-function corollary below.

## Fixed-function corollary

Allow a fixed number of auxiliary functions $F(z,p)$ with a fixed number of real parameters $p$ in polynomial boxes. Require bounds $\operatorname{poly}(b)$ on values and polynomial Lipschitz constants in $(z,p)$ on the boxes used. For each function allow an arbitrary fixed-format set $E$ as a multiplier. Then
$$
             |(P_n-\mu)(\mathbf1_E F)|\le\widetilde O(h)
$$
simultaneously for all the parameters and sets, taking zero outside the site box. To see this, take a polynomial-size parameter mesh with value error $O(n^{-2})$ and a level mesh of spacing $n^{-2}$. In the independent-points proof add the intersections of $E$ with each of the fixed level sets on these meshes. Their number of patterns remains polynomial on the combined sample. Use the change of measure for a sufficiently fine shift mesh. For passing to arbitrary shifts, thicken and erode $E$ and the box as above and use the Lipschitz bound for the values, or first sum the mesh level estimates to recover the values. The empirical change on the boundary tubes costs $\widetilde O(h^2)$. This proves the corollary, including arbitrary fixed sums of the displayed functions.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

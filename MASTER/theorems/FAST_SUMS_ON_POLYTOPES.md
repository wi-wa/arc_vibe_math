# STATEMENT

**Lemma 18.** The conclusions of [[FAST_SUMS_ON_BOXES]] hold when the box of each term is replaced by an arbitrary Boolean combination of $\operatorname{poly}(b)$ affine rational inequalities in its own fixed number of coordinates. Coefficient bit lengths are $\operatorname{poly}(b)$. This includes equality and strict or non-strict tests.

# PROOF

## Proof

Within the unit cube subdivide the arrangement into full-dimensional rational simplices with disjoint interiors. Lower-dimensional boundaries have probability zero for the ideal batch, even when the same tuple is used in many terms. Constant tests are evaluated before subdivision. The number, sizes and construction costs are polynomial in $b$. For example, insert the hyperplanes successively and retain full-dimensional intersections with the two half-spaces by testing the vertices of each bounded polytope. Enumerate the vertices by solving all nonsingular systems of a dimension's worth of tight inequalities and checking feasibility. Full dimension is equivalent to existence of affinely spanning vertices. At insertion the number of split cells is at most the number of full-dimensional regions on the new hyperplane, so the dimension recursion gives the polynomial count. Coincident planes cause no splits. Triangulate each retained polytope by taking cones from the average of the vertices to triangulated facets, recursing on faces in their affine spans. Distinct facets are found from the defining inequalities and their incident vertices. Fixed dimension and rational linear algebra give the bit bounds. Select signs by testing an interior point.

### Smooth pieces of a simplex

Work with a single monomial and simplex. Write its barycentric coordinates as $t_0,\ldots,t_d$, so $t_i\ge0$ and $\sum t_i=1$. Let $\rho$ and $p$ be as in [[FAST_SUMS_ON_BOXES]]. With $\alpha=1/(3(d+1))$ the functions
$$
\chi_j(t)=\rho(t_j/\alpha)\prod_{i<j}\big(1-\rho(t_i/\alpha)\big)
$$
sum to one on the simplex, by telescoping and $\max t_i\ge1/(d+1)$. For a piece indexed by $j$ use coordinates $t=(t_i)_{i\ne j}$ and $t_j=1-\sum_{i\ne j}t_i$. The ambient point is $x=x_j+Vt$, where $x_j$ is the $j$th vertex and the columns of $V$ are the other vertices minus $x_j$. It is an invertible rational matrix with entries of modulus at most one.

Multiply $\chi_j$ by the telescoped cutoffs from the box lemma for $[0,1]$ in each independent coordinate $t_i$. The resulting products are supported inside the simplex, because $\chi_j$ vanishes for $t_j\le\alpha$. The discarded set has ambient measure $O_d(2^{-b})$ since $|\det V|\le d!$. Include the monomial evaluated at $x_j+Vt$ in each product. The periodic extension in $x$ is $C^p$, as the support is compact in the interior of the simplex. We have $\operatorname{poly}(b)$ functions per original term. Each is supported where $t_i$ lies in a known interval of length $w_i\le1$. Define
$$
T=V\operatorname{diag}(w_i),\qquad v=|\det T|.
$$
The enclosing parallelepiped has volume $v$. The function is bounded by one. In the $t_i$ direction the bound on its $q$th derivative for $q\le p$ is $(D_0/w_i)^q$ for some $D_0$ polynomial in $p$ and the monomial degree, with dimension-dependent constants. For the monomial use direct differentiation, since all coordinates $x$ lie in $[0,1]$ wherever a differentiated product can be nonzero. The other factors obey (1) of the box lemma or its constant-scale analogue. Apply the product rule.

For $v<1/N$ use the small-box procedure with the supporting parallelepiped intersected with the cube, described by rational affine tests. The feasibility program now has the ordinary constraints $0\le A'_{j_\ell}s+B'_{j_\ell}-n_\ell<1$ and the affine tests on these fractional parts. It still has fixed dimension. At a given column the rounded inputs are independent uniform dyadics on the grid of mesh $2^{-h}$, since the offsets $B'$ are independent and uniform there. The hit probability is at most $v+O_d(2^{-h})$. Indeed each grid point counts the volume of its grid cube. Extra volume lies within $\sqrt d\,2^{-h}$ of one of a bounded number of hyperplanes. The volume of such a slab in the cube is $O_d(2^{-h})$ by slicing along a largest normal component. This proves the required count bound without a condition number assumption on $V$.

### Fourier estimates and implementation

For $v\ge1/N$ the Fourier coefficient at $n\in\mathbb Z^d$ has modulus at most
$$
 v\min\left(1,\left(\frac{D_0}{2\pi\|T^\top n\|_\infty}\right)^p\right)
$$
with the first bound used at zero. Change variables to $t$ and integrate by parts $p$ times in a coordinate attaining the maximum. There are no boundary terms. For $R\ge1$ there are at most $(2R+d)^d/v$ integer $n$ satisfying $\|T^\top n\|_\infty\le R$. The unit cubes centred at these integer points have disjoint interiors, and after applying $T^\top$ they have volume $v$ each and fit in the box of side $2R+d$. Taking $R=C D_0$ with $C$ large, dyadic shells and $p\ge d+2$ give uniform truncation error $O_d(R^d 4^{-p})$. The number of retained modes is $\operatorname{poly}(b)/v$, as needed. In particular arbitrary orientations and small angles cost no extra factor depending on $N$.

Enumerate these modes by bisecting integer ranges and testing feasibility in fixed dimension as in [[FAST_SUMS_ON_BOXES]]. The initial bounding ranges have polynomial bit length by rational inversion of $T^\top$. Bisect one coordinate at a time, padding shorter ranges. Disjoint nonempty boxes per level are bounded by the final deterministic mode count, and there are $\operatorname{poly}(b)$ levels. Sorting and compaction give the claimed uniform work.

At any retained frequency the integrand is a polynomial times $e^{2\pi i\lambda\cdot t}$ with rational $\lambda$, times a constant phase, on each of a bounded number of rational polytopes in $t$. This follows by splitting the transition ramps into their polynomial intervals. Integrate in one coordinate between rational affine bounds in the others. Such fibre intervals follow by grouping the defining inequalities into upper and lower bounds, comparing each pair, and selecting the active maximum and minimum with a fixed tie rule. The projections are again rational polytopes. For zero frequency in this coordinate use polynomial antiderivatives. Otherwise integration by parts on each monomial gives polynomials times endpoint exponentials, with coefficients involving powers of $(2\pi i\lambda_i)^{-1}$. Substituting the affine endpoints leaves rational frequencies and phases. Recurse for the fixed dimension. This gives polynomially many terms of polynomial bit length apart from phases and powers of $\pi$. Nonzero rational divisors are at least $2^{-\operatorname{poly}(b)}$. Reducing phases modulo one turn and using the elementary series gives any polynomial precision with polynomial guard bits and bit cost.

Finally all inverse matrices and cutoff derivatives have magnitude at most $2^{\operatorname{poly}(b)}$, so the same choice of polynomially large seed precision controls movement in $x$. The large-mode sum uses exactly the same frequency binning, Taylor expansions and ordinary Fourier transforms as the box lemma. The count and overflow analyses and conditioning on a successful trial apply unchanged. This proves the lemma.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

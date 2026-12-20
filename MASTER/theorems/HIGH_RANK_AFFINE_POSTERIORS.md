# STATEMENT

**Lemma 32.** We extend [[AFFINE_LATTICE_POSTERIORS]] to the rank and polylogarithmic exception bound of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]]. Two additional steps keep the per-query work polylogarithmic. A bounded random correction computes a Fourier inversion coin using only a few site lookups. A table for a fixed observation matrix handles intermediate lattice spacings in the conditional Gaussian proposal.

Write $b=\lceil\log_2(N+1)\rceil^2$, let $\nu$ stand for an error $O_C(N^{-C})$ for every fixed $C$, and let $\widetilde O$ allow polynomial factors in $b$. We count operations on polynomial-bit data in $b$. Individual query costs below count indexed reads. In uniformly printed circuits use batched reads by sorting with the stored arrays. In particular, $L\ge N^2$ calls take $\widetilde O(L)$ total work including preprocessing. We also give separate preprocessing bounds.

# PROOF

## High rank lattices

This strengthens [[AFFINE_LATTICE_POSTERIORS#Inverse lattice decomposition|Inverse lattice decomposition]]. We can take a polylogarithmic bound on the total weight discarded. The resulting rank grows at a rate small enough that algorithms exponential in the rank times its logarithm can be used in preprocessing.

Throughout, $b=\lceil\log_2(N+1)\rceil^2$ and $\widetilde O$ allows fixed powers of $b$. For real $t$, let $\|t\|_{\mathbb T}$ be distance to the nearest integer.

Fix $D,C>0$, a desired exponent $H_0>0$, and an arbitrarily small constant $\kappa>0$. Take $n=\widetilde O(N)$ integer vectors $a_i\in\mathbb Z^d$ with $d\le b$, of polynomial-bit height in $b$, and rational weights $N^{-C}\le p_i\le1$ of polynomial bit length in $b$. Assume that all principal minors of $\sum_i p_i a_i a_i^\top$ are at most $N^C$. This holds after increasing $C$ for any polynomially bounded integer vectors in fixed dimension.

In $\widetilde O(N^2)$ bit work and uniform printing we can discard indices of total weight $\operatorname{poly}(b)$, and write the remaining vectors as
$$
                          a_i=A v_i,\qquad v_i\in\mathbb Z^r
$$
for an integer matrix $A$, where the $v_i$ generate $\mathbb Z^r$ and
$$
                         r\le \kappa\frac{\log N}{\log b}.
$$
The entries of $A,v_i$ are polynomially bounded in $N$. If all remaining vectors vanish use $r=0$. Otherwise write
$$
                  M=\sum_i p_i v_i v_i^\top,\qquad
                  E(\theta)=\sum_i p_i\|\theta\cdot v_i\|_{\mathbb T}^2 .
$$
Then
$$
\begin{aligned}
                v_i^\top M^{-1}v_i&\le b^{-H_0}\quad\text{for every }i,\\
                u^\top Mu&\ge b^{H_0}\quad(0\ne u\in\mathbb Z^r),\\
                \prod_{j=1}^r M_{jj}&\le N^{C'}
\end{aligned}                                                        \tag{1}
$$
for a fixed $C'$. Further, every $\theta\in\mathbb R^r$ with $E(\theta)\le b^D$ admits $u\in\mathbb Z^r$ such that
$$
             |(\theta-u)\cdot v_i|<1/4 \quad\text{for every }i,\qquad
                   E(\theta)=(\theta-u)^\top M(\theta-u).             \tag{2}
$$
Such $u$ is unique since the $v_i$ span. The use of an arbitrary integer translate makes (2) invariant under a unimodular change of lattice coordinates.

We can increase the exponents $C,D,H_0$ to integers and decrease $\kappa$ to a rational constant when needed. We work for all sufficiently large $N$. As in [[AFFINE_LATTICE_POSTERIORS#Inverse lattice decomposition|Inverse lattice decomposition]] use the largest dyadic power at most $p_i$ in the construction, increasing $C$ by a constant. Returning to the original weights only increases the matrix and energy, by at most a factor two. The product of diagonal entries changes by at most $2^r$, the discarded weight by at most two, and (1) and (2) follow with the same thresholds. Below the working weights are the dyadics.

### Arithmetic with a slowly growing number of coordinates

We use the deterministic integer linear feasibility theorem of Kannan in the form stated in [Bennett, Theorem 1.1](https://home.cs.colorado.edu/~hbennett/notes/lattice-alg-IP.pdf). For $q$ integer variables and total input length $L$, the bit time is $q^{O(q)}L^{O(1)}$. In our bounded searches a point can be recovered by coordinate bisection. We also use polynomial-time Hermite and Smith form algorithms as in [Kannan and Bachem](https://epubs.siam.org/doi/10.1137/0208040). In particular a basis of a primitive integer sublattice has an integer left inverse and can be completed to a unimodular matrix, with these operations taking polynomial time in the input length.

A bounded rational system of $\operatorname{poly}(b)$ linear inequalities with $q\le b$ real and integer variables can be tested in $b^{O(q)}$ bit work for polynomial bit length per coefficient. For the real variables, project by taking nonnegative linear combinations of inequalities cancelling their coefficients. By the elementary linear inequality alternative, all resulting inequalities describe the projection. It suffices to use the extreme points of the cancelling combinations normalised to sum one. Each uses at most one more than the number of real variables as its support size, by linear dependence. Enumerating the supports and solving gives $b^{O(q)}$ rational inequalities, to which we apply integer feasibility. With integers fixed, a feasible real point can be found by enumerating full-rank systems of active constraints of the original bounded polytope. Bounds of $2^{\operatorname{poly}(b)}$ on each variable suffice by Cramer's rule in the small systems. We use strict inequalities only on integer expressions after clearing denominators. A disjunction of $b^{O(q)}$ such tests stays within the same bound. The time bound also permits $b^{O(q)}$ inequalities supplied directly to a test **without** further real-variable projection. Any fixed polynomial overhead for conversion of these local computations to uniformly printed Boolean circuits is absorbed into the absolute coefficient of $q$ in the exponent.

We give a basis construction used with a positive definite rational Gram matrix $M$ on $\mathbb Z^r$. There is a unimodular $U$ obtainable in $b^{O(r)}$ bit work for which
$$
                  \prod_j (U^\top M U)_{jj}
                                \le (C_1 r)^{C_1 r}\det M .          \tag{3}
$$
Here and below $C_1$ may be replaced by an absolute larger constant. In the norm induced by $M$, let $\lambda_j$ be the least radius containing $j$ independent lattice vectors. Select these independent vectors greedily, giving nested subspaces with an adapted orthonormal coordinate system. In these coordinates the open box of half lengths $\lambda_j/\sqrt r$ contains no nonzero lattice vector. A vector whose last nonzero coordinate is $j$ would be shorter than $\lambda_j$ and outside the preceding span. The translates by the lattice of the open half box are therefore disjoint, proving
$$
                       \prod_j\lambda_j\le r^{r/2}\sqrt{\det M}.
$$
Build a lattice basis successively, keeping its prefix primitive. Project off the span of the prefix. In the quotient lattice take a primitive vector of length at most $4\sqrt r$ times the shortest length. Such a vector is found by rational diagonalisation of the projected quadratic form and integer feasibility. Test simultaneous bounds on the absolute linear forms in this diagonalisation, with each bound a dyadic approximation from above within a factor two to the trial radius divided by the square root of the positive coefficient. Exclude the zero integer vector by a coordinate disjunction. Use dyadic trial radii in increasing order over the polynomial bit range given by the Gram entries and determinant. The first success has length at most $4\sqrt r$ times the minimum, and taking the primitive part in quotient coordinates can only shorten it. The quotient minimum at step $j$ is at most $\lambda_j$. Lift to a lattice vector and subtract earlier basis vectors in reverse order to make all Gram–Schmidt coefficients against the prefix at most $1/2$ in absolute value. Its squared length is now at most $O(r^2)\lambda_j^2$. Multiplying these estimates proves (3). The reduced columns have polynomial bit lengths by the norm bounds, the original Gram entries and a lower bound on its smallest eigenvalue from its determinant. Recompute the unimodular completion from the current short prefix each time. The projection and all intermediate rational Gram matrices then have polynomial bit lengths by the same minor bounds.

### The outer operation

Let $P=b^D,\ P_*=b^{D+2}$. Choose $\eta=b^{-H}$ for a large fixed integer $H\ge H_0$ to be specified. Use the following two operations.

* **Pruning.** On any integer list use independent ambient coordinate rows on its real span, writing $v_i$ for those projected coordinates. Delete any index of leverage $v_i^\top M^{-1}v_i>\eta$, recompute the span and repeat until no such index remains.
* **Normalisation.** Express the surviving vectors in a basis of their generated integer lattice, and apply (3) by $v_i\mapsto U^\top v_i$. All changes of full-rank coordinates preserve leverage. A normalised list has an integer map back to the original ambient vectors.

At a deletion preserving rank in a fixed projection, the determinant multiplier is $1-p_i v_i^\top M^{-1}v_i$, so the log determinant decreases by at least $p_i\eta$. At positive rank the determinant is at least $N^{-Cr}$ by an integral nonzero minor and Cauchy–Binet. An upper bound $2^{\operatorname{poly}(b)}$ suffices at each restart after a rank drop. Thus for polynomial-bit inputs and at most $b+1$ coordinates, pruning costs a total weight $\operatorname{poly}(b)$ including rank drops. Each scan and deletion has cost $\widetilde O(N)$. These scans can use tree sums of dyadic matrix entries. For the long-list lattice basis computation use tree merges of Hermite bases on at most $2(b+1)$ columns, projecting to independent rows on a deficient span. The basis entries have polynomial bit lengths by the index bounds from minors of the original vectors of each subtree and by the rational linear relations recovering the other coordinates. The remaining operations on a normalised basis of rank $r$ cost $b^{O(r)}$.

On any list of leverage at most $\eta$, a nonzero integer $u$ has some nonzero integer $u\cdot v_i$, hence $u^\top Mu\ge1/\eta$. The norm bound applies to every nonzero point of any integer sublattice as well. Packing half boxes as above gives, for any integral $r\times l$ matrix $Z$ of rank $l\ge1$,
$$
                       \det(Z^\top M Z)\ge (l\eta)^{-l}.              \tag{4}
$$
Take $Z=I$ for the full determinant. We keep the potential
$$
                             \Psi=\frac{\det M}{(8P_*)^r},
$$
using value 1 in rank zero. Initially prune, then normalise. Before the first normalisation the determinant in the final independent projection is at most $N^C$ by the hypothesis and positive semidefinite ordering. Normalising divides this by the square of the lattice index in those integer coordinates. Thus initially $\Psi\le N^C$. At any stable state of rank $r\le b$,
$$
                    \Psi\ge b^{(H-D-4)r}                              \tag{5}
$$
for large $b$. A stable state means one just after pruning and normalisation. We show that every outer operation at least halves $\Psi$. Thus stable ranks are at most $C\log N/((H-D-4)\log b)$, and the same bound is known before running (3), since the Hermite basis computation is polynomial in the bit length per small merge and (3) preserves the determinant. These arguments also rule out a first jump beyond $b$, since rank can increase by at most one at a step and initial rank is at most $b$.

At a stable state with $\Psi\le N^C$ the last two bounds and (3) show
$$
              \det M\le N^{C+1},\qquad \prod_j M_{jj}\le N^{C+2}      \tag{6}
$$
by choosing $H$ sufficiently large depending on $C,D$ and the absolute constant of (3). The individual diagonal entries are at least $1/\eta$, so the $v_i$ have polynomial size by the weight bound or leverage. Each row of the map $A$ back to the input is an integer linear form on these $v_i$, of squared $M$-norm at most $N^C$ by hypothesis. Its entries are polynomial in $N$ too. Indeed the diagonal entries of $M^{-1}$ are bounded by $(\prod_j M_{jj})/\det M$, by cofactors and $M_{jj}\ge1$. We may recompute $A$ at each step by solving with an independent list of $r$ current vectors. This avoids repeated accumulation of bit lengths.

The search proved below has either of two outcomes on a positive-rank stable list.

1. It establishes (2) at energy $P$ for that whole list.
2. It discards indices of total weight $\operatorname{poly}(b)$ and exhibits $\theta\in[-1/2,1/2]^r$ and nearest integers $m_i$ to $\theta\cdot v_i$ on the remainder, with
$$
                      \sum_i p_i(\theta\cdot v_i-m_i)^2\le P_* .       \tag{7}
$$
No $u\in\mathbb Z^r$ has $m_i=u\cdot v_i$ on all indices of this remainder.

In the second case append $m_i$ as an extra coordinate, prune and normalise at the **same** leverage threshold. The lift entries have polynomial size by (6). Let $r-l$ be the real rank of the old coordinates after these losses, and $j\in\{0,1\}$ indicate whether the new coordinate is independent of the surviving old ones. Take a primitive basis $Z$ for the $l$ old integer directions annihilating the survivors, and a complement $U$ making $[U,Z]$ unimodular. The surviving old vectors have last $l$ coordinates zero in the transposed change of coordinates. Their weighted matrix in the first $r-l$ coordinates is bounded above by the Schur complement of $Z^\top M Z$ in the old transformed matrix. To see this, minimise its quadratic form over the last $l$ variables and use that the surviving contribution is independent of those variables. The determinant in the surviving old coordinates is therefore at most
$$
                       \frac{\det M}{\det(Z^\top M Z)}
                                    \le \det M\,(l\eta)^l .
$$
Use factor one at $l=0$. If $j=1$, the appended coordinate multiplies this by at most $P_*$ by the least-squares Schur complement and (7). If $j=0$, projection to the surviving old coordinates is injective on the new real span. Normalisation divides the determinant in the chosen projections by the square of an integer index. Consequently the potential multiplier is at most
$$
                              (8P_* l\eta)^l\,8^{-j}.                 \tag{8}
$$
It is at most $1/2$ for $l+j>0$.

If $l=j=0$, an index of at least two again suffices. In index one, $m_i=u\cdot v_i$ on the final survivors for some integer $u$ because their old vectors generate $\mathbb Z^r$. Write $M_s$ for the surviving matrix in old coordinates. If $\det M_s>\det M/2$, then $M_s\succeq M/2$, since all eigenvalues relative to $M$ are at most one. Thus (7) gives $(\theta-u)^\top M(\theta-u)\le2P_*$, and by leverage
$$
                         |(\theta-u)\cdot v_i|\le\sqrt{2P_*\eta}<1/4
$$
on **every** old index. The nearest integers on the search remainder would all be $u\cdot v_i$, contradicting its guarantee. This proves the factor $1/2$ in every case. There are $O(\log N)$ outer operations by (5).

### A small summary of a sublist

We now give the search, including its cost for weights much smaller than $1/N$. Fix a stable list satisfying (6). First consider a sublist whose size is $\operatorname{poly}(b)$ or a small power of $N$. Choose two tolerances $\tau,\sigma$ with
$$
                \tau=b^{-F},\qquad 0<\sigma\le1/4,\qquad
                     \tau\le \sigma b^{-3} ,
$$
where $F\ge F_0$ and $F_0$ is a large integer. The summary selects a set $J$ of $O(\log N)$ indices. For $\theta\in[-1/2,1/2]^r$ on which the residues of those indices are at most $\tau/b$, it gives integer linear formulas for **all** nearest integers on the sublist in terms of the selected integers, certifying all residues at most $\sigma$.

As in [[AFFINE_LATTICE_POSTERIORS#Inverse lattice decomposition|Inverse lattice decomposition]], let the selected integers $m_i$ be constrained by
$$
         \theta\in[-b,b]^r,\quad m_i\in\mathbb Z,\quad
                         |\theta\cdot v_i-m_i|\le\tau,\quad i\in J.
$$
Represent all integer points of the real span of the feasible $m_J$ as $Bz,\ z\in\mathbb Z^k$, using a basis of that primitive lattice. Let $K$ be the full-dimensional real polytope in $(\theta,z)$ given by the box and the substituted inequalities, allowing real $z$. It is bounded, centrally symmetric and contains zero in its interior. The integer components of mixed points span $\mathbb R^k$, with mixed meaning $z$ integral and $\theta$ real. Its selected lift map $B$ has an integer left inverse.

Call a sublist index admissible if some integer row $L_i$ satisfies
$$
                \sup_{(\theta,z)\in K}|\theta\cdot v_i-L_i z|
                                                      \le b\sigma .  \tag{9}
$$
This is a test on the whole continuous polytope. If it succeeds the desired residue and nearest-integer claims hold on all mixed points of $K/b$, including every $\theta$ with the required small selected residues and frequency box constraint. Indeed its actual selected integers are feasible in the original system and hence represented by an integer $z$. The tighter constraints place $(\theta,z)$ in $K/b$. Substitute the integer left inverse of $B$ in $L_i z$ for linear formulas in the selected integers.

Start with $J$ empty. Insert any failing index and recompute $B,K$ until all pass. We prove termination using the continuous-volume potential
$$
                      \Phi=b^{4k}\operatorname{vol}_{r+k} K.
$$
After adding a new integer lift, suppose the surviving old $z$'s span dimension $k-l$. Choose unimodular integer coordinates in which the lost $l$ coordinates vanish on this span. Write $s=r+k$. The central section of $K$ along the surviving coordinates has volume at most $s^l\operatorname{vol}_s K$. For $l>0$, the projection of $K$ to the lost coordinates contains a simplex with zero and $l$ independent integer projected points as vertices. Its volume is at least $1/l!$. Taking its lifted vertices and the central section, convexity and integration over the simplex give full volume at least central volume divided by $\binom{s}{l}l!$. In detail, a point with sum of nonzero barycentric coefficients $t$ carries a section containing a translate of $1-t$ times the central section, with volume factor $(1-t)^{s-l}$. This yields the stated factor.

If the new lift remains independent of the surviving integer coordinates, let $j=1$. Integration in the new coordinate multiplies the section volume by $2\tau$, since the span is the full product in the remaining variables. If $j=0$, the lift equals a rational linear form of the surviving coordinates. Requiring its integrality restricts the surviving lattice by some index $I\ge1$, so in the new basis coordinates the volume is at most the section volume divided by $I$, further restricted by the new inequality. This follows by using the determinant $I$ of the projected new lattice basis in the surviving coordinates. Earlier lift coordinates are already primitive coordinates on their old span, so these are exactly the lattice changes in the summary. In either case the ratio is at most
$$
                    \frac{\Phi_{\rm new}}{\Phi}
                           \le (s/b^4)^l (2\tau b^4)^j .              \tag{10}
$$
This is below $1/2$ for $l+j>0,\ s\le b$. It costs a factor at most $b^{-F+5}$ whenever $j=1$.

In the remaining case $l=j=0$, if $I\ge2$ we already have the factor $1/2$. For $I=1$ the new linear form $L$ is integral in the old $z$. Since (9) failed, the linear functional $\theta\cdot v_i-Lz$ has maximum $a>b\sigma$ on $K$, using symmetry. Its slab of absolute value at most $\tau$ occupies at most $2s\tau/a$ of the volume. In fact from each section in the slab to the farther of the two extreme points of this functional lies a cone of height in functional values at least $a$, so the section density in these values is at most $s\operatorname{vol}_s K/a$. This again gives the required factor $1/2$.

For the lower bound, the central $z=0$ section contains the box
$$
                       |\theta_j|\le \frac{\tau}{r\sqrt{M_{jj}}}
$$
because $|(v_i)_j|\le\sqrt{\eta M_{jj}}$ by leverage. The simplex argument using $k$ independent integer components shows the full volume is at least $s^{-k}$ times this central section volume. Consequently, up to $s\le b$,
$$
            \Phi\ge b^{-(F+1)r}N^{-(C+2)/2},\qquad
            \Phi_{\rm initial}=(2b)^r .
$$
The initial-to-final ratio bounds the number of insertions by $O(\log N)$ whenever $r=O(\log N/\log b)$ and the exponents are fixed. If there have been $h$ insertions with $j=1$, (10) gives
$$
                   k\le h\le
                \frac{(F+3)r+(C+2)\log N/(2\log b)}{F-5}.             \tag{11}
$$
The bound rules out a first rise to $s=b$. By increasing $F_0$ and then $H$, $r+k$ is at most $\rho\log N/\log b$ for an arbitrarily small desired constant $\rho>0$. The exponents used below have $F$ in a fixed finite interval above $F_0$.

To implement (9), enumerate the vertices of $K$ by full-rank active subsets, then use integer feasibility on the $k$ entries of $L_i$, with one pair of linear bounds for each vertex. There are $b^{O(r+k)}$ vertices. An admissible row is bounded by $2^{\operatorname{poly}(b)}$, by evaluating on $k$ independent feasible integer components of $K$ and solving for the row. After an insertion, use the mixed linear tests above to find independent feasible $(z,m_{\rm new})$'s spanning their real span, testing the annihilator of the previous span for a nonzero integer coordinate pairing. Map back into the original selected integer coordinates and recompute the primitive basis and left inverse from those. All selected coordinates have polynomial size in $N$ by the frequency box and (6), so minor bounds and the polynomial-time integer operations give polynomial bit lengths at every step. The size of $K$'s description before vertex enumeration is $\operatorname{poly}(b)$. Thus each individual test or basis update costs $b^{O(r+k+1)}$ in bit work and printing. The constants multiplying $r+k+1$ can be taken independent of $F,H$, allowing additional factors $\operatorname{poly}(b)$ depending on those fixed exponents. Indeed the constraints number $O(r+|J|)$, and all tolerances are specified with $O((F+H)\log b)$ bits. Bound (11) and (5) permit the cost to be at most $N^\delta$ for any chosen fixed $\delta>0$ by taking $F_0,H$ large enough.

### Combining summaries and detecting a nonlocal lift

Use a fixed-height tree with branching at most $\lceil N^\delta\rceil$ and that many indices in each bottom block, for a small fixed $\delta$, for instance $1/10$. A fixed height depending only on $\delta$ suffices for $n=\widetilde O(N)$. At the bottom use the preceding summary on the actual active indices of the block with $F=F_0,\ \sigma=1/4$. At each higher level use it on the union of the selected indices of the children. Use
$$
                \sigma_{\rm parent}=\tau_{\rm child}/b,\qquad
                F_{\rm parent}=F_{\rm child}+4 .
$$
All nodes at a fixed height use the same parameters. For any $\theta$ in the frequency box with the required small selected residues at a parent, all child summaries apply. Moreover the child selected integers are given by integer linear functions of the parent selected integers. By substitution the nearest integers at all active indices in the subtree are integer linear functions of the selected integers and their residues are at most $1/4$.

We store a quadratic form at each node, in addition to its selected data. With $m$ the vector of its selected integers, it is the form
$$
                 Q(\theta,m)=\sum_{\rm active\ in\ subtree}
                            p_i(\theta\cdot v_i-L'_i m)^2,             \tag{12}
$$
where $L'_i m$ are the recursively substituted lifts. At bottom nodes compute by summing individual terms. At higher nodes substitute into the child quadratic forms and add. Actual lists of interior lift rows are unnecessary after constructing the node. The fixed depth and integer substitutions ensure polynomial-bit entries with common dyadic denominator. The weights are the original working weights of active indices even when their remaining capacities below are smaller.

At the root let $\tau_*$ be its tolerance, and $m=Bz$ its selected coordinates. Assume the active $v_i$ have full rank $r$. On mixed points of the root $K/b$ with $\theta\in[-1/2,1/2]^r$, (12) computes the exact active energy. We test that their nearest lift vector is not an integer linear form of the active $v_i$. The form $Q(u,Bz)$ has positive definite quadratic part in $u$. Its minimum over real $u$ is a nonnegative rational quadratic form of $z$, attained at a rational linear function $u_*(z)$. The failure of an integer linear representation is exactly the disjunction of a positive minimum and a noninteger coordinate of $u_*(z)$. The first is a disjunction of nonzero linear forms by rational square decomposition. The second uses an additional integer variable strictly below the given coordinate and strictly above that coordinate minus one. All these tests have only integer variables in the strict comparisons.

For the energy condition decompose $Q(\theta,Bz)$ into at most $r+k$ squares $d_j R_j(\theta,z)^2$ by rational symmetric elimination, with $d_j>0$. For each impose $|R_j|\le T_j$, where $T_j$ is a dyadic power between $\sqrt{P/d_j}$ and twice that value. These tests include all points with $Q\le P$ and ensure $Q\le4(r+k)P\le P_*$. A successful mixed feasibility test gives (7) with no integer linear representation on the active sublist. The full list of nearest integers can be computed then directly from $\theta$ in one scan. On failure the root selected set is a certificate. Any $\theta$ with active energy at most $P$ whose active nearest integers do not have an integer linear representation must have some root selected residue greater than $\tau_*/b$. For this assertion take $\theta$ in the frequency box. At ties for a nearest integer either choice is allowed, since on the small-residue region of the certificate all nearest integers are unique.

### Packing, cost and parameter choices

Give each index capacity $p_i$, initially all active. Before a search round, let $M_a$ be the matrix on the active list with original weights. Until the stopping threshold below is exceeded we have $M_a\succeq M/2$. For a nonempty certificate $J$ subtract from every capacity in $J$ the minimum remaining capacity $w_J$ in that set. Deactivate each exhausted index. Stop with a gap conclusion if the sum of the $w_J$'s exceeds
$$
                               P b^2/\tau_*^2.                        \tag{13}
$$
An empty certificate also gives a gap conclusion. A successful mixed test stops with (7), discarding only exhausted indices. Before the threshold is exceeded total exhausted weight is at most $O(\log N) P b^2/\tau_*^2$ by summing the charges. Choose $H>D+2F_*+10$, where $F_*$ is the root exponent. Each deleted $v_i v_i^\top\preceq\eta M$, so these losses indeed give $M_a\succeq M/2$ at every required search round.

To prove the gap conclusion, suppose $\theta$ has energy at most $P$ on the entire stable list and violates (2). Translate by an integer vector to the frequency box. In every round the active nearest lifts must fail to be an integer linear form $u\cdot v_i$. Otherwise $(\theta-u)^\top M(\theta-u)\le2P$, giving absolute phases below $1/4$ on every original vector by leverage, a contradiction. Thus each encountered certificate contains a residue larger than $\tau_*/b$, ruling out an empty certificate. But the capacities give
$$
              (\tau_*/b)^2\sum_J w_J
                 \le\sum_J w_J\sum_{i\in J}\|\theta\cdot v_i\|_{\mathbb T}^2
                 \le E(\theta)\le P ,
$$
contradicting (13). Restoring all the temporarily exhausted indices proves (2) on the original stable list.

Each round deactivates at least one index unless it terminates. A tree node stores $\operatorname{poly}(b)$ bits, apart from the arrays of raw input indices at the bottom. Recomputing a node involves at most $O(N^\delta\log N)$ supplied indices. It takes $O(\log N)$ scans and updates, each with individual tests costing at most $N^\delta$ by the choices above, and polynomial-bit linear substitutions. The root test has the same individual cost. Thus construction or recomputation of one node costs $\widetilde O(N^{2\delta})$. Deactivating an index requires changing only one path. In uniformly printed circuits an addressed read or write along a path can use multiplexers over the entire array of the given level in $\widetilde O(N)$ gates. To retrieve a block of children, select among disjoint blocks of that size, with total size equal to the array length up to padding by a constant factor using a last partial block. This includes retrieval of a bottom block of raw indices. The same full-array bound applies to capacities. Only indices in $J$ can be exhausted in a round. Allocate $O(\log N)$ sequential updates per round and pad unused slots. The initial tree build and at most $n+1$ rounds with at most $n$ deactivations therefore take $\widetilde O(N^2)$ uniformly printed gates. Dummy cases and loops are padded to these deterministic bounds. All pruning scans and lattice operations of the outer loop also fit this bound.

Choose $\delta$ and the tree height first, then a sufficiently small $\rho$ for the integer tests and (3). Choose $F_0$ large for (11), and then $H$ large for (5), (6), (11), the prescribed $\kappa,H_0$, and the condition following (13). All are constants. At most $O(\log N)$ outer operations discard a total weight $\operatorname{poly}(b)$ including the pruning and certificate losses. Equations (1) and (2), the coordinate bounds and the stated cost follow.

## Combining the lattice estimates

### Label sums

There are $\widetilde O(N)$ independent sites with at most $b^{C_0-1}$ categorical labels each for a fixed $C_0\ge2$. Site $i$ has integer vectors $a_{ia}$ and polynomial-bit rational probabilities $p_{ia}$. Assume polynomially bounded vectors in fixed dimension $d$. More generally $d\le b$ and after subtraction of the most probable label at each site one can use the minor bounds of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]]. Denote the sum by $T=\sum_i a_{ia_i}$. Fix a polynomial-bit rational observation matrix $D$ with $\operatorname{poly}(b)$ rows.

In $\widetilde O(N^2)$ preprocessing we mark labels with total probability $\operatorname{poly}(b)$. For an initial product draw, retain the entire list of realised marked labels and the observation $DT$. With probability $1-\nu$ the list has size $\operatorname{poly}(b)$. The initial draw can be forgotten. One can then sample $T$ with the correct joint law with the retained data up to total variation $\nu$, at cost $\operatorname{poly}(b)$ per call. The same procedure returns a possible full lifted sum of ordinary labels in the representation below. Conditional on the retained data the error is bounded by $\nu$ plus a posterior tail probability on good lists. Averages of this tail probability and probabilities of bad lists are $\nu$. The result also holds with additional variables independent of the ordinary labels given the marked configuration. Only the aggregate posterior is claimed here.

Use the most probable label as zero, and mark all nonzero labels of probability below $N^{-C}$ for a sufficiently large fixed $C$. These have total mass at most one. Apply [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]] to all other nonzero differences $a_{ia}-a_{i0}$ with weights $p_{ia}$, marking its discarded labels. Use threshold exponents
$$
                 D_0=60+2C_0,\qquad H_0=400+10C_0 .
$$
Choose its rank coefficient $\kappa$ as small as needed later. The ordinary differences are $A v_{ia}$, with $v_{i0}=0$ and $v_{ia}\in\mathbb Z^r$. Write $e_i$ for the total marked mass at site $i$. Generate flags independently with probabilities $e_i$, and use the marked conditional distribution on flagged sites $H$. On unflagged sites the ordinary labels have probabilities $q_{ia}=p_{ia}/(1-e_i)$. We round the $q_{ia}$'s to a common dyadic grid with relative error $\nu$ on all positive probabilities, preserving the sum and zero probabilities. This is possible by the lower bound on positive ordinary probabilities and the base probability $p_{i0}\ge b^{1-C_0}$. One may also round $e_i$ and the marked conditional probabilities to dyadics of sufficiently high polynomial precision, changing the total law by $\nu$. Use relative precision on all positive entries and complements, possible for polynomial-bit rational inputs. Below we allow these roundings in the experiment. Returning to the original law changes the joint error by at most another $\nu$ by coupling. The observed sum satisfies
$$
       T=\sum_i a_{i0}+\sum_{i\in H}(a_{ia_i}-a_{i0})+A S,\qquad
                             S=\sum_{i\notin H}Y_i                   \tag{1}
$$
where $Y_i$ has values $v_{ia}$ and probabilities $q_{ia}$. We need the law of $S$ on the affine slice determined by $DA$ and (1). The case $r=0$ is immediate.

### Uniform estimates after marking

Denote by $\mu_i,\Sigma_i$ the mean and covariance of the ordinary law at each site. Define
$$
       \Sigma_0=\sum_i(1-e_i)\Sigma_i,\qquad
       M_0=\sum_{i,a\ {\rm ordinary}}p_{ia}v_{ia}v_{ia}^\top,
       \qquad E_0(\theta)=\sum_{i,a\ {\rm ordinary}}
                               p_{ia}\|\theta\cdot v_{ia}\|_{\mathbb T}^2 .
$$
For a realised $H$ write $\mu=\sum_{i\notin H}\mu_i,\ \Sigma=\sum_{i\notin H}\Sigma_i$, and
$E_H(\theta)=\sum_{i\notin H,a}q_{ia}\|\theta\cdot v_{ia}\|_{\mathbb T}^2$, over ordinary labels. These means and covariances can be obtained from stored totals by subtracting flagged records. The independent-copy variance identity gives
$$
                     b^{-C_0} M_0\preceq\Sigma_0\preceq 2M_0
$$
for large $b$, using the base-label margin to absorb rounding. Thus every $\Sigma_i$ has norm at most $b^{-H_0+C_0}$ relative to $\Sigma_0$, by the leverage bound in [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]].

Except for flag lists of probability $\nu$ the following properties hold.
$$
\begin{aligned}
        &|H|\le \operatorname{poly}(b),\\
        &(1-b^{-30})\Sigma_0\preceq\Sigma\preceq(1+b^{-30})\Sigma_0,\\
        &E_H(\theta)\ge b^{D_0}/4\quad\text{whenever }E_0(\theta)>b^{D_0}.
\end{aligned}                                                        \tag{2}
$$
The first bound follows by the exponential upper tail for independent indicators with expected sum $\operatorname{poly}(b)$. For the second, in any unit direction in the nominal metric the independent nonnegative contributions have expectation summing to one and individual bound $b^{-H_0+C_0}$. The exponential estimate for relative deviation $b^{-30}/2$ has failure at most $2\exp(-c b^{H_0-C_0-60})$. A $1/4$-net of size $9^r$ suffices for operator norm. For the last bound use a mesh of spacing $N^{-C'}$ on the fundamental frequency cube with $C'$ fixed large enough for energy errors at most one. This works by the polynomial size of the $v_{ia}$ and $r\le b$. The net has size $\exp(O(b^2))$. At any point with $E_0\ge b^{D_0}-1$ the independent site contributions to $E_H$ are bounded by one and have summed mean $(1+O(\nu))E_0$. The probability of a fall below half this mean is at most $\exp(-c b^{D_0})$. This proves (2).

On good lists take $\Sigma=LL^\top$ with $L$ the lower triangular Cholesky factor. Consequences of the lattice bounds are
$$
 \begin{split}
       &\max_{i,a}|L^{-1}v_{ia}|\le h,\qquad
                  h=2 b^{-(H_0-C_0)/2},\\
       &u^\top\Sigma u\ge b^{H_0-C_0}/2\qquad(0\ne u\in\mathbb Z^r),\\
       &\det L\le N^{C''}
 \end{split}                                                         \tag{3}
$$
for a constant $C''$. By cofactors, diagonal-product bounds and the determinant lower bound from (4) of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]], all these matrices and their inverses have polynomial-bit norm bounds. Use $|v|_0=(v^\top\Sigma_0^{-1}v)^{1/2}$, $B=b^2$ and $T_f=b^6$. Set $X_i=L^{-1}(Y_i-\mu_i)$ for unflagged sites. Then $|X_i|\le2h$ and their covariance matrices $C_i=L^{-1}\Sigma_i L^{-\top}$ sum to $I_r$.

### A bounded coin for point probabilities

For an integer $x$ with $|x-\mu|_0\le B$ let $z=L^{-1}(x-\mu)$ and
$$
        g(x)=\frac{\exp(-|z|^2/2)}{(2\pi)^{r/2}\det L}.
$$
We will produce a real random variable $W_x\in[0.9,1.1]$ with
$$
                  \mathbb E W_x=\Pr(S=x\mid H)/g(x)+O(\nu).            \tag{4}
$$
The mean is $1+o(1)$ uniformly. Also $\Pr(|S-\mu|_0>B/2\mid H)=\nu$. The variable uses only $\operatorname{poly}(b)$ operations and site lookups.

With bilinear complex products write
$$
      R_i(w)=\log\mathbb E e^{w\cdot X_i}-\tfrac12 w^\top C_i w,\qquad
                      R(w)=\sum_{i\notin H}R_i(w).
$$
Take the branch at zero. For $|w|\le b^8$ the site exponential arguments are uniformly small. Taylor expansion, centring and $\mathbb E|X_i|^2=\operatorname{tr}C_i$ give
$$
                     |R_i(w)|\le C h\,|w|^3\operatorname{tr}C_i .     \tag{5}
$$
Indeed the third-order exponential remainder is bounded by the right side, and the log correction is $O(|w|^4(\operatorname{tr}C_i)^2)$, smaller by $\operatorname{tr}C_i\le4h^2$. Thus $\sup|R(w)|=o(1)$ in this range. The real estimate for the log moment gives the tail bound just stated by exponential Markov in each signed coordinate of $L^{-1}(S-\mu)$, at level $B/(4\sqrt r)$, using (2).

Tilt by $e^{z\cdot L^{-1}(S-\mu)}$ and normalise. Here $|z|\le2B$ and site probabilities change by factors between $1/2$ and 2. The tilted characteristic function at $2\pi\theta$ has modulus at most $\exp(-c b^{-C_0}E_H(\theta))$, by keeping base-label pairs in the two-copy estimate of one minus the squared modulus. Where $E_0>b^{D_0}$, (2) makes this at most $\exp(-c b^{D_0-C_0})$. Everywhere else, by (2) of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]], there is an integer $u$ with $|(\theta-u)\cdot v_{ia}|<1/4$ for all ordinary labels. Then all pair differences have absolute phase below $1/2$ at $\theta-u$, so the same estimate with all pairs bounds the tilted modulus by
$\exp(-c(\theta-u)^\top\Sigma(\theta-u))$.

The region $\xi=2\pi L^\top\theta\in[-T_f,T_f]^r$ injects into the frequency torus by the nonzero integer norm bound (3). Outside its image, the preceding bounds make the contribution in lattice inversion negligible even after multiplication by $(2\pi)^r\det L$, since every translate is outside the indicated cube. Use representatives in the cube's inverse image for its contribution. This avoids any assumption that this ellipsoid-scale region lies in the standard frequency cube. Undoing the tilt in the inversion formula as in [[AFFINE_LATTICE_POSTERIORS]] gives
$$
    \frac{\Pr(S=x\mid H)}{g(x)}
        = \int_{[-T_f,T_f]^r}
             \operatorname{Re}\exp(R(z+i\xi))\,
                 e^{-|\xi|^2/2}\frac{d\xi}{(2\pi)^{r/2}}+O(\nu).     \tag{6}
$$
In fact the quadratic term $(z+i\xi)\cdot(z+i\xi)/2$ cancels the linear phase $i z\cdot\xi$ and the real tilt after extracting $g(x)$. The omitted frequency bound under the normalised tilt is multiplied by $e^{R(z)}$ when forming the ratio, uniformly bounded.

For the random correction precompute
$$
            t_i=\operatorname{tr}(\Sigma_0^{-1}\Sigma_i),\qquad
                     \Gamma=\sum_i t_i,\qquad \pi_i=t_i/\Gamma .
$$
Omit zero $t_i$, which have identically zero $R_i$, and set $R_i=0$ at flagged sites in what follows. We have $r\le\Gamma\le 2 b^{C_0}r$ by the flag probabilities and $\operatorname{tr}C_i\le2t_i$ by (2). In particular (5) gives $|R_i(w)|/\pi_i\le b^{-10}$ on the stated box. The $\pi_i$ have a common polynomial-bit denominator by dyadic site data and the fixed rational inverse, so a cumulative table allows bounded-precision sampling by binary search.

Draw $\xi$ standard Gaussian in $\mathbb R^r$. Outside the integration cube return 1. Inside it, draw $n\ge1$ with probability $2^{-n}$, then $n$ independent indices $i_1,\ldots,i_n$ of law $\pi$. Use
$$
                 W_x=1+\operatorname{Re}\left(
                    \frac{2^n}{n!}\prod_{j=1}^n
                      \frac{R_{i_j}(z+i\xi)}{\pi_{i_j}}\right).       \tag{7}
$$
Its conditional expectation inside the cube is $\operatorname{Re}e^{R(z+i\xi)}$, and its absolute deviation from one is $o(1)$ uniformly. The omitted Gaussian tail and truncating $n$ at $b^2$ give errors $\nu$. This proves (4). All logarithms in (7) are on a fixed neighbourhood of 1 for good lists. Positive $\pi_i$ are at least $2^{-\operatorname{poly}(b)}$, and the number of factors used is polynomial in $b$, so guard bits polynomial in $b$ allow error $\nu$. One may sample continuous normals from uniform quantiles rounded with polynomially many bits, restricting the quantiles away from tails of probability $2^{-b^2}$. The derivative of the inverse there is at most $2^{\operatorname{poly}(b)}$, and crossing the cube boundary has negligible probability. The elementary function and Cholesky evaluations have the same bit bounds by (3) and rational minor bounds. Clip the final variable to the stated interval on malformed inputs. On good inputs there is uniform slack for rounding.

### A reusable proposal for a fixed affine map

It remains to propose on the integer solutions of $DAx=y$, where the right hand side is supplied by (1). The nominal matrix $\Sigma_0$ and $DA$ are fixed across calls. We construct tables using $b^{O(r+1)}$ work and printing, with the absolute rank coefficient in this bound independent of $\kappa$. We can thus make this cost $N^\delta$ for any fixed $\delta>0$ by choosing $\kappa$ sufficiently small. Per call, after the site records above, only $\operatorname{poly}(b)$ operations and table reads are needed.

Use integer normal form to write the integer solutions as an affine translate $x_0+\Lambda$ of the homogeneous kernel lattice. Infeasibility gives fallback, and a unique solution needs no proposal. The inner product below is that of $|\cdot|_0$, and a dual lattice is taken in its real span. Our target region is $|x-\mu|_0\le B$. We prove high acceptance whenever this affine slice contains at least one point within $B/2$ of $\mu$.

First restrict the lattice in very long directions. For the current homogeneous lattice, use the approximate shortest-vector procedure in (3) of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]] in its dual, with factor $4\sqrt r$. If the returned primitive vector $w$ has length less than $1/(3B)$, every target point $x=x_0+v$ satisfies
$$
                    \langle w,v\rangle
                           =\operatorname{round}\langle w,\mu-x_0\rangle .
$$
The left side is integral, and the difference before rounding is below $1/3$. Impose this equation and replace the homogeneous lattice by its kernel, iterating until the lattice vanishes or the tested length is at least $1/(3B)$. The directions depend only on the homogeneous lattice. At query time compute the needed right sides, with a current translate $x_0$ satisfying the previous equations, and update the translate by integer normal form. No target point is lost. If dimension becomes zero, test its sole point against the target region and use fallback if outside.

For bit bounds one can lift the successive dual vectors to the original dual lattice. At a primitive kernel restriction the dual of the restricted lattice is the orthogonal projection of the old dual onto the smaller span. This follows by extending an integral linear form on a primitive sublattice to the ambient lattice. Lift each new short vector and size-reduce against the earlier lifts, in reverse Gram–Schmidt order. Its projection is the selected short vector and its earlier coefficients have absolute value at most $1/2$, so all such lifts have norm $O(\sqrt r/B)$ in the original dual span. In fixed original coordinates their bit lengths are polynomial in $b$ by rational Gram and determinant bounds. One can recompute all homogeneous kernels and complements in the initial coordinates from these integral rows. In computing affine right sides use the same lifted rows, correcting for the known previous constraints. If there is an actual target point, all the integral right sides in these original rows have polynomial bit lengths by the original translate bounds and $|x-\mu|_0\le B$. Thus normal form calls on these systems use only polynomial bits. A size cap can give fallback otherwise.

The remaining lattice has dual minimum at least $\alpha=1/(12\sqrt r B)$. Every orthogonal projection off a primitive prefix of a basis has dual equal to the intersection of this dual with the projected space. In positive dimension $s$ its dual minimum is still at least $\alpha$, so its covolume is at most $(\sqrt s/\alpha)^s$ by disjoint half-box packing in the dual. Its primal minimum is at most $s/\alpha$ by the same packing in the primal. Construct a basis by the projected approximate shortest procedure of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]] and size reduction. All Gram–Schmidt lengths are therefore at most $4r^{3/2}/\alpha$, and the whole reduced basis has individual lengths bounded by $b^{10}$ for large $b$.

Use the prefix of projected lengths $\ell_j\le b^{-6}$ up to the first failure. Call this the short prefix. In the quotient $\Lambda_q$ orthogonal to the short prefix within the remaining span, the minimum, if the dimension is positive, is at least $b^{-6}/(4\sqrt r)$. Its basis vectors are the projections of the later columns and have length at most $b^{10}$. Write its basis map as $V$. Either the prefix or the quotient can be empty. All bases, Euclidean projections in the nominal inner product, and squared lengths use rational polynomial-bit computations.

Let $x_0$ now be the restricted translate. Decompose $\mu-x_0$ into its orthogonal residual to the whole remaining span of length $d_0$, its projection $c$ in the quotient, and a short-prefix component. Subtract a nearest integer in each quotient basis coordinate of $c$, shifting $x_0$ by the corresponding full basis columns. The new quotient projection lies in $V[-1/2,1/2]^s$, with $s=\dim\Lambda_q$, so $|c|_0\le b^{12}$. Round the quotient coefficients to a regular grid of mesh at most $b^{-50}$, giving $c_g$ with $|c-c_g|_0\le b^{-35}$.

Precompute for all grid centres the following finite tables. A common list of quotient integer tuples $l$ contains every $Vl$ of norm at most $b^{13}$, and only vectors of norm at most $b^{15}$. Use the diagonalisation boxes of [[HIGH_RANK_AFFINE_POSTERIORS#High rank lattices|High rank lattices]] with trial radius $b^{13}$. The count is $b^{O(r+1)}$ by packing balls of half the minimum separation in an enlarged ball of radius $b^{15}+1$. Enumerate this finite list by integer feasibility and lexicographic successor searches, with coordinate bisection over the polynomial-bit bounds from the basis inverse. There are at most $b^{O(r+1)}$ grid centres. At each centre tabulate the law on the common list with weights
$$
                         w_g(l)=\exp(-|Vl-c_g|_0^2/2).
$$
The table sizes and all construction calls cost $b^{O(r+1)}$. Approximating each weight to relative $\nu$ is possible with polynomially many bits since every exponent has magnitude at most $b^{32}$. A cumulative table with binary search uses $\operatorname{poly}(b)$ indexed reads. The grid weight differs from the actual quotient weight $w(l)=\exp(-|Vl-c|_0^2/2)$ by a factor $1+o(1)$ uniformly on the common list. All quotient choices compatible with any target point are included. Use the singleton zero tuple and weight one in dimension zero.

Propose $l$ from this table. Fix the corresponding long integer coordinates. In reverse order along the short prefix draw an integer $k_j$ with weights
$$
                            \exp(-\ell_j^2(k_j-c_j)^2/2),
$$
where $c_j$ is the centre from orthogonal projection after subtracting the already chosen later columns. The total squared distance is
$$
                    d_0^2+|Vl-c|_0^2+\sum_j\ell_j^2(k_j-c_j)^2 .      \tag{8}
$$
For every real centre the one-dimensional normalising sum is $(\sqrt{2\pi}/\ell_j)(1+O(\nu))$, uniformly, by the Fourier series of the periodised Gaussian whose nonconstant coefficients relative to the constant are $e^{-2\pi^2 m^2/\ell_j^2}$, $m\ne0$. In particular the product of the conditional normalisers can be replaced by the fixed $Z=\prod_j\sqrt{2\pi}/\ell_j$ up to relative error $\nu$. The one-dimensional proposals can be sampled up to $\nu$ by uniform integer rejection over $|k_j-c_j|\le b^3/\ell_j+2$, accepting by the displayed weights. The tail beyond this range is $\nu$ and mean acceptance is at least $c b^{-3}$. Square roots in endpoints can be replaced by upper dyadic estimates within a factor two. The centres and integer choices have polynomial bit lengths by Gram–Schmidt, size reduction, the initial data bounds and at most $b$ triangular substitutions. Cap the rejection trials by a sufficiently large polynomial in $b$. Bounded uniform integers and the Bernoulli weights throughout use fair bits with error $\nu$.

Reject outside $|x-\mu|_0\le B$, using an exact rational squared-distance test. Within the target region accept by a Bernoulli coin with parameter
$$
           \frac12\,\frac{w(l)}{w_g(l)}
              \exp\!\left(\frac{|x-\mu|_0^2-|L^{-1}(x-\mu)|^2}{2}\right)
              W_x .                                                 \tag{9}
$$
The exponents differ by $o(1)$ on this region by (2). Hence the coin lies in $[0.3,0.7]$ for large $b$ on good lists. Conditional on $x$ the random correction uses independent randomness. From (4), (8) and the proposal normalisers, the accepted point probabilities are proportional to $\Pr(S=x\mid H)$ on the slice within relative error $\nu$, before negligible total errors from finite sampling. The normalising constant of the lattice Gaussian in the numerator is common to all candidates.

For completeness suppose there is a slice point of distance at most $B/2$. Some included tuple has $d_0^2+|Vl-c|_0^2\le B^2/4$. The probability under the long proposal of $d_0^2+|Vl-c|_0^2>B^2/2$ is at most $2 b^{O(r+1)} e^{-B^2/8}=\nu$ by comparison to that tuple. The short residual sum in (8) exceeds $B^2/2$ with probability $\nu$, by a union bound on the conditional one-dimensional Gaussian tails at $B/\sqrt{2r}$. Thus the acceptance probability is bounded below by a constant. Take $b^2$ independent attempts, using a bounded fallback on exhaustion. The total error per good slice is at most $\nu$ plus the posterior probability of $|S-\mu|_0>B/2$. On slices with no close point this inequality holds trivially. Averaging proves the claim using the tail from (5) and the good-list event (2). The finitely many arithmetic routines may use deterministic size caps and bounded defaults throughout.

### Retaining a sparse list

The required list of marked outcomes can be supplied as additive site records. Give each possible marked outcome a distinct positive integer identifier of polynomial magnitude. Store the count and the sums of successive powers of the realised marked identifiers through the deterministic $\operatorname{poly}(b)$ cap in (2). If the count exceeds the cap, use fallback. Otherwise Newton identities recover the monic polynomial with exactly those distinct integers as its roots, with polynomial bit lengths. Isolate its integer roots by interval bisection at half-integers. For example, at a half-integer $t$ the sign variations in the coefficients after translation by $t$ count the roots above $t$. This follows from Descartes' rule for the positive and negative arguments, since all roots are real and nonzero after translation and the two variation counts sum to at most the degree. At each depth only intervals with roots need to be kept. Thus the list is recovered in $\operatorname{poly}(b)$ work. The observed integer sum, power sums and count can be produced by [[ALL_FIXED_BREAKPOINTS#Finite banks|Finite banks]] for a batch of original categorical draws. Rounding cumulative probabilities to the bank grid to negligible error changes the batch marginal laws negligibly.

All arrays required across queries consist of the fixed site data, the cumulative importance table, and the tables of the fixed nominal projection problem. The first two have size $\widetilde O(N)$, and the last have size at most $N^\delta$ for any chosen fixed $\delta>0$ with a suitably small rank coefficient. Once the lift has been computed the same tables can be built for additional fixed observation maps at this latter cost per map, reusing the site records. The argument does not require a deterministic evaluation of the high-dimensional point probability to relative error $\nu$, since the bounded random coin supplies that precision in expectation.

# STATEMENT

**Lemma 31.** This strengthens [[INVERSE_LATTICE_DECOMPOSITION]]. We can take a polylogarithmic bound on the total weight discarded. The resulting rank grows at a rate small enough that algorithms exponential in the rank times its logarithm can be used in preprocessing.

Throughout, \(b=\lceil\log_2(N+1)\rceil^2\) and \(\widetilde O\) allows fixed powers of \(b\). For real \(t\), let \(\|t\|_{\mathbb T}\) be distance to the nearest integer.


Fix \(D,C>0\), a desired exponent \(H_0>0\), and an arbitrarily small constant \(\kappa>0\). Take \(n=\widetilde O(N)\) integer vectors \(a_i\in\mathbb Z^d\) with \(d\le b\), of polynomial-bit height in \(b\), and rational weights \(N^{-C}\le p_i\le1\) of polynomial bit length in \(b\). Assume that all principal minors of \(\sum_i p_i a_i a_i^\top\) are at most \(N^C\). This holds after increasing \(C\) for any polynomially bounded integer vectors in fixed dimension.

In \(\widetilde O(N^2)\) bit work and uniform printing we can discard indices of total weight \(\operatorname{poly}(b)\), and write the remaining vectors as
\[
                          a_i=A v_i,\qquad v_i\in\mathbb Z^r
\]
for an integer matrix \(A\), where the \(v_i\) generate \(\mathbb Z^r\) and
\[
                         r\le \kappa\frac{\log N}{\log b}.
\]
The entries of \(A,v_i\) are polynomially bounded in \(N\). If all remaining vectors vanish use \(r=0\). Otherwise write
\[
                  M=\sum_i p_i v_i v_i^\top,\qquad
                  E(\theta)=\sum_i p_i\|\theta\cdot v_i\|_{\mathbb T}^2 .
\]
Then
\[
\begin{aligned}
                v_i^\top M^{-1}v_i&\le b^{-H_0}\quad\text{for every }i,\\
                u^\top Mu&\ge b^{H_0}\quad(0\ne u\in\mathbb Z^r),\\
                \prod_{j=1}^r M_{jj}&\le N^{C'}
\end{aligned}                                                        \tag{1}
\]
for a fixed \(C'\). Further, every \(\theta\in\mathbb R^r\) with \(E(\theta)\le b^D\) admits \(u\in\mathbb Z^r\) such that
\[
             |(\theta-u)\cdot v_i|<1/4 \quad\text{for every }i,\qquad
                   E(\theta)=(\theta-u)^\top M(\theta-u).             \tag{2}
\]
Such \(u\) is unique since the \(v_i\) span. The use of an arbitrary integer translate makes (2) invariant under a unimodular change of lattice coordinates.

We can increase the exponents \(C,D,H_0\) to integers and decrease \(\kappa\) to a rational constant when needed. We work for all sufficiently large \(N\). As in [[INVERSE_LATTICE_DECOMPOSITION]] use the largest dyadic power at most \(p_i\) in the construction, increasing \(C\) by a constant. Returning to the original weights only increases the matrix and energy, by at most a factor two. The product of diagonal entries changes by at most \(2^r\), the discarded weight by at most two, and (1) and (2) follow with the same thresholds. Below the working weights are the dyadics.

# PROOF

## Arithmetic with a slowly growing number of coordinates

We use the deterministic integer linear feasibility theorem of Kannan in the form stated in [Bennett, Theorem 1.1](https://home.cs.colorado.edu/~hbennett/notes/lattice-alg-IP.pdf). For \(q\) integer variables and total input length \(L\), the bit time is \(q^{O(q)}L^{O(1)}\). In our bounded searches a point can be recovered by coordinate bisection. We also use polynomial-time Hermite and Smith form algorithms as in [Kannan and Bachem](https://epubs.siam.org/doi/10.1137/0208040). In particular a basis of a primitive integer sublattice has an integer left inverse and can be completed to a unimodular matrix, with these operations taking polynomial time in the input length.

A bounded rational system of \(\operatorname{poly}(b)\) linear inequalities with \(q\le b\) real and integer variables can be tested in \(b^{O(q)}\) bit work for polynomial bit length per coefficient. For the real variables, project by taking nonnegative linear combinations of inequalities cancelling their coefficients. By the elementary linear inequality alternative, all resulting inequalities describe the projection. It suffices to use the extreme points of the cancelling combinations normalised to sum one. Each uses at most one more than the number of real variables as its support size, by linear dependence. Enumerating the supports and solving gives \(b^{O(q)}\) rational inequalities, to which we apply integer feasibility. With integers fixed, a feasible real point can be found by enumerating full-rank systems of active constraints of the original bounded polytope. Bounds of \(2^{\operatorname{poly}(b)}\) on each variable suffice by Cramer's rule in the small systems. We use strict inequalities only on integer expressions after clearing denominators. A disjunction of \(b^{O(q)}\) such tests stays within the same bound. The time bound also permits \(b^{O(q)}\) inequalities supplied directly to a test **without** further real-variable projection. Any fixed polynomial overhead for conversion of these local computations to uniformly printed Boolean circuits is absorbed into the absolute coefficient of \(q\) in the exponent.

We give a basis construction used with a positive definite rational Gram matrix \(M\) on \(\mathbb Z^r\). There is a unimodular \(U\) obtainable in \(b^{O(r)}\) bit work for which
\[
                  \prod_j (U^\top M U)_{jj}
                                \le (C_1 r)^{C_1 r}\det M .          \tag{3}
\]
Here and below \(C_1\) may be replaced by an absolute larger constant. In the norm induced by \(M\), let \(\lambda_j\) be the least radius containing \(j\) independent lattice vectors. Select these independent vectors greedily, giving nested subspaces with an adapted orthonormal coordinate system. In these coordinates the open box of half lengths \(\lambda_j/\sqrt r\) contains no nonzero lattice vector. A vector whose last nonzero coordinate is \(j\) would be shorter than \(\lambda_j\) and outside the preceding span. The translates by the lattice of the open half box are therefore disjoint, proving
\[
                       \prod_j\lambda_j\le r^{r/2}\sqrt{\det M}.
\]
Build a lattice basis successively, keeping its prefix primitive. Project off the span of the prefix. In the quotient lattice take a primitive vector of length at most \(4\sqrt r\) times the shortest length. Such a vector is found by rational diagonalisation of the projected quadratic form and integer feasibility. Test simultaneous bounds on the absolute linear forms in this diagonalisation, with each bound a dyadic approximation from above within a factor two to the trial radius divided by the square root of the positive coefficient. Exclude the zero integer vector by a coordinate disjunction. Use dyadic trial radii in increasing order over the polynomial bit range given by the Gram entries and determinant. The first success has length at most \(4\sqrt r\) times the minimum, and taking the primitive part in quotient coordinates can only shorten it. The quotient minimum at step \(j\) is at most \(\lambda_j\). Lift to a lattice vector and subtract earlier basis vectors in reverse order to make all Gram–Schmidt coefficients against the prefix at most \(1/2\) in absolute value. Its squared length is now at most \(O(r^2)\lambda_j^2\). Multiplying these estimates proves (3). The reduced columns have polynomial bit lengths by the norm bounds, the original Gram entries and a lower bound on its smallest eigenvalue from its determinant. Recompute the unimodular completion from the current short prefix each time. The projection and all intermediate rational Gram matrices then have polynomial bit lengths by the same minor bounds.

## The outer operation

Let \(P=b^D,\ P_*=b^{D+2}\). Choose \(\eta=b^{-H}\) for a large fixed integer \(H\ge H_0\) to be specified. Use the following two operations.

* **Pruning.** On any integer list use independent ambient coordinate rows on its real span, writing \(v_i\) for those projected coordinates. Delete any index of leverage \(v_i^\top M^{-1}v_i>\eta\), recompute the span and repeat until no such index remains.
* **Normalisation.** Express the surviving vectors in a basis of their generated integer lattice, and apply (3) by \(v_i\mapsto U^\top v_i\). All changes of full-rank coordinates preserve leverage. A normalised list has an integer map back to the original ambient vectors.

At a deletion preserving rank in a fixed projection, the determinant multiplier is \(1-p_i v_i^\top M^{-1}v_i\), so the log determinant decreases by at least \(p_i\eta\). At positive rank the determinant is at least \(N^{-Cr}\) by an integral nonzero minor and Cauchy–Binet. An upper bound \(2^{\operatorname{poly}(b)}\) suffices at each restart after a rank drop. Thus for polynomial-bit inputs and at most \(b+1\) coordinates, pruning costs a total weight \(\operatorname{poly}(b)\) including rank drops. Each scan and deletion has cost \(\widetilde O(N)\). These scans can use tree sums of dyadic matrix entries. For the long-list lattice basis computation use tree merges of Hermite bases on at most \(2(b+1)\) columns, projecting to independent rows on a deficient span. The basis entries have polynomial bit lengths by the index bounds from minors of the original vectors of each subtree and by the rational linear relations recovering the other coordinates. The remaining operations on a normalised basis of rank \(r\) cost \(b^{O(r)}\).

On any list of leverage at most \(\eta\), a nonzero integer \(u\) has some nonzero integer \(u\cdot v_i\), hence \(u^\top Mu\ge1/\eta\). The norm bound applies to every nonzero point of any integer sublattice as well. Packing half boxes as above gives, for any integral \(r\times l\) matrix \(Z\) of rank \(l\ge1\),
\[
                       \det(Z^\top M Z)\ge (l\eta)^{-l}.              \tag{4}
\]
Take \(Z=I\) for the full determinant. We keep the potential
\[
                             \Psi=\frac{\det M}{(8P_*)^r},
\]
using value 1 in rank zero. Initially prune, then normalise. Before the first normalisation the determinant in the final independent projection is at most \(N^C\) by the hypothesis and positive semidefinite ordering. Normalising divides this by the square of the lattice index in those integer coordinates. Thus initially \(\Psi\le N^C\). At any stable state of rank \(r\le b\),
\[
                    \Psi\ge b^{(H-D-4)r}                              \tag{5}
\]
for large \(b\). A stable state means one just after pruning and normalisation. We show that every outer operation at least halves \(\Psi\). Thus stable ranks are at most \(C\log N/((H-D-4)\log b)\), and the same bound is known before running (3), since the Hermite basis computation is polynomial in the bit length per small merge and (3) preserves the determinant. These arguments also rule out a first jump beyond \(b\), since rank can increase by at most one at a step and initial rank is at most \(b\).

At a stable state with \(\Psi\le N^C\) the last two bounds and (3) show
\[
              \det M\le N^{C+1},\qquad \prod_j M_{jj}\le N^{C+2}      \tag{6}
\]
by choosing \(H\) sufficiently large depending on \(C,D\) and the absolute constant of (3). The individual diagonal entries are at least \(1/\eta\), so the \(v_i\) have polynomial size by the weight bound or leverage. Each row of the map \(A\) back to the input is an integer linear form on these \(v_i\), of squared \(M\)-norm at most \(N^C\) by hypothesis. Its entries are polynomial in \(N\) too. Indeed the diagonal entries of \(M^{-1}\) are bounded by \((\prod_j M_{jj})/\det M\), by cofactors and \(M_{jj}\ge1\). We may recompute \(A\) at each step by solving with an independent list of \(r\) current vectors. This avoids repeated accumulation of bit lengths.

The search proved below has either of two outcomes on a positive-rank stable list.

1. It establishes (2) at energy \(P\) for that whole list.
2. It discards indices of total weight \(\operatorname{poly}(b)\) and exhibits \(\theta\in[-1/2,1/2]^r\) and nearest integers \(m_i\) to \(\theta\cdot v_i\) on the remainder, with
\[
                      \sum_i p_i(\theta\cdot v_i-m_i)^2\le P_* .       \tag{7}
\]
No \(u\in\mathbb Z^r\) has \(m_i=u\cdot v_i\) on all indices of this remainder.

In the second case append \(m_i\) as an extra coordinate, prune and normalise at the **same** leverage threshold. The lift entries have polynomial size by (6). Let \(r-l\) be the real rank of the old coordinates after these losses, and \(j\in\{0,1\}\) indicate whether the new coordinate is independent of the surviving old ones. Take a primitive basis \(Z\) for the \(l\) old integer directions annihilating the survivors, and a complement \(U\) making \([U,Z]\) unimodular. The surviving old vectors have last \(l\) coordinates zero in the transposed change of coordinates. Their weighted matrix in the first \(r-l\) coordinates is bounded above by the Schur complement of \(Z^\top M Z\) in the old transformed matrix. To see this, minimise its quadratic form over the last \(l\) variables and use that the surviving contribution is independent of those variables. The determinant in the surviving old coordinates is therefore at most
\[
                       \frac{\det M}{\det(Z^\top M Z)}
                                    \le \det M\,(l\eta)^l .
\]
Use factor one at \(l=0\). If \(j=1\), the appended coordinate multiplies this by at most \(P_*\) by the least-squares Schur complement and (7). If \(j=0\), projection to the surviving old coordinates is injective on the new real span. Normalisation divides the determinant in the chosen projections by the square of an integer index. Consequently the potential multiplier is at most
\[
                              (8P_* l\eta)^l\,8^{-j}.                 \tag{8}
\]
It is at most \(1/2\) for \(l+j>0\).

If \(l=j=0\), an index of at least two again suffices. In index one, \(m_i=u\cdot v_i\) on the final survivors for some integer \(u\) because their old vectors generate \(\mathbb Z^r\). Write \(M_s\) for the surviving matrix in old coordinates. If \(\det M_s>\det M/2\), then \(M_s\succeq M/2\), since all eigenvalues relative to \(M\) are at most one. Thus (7) gives \((\theta-u)^\top M(\theta-u)\le2P_*\), and by leverage
\[
                         |(\theta-u)\cdot v_i|\le\sqrt{2P_*\eta}<1/4
\]
on **every** old index. The nearest integers on the search remainder would all be \(u\cdot v_i\), contradicting its guarantee. This proves the factor \(1/2\) in every case. There are \(O(\log N)\) outer operations by (5).

## A small summary of a sublist

We now give the search, including its cost for weights much smaller than \(1/N\). Fix a stable list satisfying (6). First consider a sublist whose size is \(\operatorname{poly}(b)\) or a small power of \(N\). Choose two tolerances \(\tau,\sigma\) with
\[
                \tau=b^{-F},\qquad 0<\sigma\le1/4,\qquad
                     \tau\le \sigma b^{-3} ,
\]
where \(F\ge F_0\) and \(F_0\) is a large integer. The summary selects a set \(J\) of \(O(\log N)\) indices. For \(\theta\in[-1/2,1/2]^r\) on which the residues of those indices are at most \(\tau/b\), it gives integer linear formulas for **all** nearest integers on the sublist in terms of the selected integers, certifying all residues at most \(\sigma\).

As in [[INVERSE_LATTICE_DECOMPOSITION]], let the selected integers \(m_i\) be constrained by
\[
         \theta\in[-b,b]^r,\quad m_i\in\mathbb Z,\quad
                         |\theta\cdot v_i-m_i|\le\tau,\quad i\in J.
\]
Represent all integer points of the real span of the feasible \(m_J\) as \(Bz,\ z\in\mathbb Z^k\), using a basis of that primitive lattice. Let \(K\) be the full-dimensional real polytope in \((\theta,z)\) given by the box and the substituted inequalities, allowing real \(z\). It is bounded, centrally symmetric and contains zero in its interior. The integer components of mixed points span \(\mathbb R^k\), with mixed meaning \(z\) integral and \(\theta\) real. Its selected lift map \(B\) has an integer left inverse.

Call a sublist index admissible if some integer row \(L_i\) satisfies
\[
                \sup_{(\theta,z)\in K}|\theta\cdot v_i-L_i z|
                                                      \le b\sigma .  \tag{9}
\]
This is a test on the whole continuous polytope. If it succeeds the desired residue and nearest-integer claims hold on all mixed points of \(K/b\), including every \(\theta\) with the required small selected residues and frequency box constraint. Indeed its actual selected integers are feasible in the original system and hence represented by an integer \(z\). The tighter constraints place \((\theta,z)\) in \(K/b\). Substitute the integer left inverse of \(B\) in \(L_i z\) for linear formulas in the selected integers.

Start with \(J\) empty. Insert any failing index and recompute \(B,K\) until all pass. We prove termination using the continuous-volume potential
\[
                      \Phi=b^{4k}\operatorname{vol}_{r+k} K.
\]
After adding a new integer lift, suppose the surviving old \(z\)'s span dimension \(k-l\). Choose unimodular integer coordinates in which the lost \(l\) coordinates vanish on this span. Write \(s=r+k\). The central section of \(K\) along the surviving coordinates has volume at most \(s^l\operatorname{vol}_s K\). For \(l>0\), the projection of \(K\) to the lost coordinates contains a simplex with zero and \(l\) independent integer projected points as vertices. Its volume is at least \(1/l!\). Taking its lifted vertices and the central section, convexity and integration over the simplex give full volume at least central volume divided by \(\binom{s}{l}l!\). In detail, a point with sum of nonzero barycentric coefficients \(t\) carries a section containing a translate of \(1-t\) times the central section, with volume factor \((1-t)^{s-l}\). This yields the stated factor.

If the new lift remains independent of the surviving integer coordinates, let \(j=1\). Integration in the new coordinate multiplies the section volume by \(2\tau\), since the span is the full product in the remaining variables. If \(j=0\), the lift equals a rational linear form of the surviving coordinates. Requiring its integrality restricts the surviving lattice by some index \(I\ge1\), so in the new basis coordinates the volume is at most the section volume divided by \(I\), further restricted by the new inequality. This follows by using the determinant \(I\) of the projected new lattice basis in the surviving coordinates. Earlier lift coordinates are already primitive coordinates on their old span, so these are exactly the lattice changes in the summary. In either case the ratio is at most
\[
                    \frac{\Phi_{\rm new}}{\Phi}
                           \le (s/b^4)^l (2\tau b^4)^j .              \tag{10}
\]
This is below \(1/2\) for \(l+j>0,\ s\le b\). It costs a factor at most \(b^{-F+5}\) whenever \(j=1\).

In the remaining case \(l=j=0\), if \(I\ge2\) we already have the factor \(1/2\). For \(I=1\) the new linear form \(L\) is integral in the old \(z\). Since (9) failed, the linear functional \(\theta\cdot v_i-Lz\) has maximum \(a>b\sigma\) on \(K\), using symmetry. Its slab of absolute value at most \(\tau\) occupies at most \(2s\tau/a\) of the volume. In fact from each section in the slab to the farther of the two extreme points of this functional lies a cone of height in functional values at least \(a\), so the section density in these values is at most \(s\operatorname{vol}_s K/a\). This again gives the required factor \(1/2\).

For the lower bound, the central \(z=0\) section contains the box
\[
                       |\theta_j|\le \frac{\tau}{r\sqrt{M_{jj}}}
\]
because \(|(v_i)_j|\le\sqrt{\eta M_{jj}}\) by leverage. The simplex argument using \(k\) independent integer components shows the full volume is at least \(s^{-k}\) times this central section volume. Consequently, up to \(s\le b\),
\[
            \Phi\ge b^{-(F+1)r}N^{-(C+2)/2},\qquad
            \Phi_{\rm initial}=(2b)^r .
\]
The initial-to-final ratio bounds the number of insertions by \(O(\log N)\) whenever \(r=O(\log N/\log b)\) and the exponents are fixed. If there have been \(h\) insertions with \(j=1\), (10) gives
\[
                   k\le h\le
                \frac{(F+3)r+(C+2)\log N/(2\log b)}{F-5}.             \tag{11}
\]
The bound rules out a first rise to \(s=b\). By increasing \(F_0\) and then \(H\), \(r+k\) is at most \(\rho\log N/\log b\) for an arbitrarily small desired constant \(\rho>0\). The exponents used below have \(F\) in a fixed finite interval above \(F_0\).

To implement (9), enumerate the vertices of \(K\) by full-rank active subsets, then use integer feasibility on the \(k\) entries of \(L_i\), with one pair of linear bounds for each vertex. There are \(b^{O(r+k)}\) vertices. An admissible row is bounded by \(2^{\operatorname{poly}(b)}\), by evaluating on \(k\) independent feasible integer components of \(K\) and solving for the row. After an insertion, use the mixed linear tests above to find independent feasible \((z,m_{\rm new})\)'s spanning their real span, testing the annihilator of the previous span for a nonzero integer coordinate pairing. Map back into the original selected integer coordinates and recompute the primitive basis and left inverse from those. All selected coordinates have polynomial size in \(N\) by the frequency box and (6), so minor bounds and the polynomial-time integer operations give polynomial bit lengths at every step. The size of \(K\)'s description before vertex enumeration is \(\operatorname{poly}(b)\). Thus each individual test or basis update costs \(b^{O(r+k+1)}\) in bit work and printing. The constants multiplying \(r+k+1\) can be taken independent of \(F,H\), allowing additional factors \(\operatorname{poly}(b)\) depending on those fixed exponents. Indeed the constraints number \(O(r+|J|)\), and all tolerances are specified with \(O((F+H)\log b)\) bits. Bound (11) and (5) permit the cost to be at most \(N^\delta\) for any chosen fixed \(\delta>0\) by taking \(F_0,H\) large enough.

## Combining summaries and detecting a nonlocal lift

Use a fixed-height tree with branching at most \(\lceil N^\delta\rceil\) and that many indices in each bottom block, for a small fixed \(\delta\), for instance \(1/10\). A fixed height depending only on \(\delta\) suffices for \(n=\widetilde O(N)\). At the bottom use the preceding summary on the actual active indices of the block with \(F=F_0,\ \sigma=1/4\). At each higher level use it on the union of the selected indices of the children. Use
\[
                \sigma_{\rm parent}=\tau_{\rm child}/b,\qquad
                F_{\rm parent}=F_{\rm child}+4 .
\]
All nodes at a fixed height use the same parameters. For any \(\theta\) in the frequency box with the required small selected residues at a parent, all child summaries apply. Moreover the child selected integers are given by integer linear functions of the parent selected integers. By substitution the nearest integers at all active indices in the subtree are integer linear functions of the selected integers and their residues are at most \(1/4\).

We store a quadratic form at each node, in addition to its selected data. With \(m\) the vector of its selected integers, it is the form
\[
                 Q(\theta,m)=\sum_{\rm active\ in\ subtree}
                            p_i(\theta\cdot v_i-L'_i m)^2,             \tag{12}
\]
where \(L'_i m\) are the recursively substituted lifts. At bottom nodes compute by summing individual terms. At higher nodes substitute into the child quadratic forms and add. Actual lists of interior lift rows are unnecessary after constructing the node. The fixed depth and integer substitutions ensure polynomial-bit entries with common dyadic denominator. The weights are the original working weights of active indices even when their remaining capacities below are smaller.

At the root let \(\tau_*\) be its tolerance, and \(m=Bz\) its selected coordinates. Assume the active \(v_i\) have full rank \(r\). On mixed points of the root \(K/b\) with \(\theta\in[-1/2,1/2]^r\), (12) computes the exact active energy. We test that their nearest lift vector is not an integer linear form of the active \(v_i\). The form \(Q(u,Bz)\) has positive definite quadratic part in \(u\). Its minimum over real \(u\) is a nonnegative rational quadratic form of \(z\), attained at a rational linear function \(u_*(z)\). The failure of an integer linear representation is exactly the disjunction of a positive minimum and a noninteger coordinate of \(u_*(z)\). The first is a disjunction of nonzero linear forms by rational square decomposition. The second uses an additional integer variable strictly below the given coordinate and strictly above that coordinate minus one. All these tests have only integer variables in the strict comparisons.

For the energy condition decompose \(Q(\theta,Bz)\) into at most \(r+k\) squares \(d_j R_j(\theta,z)^2\) by rational symmetric elimination, with \(d_j>0\). For each impose \(|R_j|\le T_j\), where \(T_j\) is a dyadic power between \(\sqrt{P/d_j}\) and twice that value. These tests include all points with \(Q\le P\) and ensure \(Q\le4(r+k)P\le P_*\). A successful mixed feasibility test gives (7) with no integer linear representation on the active sublist. The full list of nearest integers can be computed then directly from \(\theta\) in one scan. On failure the root selected set is a certificate. Any \(\theta\) with active energy at most \(P\) whose active nearest integers do not have an integer linear representation must have some root selected residue greater than \(\tau_*/b\). For this assertion take \(\theta\) in the frequency box. At ties for a nearest integer either choice is allowed, since on the small-residue region of the certificate all nearest integers are unique.

## Packing, cost and parameter choices

Give each index capacity \(p_i\), initially all active. Before a search round, let \(M_a\) be the matrix on the active list with original weights. Until the stopping threshold below is exceeded we have \(M_a\succeq M/2\). For a nonempty certificate \(J\) subtract from every capacity in \(J\) the minimum remaining capacity \(w_J\) in that set. Deactivate each exhausted index. Stop with a gap conclusion if the sum of the \(w_J\)'s exceeds
\[
                               P b^2/\tau_*^2.                        \tag{13}
\]
An empty certificate also gives a gap conclusion. A successful mixed test stops with (7), discarding only exhausted indices. Before the threshold is exceeded total exhausted weight is at most \(O(\log N) P b^2/\tau_*^2\) by summing the charges. Choose \(H>D+2F_*+10\), where \(F_*\) is the root exponent. Each deleted \(v_i v_i^\top\preceq\eta M\), so these losses indeed give \(M_a\succeq M/2\) at every required search round.

To prove the gap conclusion, suppose \(\theta\) has energy at most \(P\) on the entire stable list and violates (2). Translate by an integer vector to the frequency box. In every round the active nearest lifts must fail to be an integer linear form \(u\cdot v_i\). Otherwise \((\theta-u)^\top M(\theta-u)\le2P\), giving absolute phases below \(1/4\) on every original vector by leverage, a contradiction. Thus each encountered certificate contains a residue larger than \(\tau_*/b\), ruling out an empty certificate. But the capacities give
\[
              (\tau_*/b)^2\sum_J w_J
                 \le\sum_J w_J\sum_{i\in J}\|\theta\cdot v_i\|_{\mathbb T}^2
                 \le E(\theta)\le P ,
\]
contradicting (13). Restoring all the temporarily exhausted indices proves (2) on the original stable list.

Each round deactivates at least one index unless it terminates. A tree node stores \(\operatorname{poly}(b)\) bits, apart from the arrays of raw input indices at the bottom. Recomputing a node involves at most \(O(N^\delta\log N)\) supplied indices. It takes \(O(\log N)\) scans and updates, each with individual tests costing at most \(N^\delta\) by the choices above, and polynomial-bit linear substitutions. The root test has the same individual cost. Thus construction or recomputation of one node costs \(\widetilde O(N^{2\delta})\). Deactivating an index requires changing only one path. In uniformly printed circuits an addressed read or write along a path can use multiplexers over the entire array of the given level in \(\widetilde O(N)\) gates. To retrieve a block of children, select among disjoint blocks of that size, with total size equal to the array length up to padding by a constant factor using a last partial block. This includes retrieval of a bottom block of raw indices. The same full-array bound applies to capacities. One can update each exhausted index sequentially within a round. The initial tree build and at most \(n+1\) rounds with at most \(n\) deactivations therefore take \(\widetilde O(N^2)\) uniformly printed gates. Dummy cases and loops are padded to these deterministic bounds. All pruning scans and lattice operations of the outer loop also fit this bound.

Choose \(\delta\) and the tree height first, then a sufficiently small \(\rho\) for the integer tests and (3). Choose \(F_0\) large for (11), and then \(H\) large for (5), (6), (11), the prescribed \(\kappa,H_0\), and the condition following (13). All are constants. At most \(O(\log N)\) outer operations discard a total weight \(\operatorname{poly}(b)\) including the pruning and certificate losses. Equations (1) and (2), the coordinate bounds and the stated cost follow.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

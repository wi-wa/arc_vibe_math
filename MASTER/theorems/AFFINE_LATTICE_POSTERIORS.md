# STATEMENT

**Lemma 30.** This applies [[AFFINE_LATTICE_POSTERIORS#Inverse lattice decomposition|Inverse lattice decomposition]] to conditional sampling of weighted label sums. The sampled object here is the *sum vector*. Recovering all individual labels with their exact posterior law is a separate problem.

Use $b=\lceil\log_2(N+1)\rceil^2$, $\widetilde O$ for polynomial factors in $b$, and $\nu=O_C(N^{-C})$ for every fixed constant $C$. All dimensions below are fixed.

# PROOF

## Inverse lattice decomposition

This note gives a preprocessing result for discrete sums with unrelated site-specific coefficients. It separates exceptional outcomes of small *total* probability from a collection satisfying a strong Fourier gap in a lattice of bounded dimension. An ingredient is the zero-sum rearrangement theorem in [[resources/THE_EUCLIDEAN_STEINITZ-BERGSTROM_THEOREM/THE_EUCLIDEAN_STEINITZ-BERGSTROM_THEOREM.md]].

Write $b=\lceil\log_2(N+1)\rceil^2$ and $\widetilde O$ for bounds allowing fixed powers of $b$. For a scalar $x$, let $\|x\|_{\mathbb T}$ denote distance to the nearest integer.

Fix $d,C$, a positive rational $\epsilon<1$, and an arbitrary fixed polynomial bound $P(b)\ge1$. There are $n=\widetilde O(N)$ vectors $a_i\in\mathbb Z^d$ of norm at most $N^C$ with weights $N^{-C}\le p_i\le1$ given by polynomial-bit rationals. The index can refer to a single possible label of a site. In $\widetilde O(N^2)$ work and uniform printing one can mark indices of total weight at most $N^\epsilon$ and represent the remaining vectors by
$$
                         a_i=A v_i,\qquad v_i\in\mathbb Z^r
$$
with $A$ integral, the $v_i$ generating $\mathbb Z^r$, and $r$ bounded by a constant depending only on $d,C,\epsilon$. All entries have magnitude at most a fixed power of $N$. If all remaining vectors vanish, take $r=0$. Otherwise, on the remaining list,
$$
\begin{split}
 M=\sum_i p_i v_i v_i^\top,\qquad
 \lambda_{\min}(M)&\ge N^c,\qquad v_i^\top M^{-1}v_i\le N^{-c},\\
 E(\theta)&=\sum_i p_i\|\theta\cdot v_i\|_{\mathbb T}^2,\qquad
                          \theta\in[-1/2,1/2]^r .
\end{split}
$$
Here $c>0$ depends only on the fixed exponents and dimensions. For every such $\theta$, either $E(\theta)>P(b)$, or **all** $|\theta\cdot v_i|<1/4$, in which case $E(\theta)=\theta^\top M\theta$.

We prove the statement for all sufficiently large $N$, as usual for the work and power bounds. Replace each $p_i$ in preprocessing by the largest dyadic power at most $p_i$. These replacements are between half and all of the original. It suffices to prove the assertion with these weights, a smaller exponent if necessary in the weight cap, and the same $P(b)$. The actual $M,E$ lie between the dyadic quantities and twice them, and the final small-phase conclusion transfers as well. Below the $p_i$ refer to these dyadics, increasing $C$ by a constant.

### Detecting low energy by a small certificate

Temporarily fix the dimension $r$ and a polynomial vector bound $|v_i|\le N^{C'}$. Let $\alpha>0$ be a small constant and $\chi$ a dyadic power in $[N^{-\alpha},2N^{-\alpha})$. For any sublist the following procedure uses $\widetilde O(N)$ work. It either

* finds $\theta\in[-1/2,1/2]^r$ with energy at most $C_* P(b)$ on that sublist and nearest integers $m_i$ to $\theta\cdot v_i$, at least one $m_i\ne0$, or
* gives a certificate $J$ of at most $O(\log N)$ indices in the sublist. For any $\theta$ in the box with energy at most $P(b)$ on the sublist and with some nonzero nearest integer, there must be $i\in J$ with $\|\theta\cdot v_i\|_{\mathbb T}>\chi/b$.

The constant $C_*$ can depend on $r,C',\alpha$. Ties at distance $1/2$ may be broken arbitrarily.

#### Mixed volume and admissible lifts

Start with $\theta\in[-b,b]^r$. For a chosen index set $J$ impose
$$
             m_i\in\mathbb Z,\qquad |\theta\cdot v_i-m_i|\le\chi
                          \quad (i\in J).
$$
Take the real linear span of the integer vectors $m_J$ that occur for some feasible $\theta$. This is a rational subspace of dimension $k$. Parameterise all integer points of this subspace by $z\in\mathbb Z^k$, so the selected $m_i$'s are integer linear functions of $z$. Let $K$ be the closed real polytope in $(\theta,z)$ given by the same inequalities after this substitution, temporarily allowing real $z$. It is a centrally symmetric convex body of dimension $r+k$. There is an interior neighbourhood of zero by strict slack there, and boundedness follows by the injective lift map. Mixed points of $K$ mean $(\theta,z)\in K$ with $z$ integral. Write
$$
                V(K)=\sum_{z\in\mathbb Z^k}
                               \operatorname{vol}_r\{\theta:(\theta,z)\in K\}.
$$
This is exactly the $\theta$-volume satisfying the selected conditions, since $\chi<1/2$ and all the specified integers are unique.

Two useful inequalities are
$$
         2^{-(r+k)}\operatorname{vol}_{r+k}K
             \le V(K)\le(k+1)^{r+k}\operatorname{vol}_{r+k}K .       \tag{1}
$$
The first holds for any centrally symmetric convex body, even if the feasible integer coordinates do not span. Average the mixed volume of $K/2$ over a common fractional shift of the lattice. For any shift translate all the corresponding points by the negative of one of them, placing them in $K$ on the unshifted lattice. The averaged original volume is $\operatorname{vol}(K/2)$. For the other bound choose $k$ mixed points with independent integer coordinates $z_l$. Their half-open integer-coordinate parallelepiped $\sum_l[0,1)z_l$ contains a measurable fundamental region for $\mathbb Z^k$: reduce the standard unit cube modulo the sublattice generated by the $z_l$. Lift this region linearly by the chosen mixed points. Its image is in $kK$. Adding the lift to the mixed fibres of $K$ gives disjoint translates over the integer coordinates apart from null boundaries, of combined full volume $V(K)$ by Fubini. They are in $(k+1)K$. This proves (1).

Call a further index admissible if, throughout the mixed points of $K/b$, a linear function $L_i z$ gives the integer nearest to $\theta\cdot v_i$, with distance at most $1/4$. The function may have rational coefficients, since only its values at the specified mixed points must be integral. The selected indices are always admissible.

If a further index is not admissible, add its constraint with tolerance $\chi$ to $J$. We claim the mixed volume then decreases by at least a fixed fraction depending only on $r,k$ for all sufficiently large $N$. Suppose to the contrary that the set of mixed points failing this new tolerance has mixed volume less than $V(K/2)/3$. For every mixed point $u\in K/2$, both $K/2$ and $u+K/2$ lie in $K$. By translating on the mixed space, some $w\in K/2$ has both $w,w+u$ satisfying the tolerance. Subtraction shows
$$
                 \|\theta\cdot v_i\|_{\mathbb T}\le 2\chi
                 \quad\text{on all mixed points of }K/2 .           \tag{2}
$$
Denote the unique nearest integer in (2) by $m(u)$. It is additive whenever $u,u',u+u'$ are such points, since $6\chi<1$. On the central fibre $z=0$ it is zero by connectedness.

We show that $m$ is linear in $z$ on mixed points of $K/b$. Take any integer relation $\sum_j n_j z_j=0$ among their integer coordinates. Form a list of the associated mixed points with repetitions and signs according to the $n_j$. Its sum is $(a,0)$ for some real $a$. If the list has length $s>0$, add $s$ copies of $(-a/s,0)$, which belongs to $K/b$ by symmetry and convexity. Every vector of this zero-sum list lies in $K/b$. By Theorem 1.2 of [[resources/THE_EUCLIDEAN_STEINITZ-BERGSTROM_THEOREM/THE_EUCLIDEAN_STEINITZ-BERGSTROM_THEOREM.md]] the vectors have an ordering with partial sums in $K/2$ for large $b$ at fixed $r+k$. To see the norm conversion, a basis of points of maximum absolute determinant in $K$ maps $K$ inside the unit coordinate cube and contains the unit cross-polytope in its image. The two Euclidean norm comparison factors depend only on the dimension. All partial sums remain mixed points. Applying the additivity in (2) successively proves $\sum_j n_j m(u_j)=0$, since the extra points have lift zero. Clearing denominators gives the same result for rational relations. The lifts are therefore values of one rational linear function of $z$, proving admissibility. This contradiction proves the fraction claim, using (1) to compare $V(K/2)$ with $V(K)$.

If adding the index increases $k$, the volume falls by a further strong bound. Before reducing the lattice span, the enlarged real body with one new lift coordinate has volume $2\chi\operatorname{vol}K$ by integration in that coordinate. The span can increase by at most one. In the case of increase the mixed points span the full enlarged integer space over the reals, so (1) for this enlarged body yields
$$
                          V_{\rm new}\le C_{r,k}\chi V(K).           \tag{3}
$$

#### Termination and construction

Repeatedly insert any nonadmissible index until there is none. The initial volume is $(2b)^r$, and at all times the box $\|\theta\|_\infty\le\chi/(rN^{C'})$ with zero lifts is feasible. Choose a constant
$$
                           k_*> 2r(C'+\alpha+1)/\alpha+2 .
$$
For $k\le k_*$, (3) costs a factor at most $N^{-\alpha/2}$ upon any increase. The volume lower bound rules out $k_*$ increases. This proves the dimension bound before any use of it at larger dimensions. By the fixed fraction decrease at every insertion, $|J|=O(\log N)$.

Here are implementation details. We use fixed-dimensional linear integer feasibility as in [Lenstra, 1983](https://www.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf) and the small-matrix integer operations of [Kannan and Bachem, 1979](https://epubs.siam.org/doi/10.1137/0208040). In a finite fixed-dimensional system involving also continuous variables, project out those variables first by successive upper and lower bound comparisons. Strict inequalities are preserved in this elimination when a strict endpoint occurs. After clearing denominators they are integer inequalities on the remaining variables. A feasible point and continuous coordinates can be recovered by bounded interval bisection and back substitution with polynomial-bit rationals.

To test admissibility, first test existence of a mixed point of $K/b$ for which $\theta\cdot v_i$ lies strictly between $m+1/4$ and $m+3/4$ for an additional integer $m$. If none, compute the real span of the feasible pairs $(z,m)$ with lift distance at most $1/4$. Check that projection to $z$ is injective on the span. If it is, solve a small rational linear system to obtain $L_i$. For the span calculation, find successive points outside the current span by testing a disjunction of linear inequalities on its annihilator. The same computation after a new selection obtains the span needed to represent the next body.

The number of selected original integers is logarithmic, and they are bounded by $1+r b N^{C'}$. Keep a representation using $k$ of these actual integer coordinates as independent projections on their real span. Express the remaining coordinates as rational linear functions using the $k$ independent feasible vectors. Their common denominator and numerators are polynomially bounded in $N$ by the determinant bound at fixed $k$. The lattice of projected integer points whose other coordinates are also integral contains the common denominator times $\mathbb Z^k$. Compute a Hermite basis of it by the integer congruences of the remaining coordinates. Its entries are polynomially bounded because the index is at most the $k$-th power of that denominator. Substituting this basis gives the stated parameter $z$. Recompute from the original selected coordinates upon every insertion, so no bound assumes repeated products of arbitrary basis matrices stay small. All systems have fixed numbers of variables and polynomially many bits and inequalities in $b$, including the search for the next span. Each scan over the input indices costs $\widetilde O(N)$ with all feasibility tests run in parallel. The number of scans is logarithmic.

At termination every mixed point in $K/b$ has exact energy
$$
                           Q(\theta,z)=\sum_i p_i(\theta\cdot v_i-L_i z)^2.
$$
Here and in the certificate search the sum is on the supplied sublist. This quadratic form is computed by summation of small rational matrices. For exact bit bounds the common lift denominators can be taken polynomial in $N$ at a common feasible basis of integer coordinates of $K/b$: choose independent feasible $z$'s once, evaluate their unique nearest lifts for each index, and use that same basis to extend the linear forms. Use dyadic weights as above.

Test for $z\ne0$, $\theta\in[-1/2,1/2]^r$, mixed membership in $K/b$ and small $Q$. More precisely decompose $Q$ by rational symmetric elimination into at most $r+k$ nonnegative squares $d_j L_j(\theta,z)^2$ with rational linear forms and positive $d_j$, omitting zero terms. Impose $|L_j|\le D_j$ with $D_j$ a dyadic power between $\sqrt{P(b)/d_j}$ and twice this value. These are linear tests and include every point with $Q\le P(b)$, while ensuring $Q\le 4(r+k)P(b)$. Nonzero $z$ is a disjunction of signed coordinate lower bounds. A success yields the claimed low-energy point, with a nonzero selected lift since the lift map is injective. On failure, if all selected residues of a proposed point in the frequency box were within $\chi/b$, their actual lifts would put it in $K/b$. Indeed the selected integer vector is feasible already with tolerance $\chi$, so lies in the represented lattice, and the defining inequalities after shrinking are exactly the tighter tolerances and the box of radius one. A nonzero nearest lift anywhere then forces $z\ne0$ by admissibility. Thus the selected list is a certificate. This concludes the search proof.

### Packing the certificates

A search with arbitrary label weights can now be made robust. Give index $i$ capacity $p_i$. Initially every index is active. At each round use the preceding search on the active list, with **original** weights in its energy. A successful low-energy point is the answer on the current list. For an empty certificate stop with a gap conclusion on that list as discussed below. For a nonempty certificate $J$, record its weight
$$
                     w_J=\min_{i\in J}\{\text{remaining capacity of }i\}.
$$
Subtract $w_J$ from all capacities in $J$ and deactivate every exhausted index. Stop with a gap conclusion if the sum of certificate weights exceeds $P(b)b^2/\chi^2$. Each such subtraction exhausts an index, so there are at most $n+1$ rounds.

A gap conclusion holds for the **entire original list** of this search. Otherwise there would be a point in the frequency box of energy at most $P(b)$ with a nonzero nearest integer. We must ensure that such an integer is still nonzero on the active list in every round. We will apply this packing only to lists with
$$
     v_i^\top M^{-1} v_i\le 2N^{-\gamma},\qquad
     \lambda_{\min}(M)\ge c_r N^\gamma,\qquad \gamma>2\alpha .         \tag{4}
$$
Before the gap threshold is exceeded the total exhausted weight is at most
$$
            O(\log N)\sum_J w_J \le N^{2\alpha}\operatorname{poly}(b).
$$
This follows by summing the charges over certificate members. For the active matrix $M'$, (4) therefore implies
$M'\succeq(1-o(1))M$, by bounding each deleted $v_i v_i^\top$ in the metric of $M$. If all active lifts were zero, $\theta^\top M'\theta\le P(b)$ would imply $|\theta\cdot v_i|<1/4$ for every original index by (4), a contradiction. Thus every certificate encountered would have a violating member, also ruling out an empty certificate. But
$$
   (\chi/b)^2 \sum_J w_J
        \le \sum_J w_J\sum_{i\in J}\|\theta\cdot v_i\|_{\mathbb T}^2
        \le E(\theta),
$$
contrary to the threshold. This proves the gap conclusion, restoring even the temporarily exhausted indices.

The alternative is a point of energy at most $C_*P(b)$ on the remaining list with some nonzero nearest integer, after permanently discarding the exhausted indices of total weight at most $N^{2\alpha}\operatorname{poly}(b)$. This uses $\widetilde O(N^2)$ work, including all unsuccessful searches. It does not require the positive weights to be comparable.

### Lattice coordinates and leverage

For a list of integer vectors spanning a real space of dimension $r$, use integer coordinates in a basis of the lattice they generate. In these coordinates they generate $\mathbb Z^r$. Write $M=\sum p_i v_i v_i^\top$. We may apply a unimodular coordinate change so that
$$
               \lambda_{\min}(M)\ge c_r
                       \min_{0\ne u\in\mathbb Z^r} u^\top M u.      \tag{5}
$$
For clarity, use basis reduction of the quadratic form $M$ on $\mathbb Z^r$ as in [Lenstra, Lenstra and Lovász, 1982](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Lovasz/LovaszLenstraLenstrafactor.pdf). In a size-reduced basis with the $3/4$ reduction condition, the squared lengths of the Gram–Schmidt vectors decrease by at most a factor two per step. The first length is at least the shortest lattice length. The unit upper triangular coefficient matrix has off-diagonal entries at most $1/2$ in absolute value and inverse norm bounded in fixed dimension. The reduced Gram matrix therefore satisfies (5). A reduced basis with columns $U$ gives the change $v_i\mapsto U^\top v_i$. Reduction uses rational inner products from $M$, clearing a common denominator. Polynomial bit complexity follows also directly from the usual reduction proof since the prefix Gram determinants of the scaled integral form are positive integers and their product decreases by a constant factor at each swap.

All lattice basis operations can be performed in $\widetilde O(N)$ on polynomially bounded input vectors in fixed dimension. Choose independent ambient coordinate rows, projecting injectively on the real span. Compute the column lattice basis of the projected vectors by a tree of Hermite reductions on at most $2r$ columns at a time. At each node the basis entries have polynomial magnitude by the minor bounds on the original vectors of that node, using independent coordinate rows in a deficient span and recovering the other coordinates by the rational linear relations. These operations use the small-matrix normal-form algorithms cited above. A full-span basis lifts uniquely to a basis of the original lattice.

For any list with $\max_i v_i^\top M^{-1}v_i\le\eta$, a nonzero integer $u$ has nonzero integral inner product with some $v_i$. Consequently $u^\top M u\ge1/\eta$ by Cauchy in the metric $M$. After reduction, (5) gives
$$
                     \lambda_{\min}(M)\ge c_r/\eta,\qquad
                     \det M\ge (c_r/\eta)^r.                        \tag{6}
$$
The same lower bound on the minimum integer norm applies whenever the $v_i$ span $\mathbb R^r$, even before saturating the generated lattice.

We will prune vectors of leverage $v_i^\top M^{-1}v_i>\eta$ by deleting any such index and recomputing. At fixed rank the determinant multiplier for a deletion is $1-p_i v_i^\top M^{-1}v_i$. When the rank is maintained the log determinant drops by at least $p_i\eta$. At full rank $r$, even before leverage control, $\det M\ge N^{-Cr}$ by Cauchy–Binet and a nonzero integral minor. Starting with polynomially bounded vectors the determinant is at most a power of $N$. Thus at fixed rank the total deleted weight is $O(\eta^{-1}\log N)$. If rank falls one can restart the bound on independent coordinate projections. In bounded dimension the same estimate holds for all deletions, including the rank drops. Each deletion scan uses $\widetilde O(N)$ work and the number of deletions is at most $n$.

### Lifting until a gap is reached

We give the parameter choices and the termination proof. Use a fixed $D$ with $\det M\le N^D$ for any full-rank coordinate projection of the original weighted list; for instance $D=d(2C+4)$ suffices. Fix
$$
   R>8(D+d+1)/\epsilon,\qquad
   \gamma_j=\epsilon/2-j\epsilon/(4R)\quad(0\le j\le R),
   \qquad \alpha=\epsilon/64,
$$
with $R$ integral. Work with thresholds $\eta_j=N^{-\gamma_j}$, using comparisons by integer powers or dyadic thresholds within a constant factor. Begin by pruning the original list at $\eta_0$ and use primitive lattice coordinates in the remaining span, reduced as above. Projection to independent coordinates preserves leverage, as does a nonsingular coordinate change. If the rank is zero the result is proved. Otherwise record the integral linear map to the original $a_i$'s.

Maintain a count $j$ of successful rank increases, starting at zero. Immediately after any such increase the leverage bound is $\eta_j$, and until the next increase we maintain the relaxed bound $2\eta_j$. The rank is the initial remaining rank plus $j$. Apply the packed search with (4) from this bound and (6). A gap conclusion finishes the construction: if energy is at most $P(b)$ then every nearest lift vanishes, and (4) implies all phases have absolute value at most $\sqrt{2\eta_jP(b)}<1/4$.

Otherwise drop the exhausted indices of the successful search and let $\theta,m_i$ be its point and nearest integers. Replace the remaining vectors provisionally by
$$
                              \bar v_i=(v_i,m_i).
$$
Their rank is at least the old rank $r$, because the exhausted weight loss was $o(1/\eta_j)$. If their rank is $r+1$, prune at the next threshold $\eta_{j+1}$ in these augmented coordinates, stopping if the rank falls to $r$. The total further weight loss is $O(\eta_{j+1}^{-1}\log N)$, which is $o(1/\eta_j)$ since $\gamma_{j+1}<\gamma_j$. These estimates hold even if the attempted increase fails. By comparison with the old matrix $M$, the remaining old $r$ coordinates still span and their weighted matrix is $\succeq(1-o(1))M$.

If the rank remains $r+1$, use primitive lattice coordinates in the new span and reduce them by (5). The new determinant is at most $C_*P(b)\det M$. In fact before changing basis it equals the determinant for the surviving old vectors times the Schur complement
$$
                    \min_\lambda \sum_{\rm surviving}p_i
                                        (m_i-\lambda\cdot v_i)^2
                         \le C_*P(b)
$$
by the witness $\lambda=\theta$. Changing to a basis of the generated lattice divides the determinant by the square of the lattice index in $\mathbb Z^{r+1}$, and reduction preserves it. The new integer map to the original vectors uses the projection dropping the last coordinate before the basis changes. Increment $j$.

If the rank is $r$, the lifts on the surviving indices are a linear form $m_i=\lambda\cdot v_i$. Their old vectors generate a sublattice of $\mathbb Z^r$ of **index at least two**. Otherwise $\lambda$ is integral. On the surviving list the energy inequality gives
$$
                (\theta-\lambda)^\top M(\theta-\lambda)
                             \le 2C_*P(b).
$$
Reduction (5) and (4) give $\|\theta-\lambda\|<1/2$, so the integer $\lambda$ must be zero since $\theta\in[-1/2,1/2]^r$. But then (4) yields $|\theta\cdot v_i|\le\sqrt{4C_*P(b)\eta_j}<1/4$ for **every** old index, including any removed after the search, contrary to a nonzero nearest integer on the search list. Thus the index is at least two. Drop the last coordinate, choose a basis of the surviving old lattice and reduce. The determinant drops by a factor at least four. Keep the old $j$. This step also updates the integral map to the original vectors.

#### Bounds throughout the loop

For explicit accounting take a provisional cap of $b$ failed rank attempts and $R$ successful ones. After each success or the initial pruning, the next at most $b$ failed attempts together delete weight at most
$$
        b\big(N^{2\alpha}\operatorname{poly}(b)
                        +O(N^{\gamma_{j+1}}\log N)\big)=o(N^{\gamma_j}).
$$
The leverage bound $\eta_j$ at the start of this run of failures therefore deteriorates by a factor $1+o(1)$ in the original coordinates of that run. This follows by summing the deleted outer products and using $v_i v_i^\top\preceq\eta_j M_{\rm start}$. Basis changes have no effect on leverage. Thus the relaxed bound used at every search and index test holds up to the caps by induction.

With $f$ failed rank attempts so far, the determinant is at most
$$
                           N^D(C_*P(b))^j\,4^{-f}.                  \tag{7}
$$
The initial passage to a lattice basis divides the determinant by an index square in independent coordinates. All the subsequent estimates were just proved. The constants of the search can be taken uniform for ranks up to $d+R$ and a fixed polynomial vector bound. To verify such a bound without circularity, use the provisional determinant cap $N^{D+1}$ for the reduced matrices and the relaxed leverage bound. Equation (6) gives minimum eigenvalue at least one for large $N$, hence the maximum eigenvalue is at most $N^{D+1}$. Since every weight is at least $N^{-C}$, the reduced vectors have magnitude bounded by $N^{C+D+2}$, which fixes the search constants once for all. The provisional determinant cap follows by (7) for $j\le R$ and sufficiently large $N$. Intermediate lifts are bounded by the old vector sizes times a constant, so the deletion estimates hold with fixed constants as well.

The lower bound (6) would exceed (7) on reaching $j=R$, because the rank is then at least $R$ and $\gamma_R=\epsilon/4$. Even the coarse lower bound $N^{-C(d+R)}$ rules out $f=b$. Hence neither cap is reached. The rank stays bounded, and the final minimum eigenvalue and leverage meet the statement, for example with $c=\epsilon/8$ for all sufficiently large $N$. The sum of all lost weights is $O(N^{\epsilon/2}\operatorname{poly}(b))<N^\epsilon/2$ for large $N$, allowing also the preliminary dyadic replacement of weights.

For the final map $A$ one has $AMA^\top=\sum p_i a_i a_i^\top$ on the surviving indices, so the minimum eigenvalue bound controls its entries by a fixed power of $N$. At any intermediate reduced stage the map can equivalently be recomputed by solving for the original vectors on an independent list of $r$ current ones. This keeps bit lengths polynomial without repeated growth assumptions. All loops have the above deterministic caps, using $\widetilde O(N^2)$ work per outer attempt, and at most $\operatorname{poly}(b)$ outer attempts. Rational matrix operations with fixed dimensions, the small certificate tests and the lattice basis changes are printed by unrolling the polynomial-bit routines; scans and tree reductions cover the long arrays. This proves the result.

## Affine posterior

### Regular product law

Let $Y_i$ be independent random vectors in $\mathbb Z^r$, with $\widetilde O(N)$ indices, each having at most $\operatorname{poly}(b)$ possible labels including a base label of value zero. Denote their values and probabilities by $v_{ia},q_{ia}$. Assume polynomial-in-$N$ value bounds and polynomial-bit dyadic probabilities with $q_{i0}\ge b^{-C_0}$ for a fixed $C_0$. Write
$$
 S=\sum_iY_i,\quad \mu=\mathbb E S,\quad \Sigma=\operatorname{Cov}(S)=LL^\top,
 \quad M=\sum_{i,a}q_{ia}v_{ia}v_{ia}^\top .
$$
Here $L$ is the lower triangular Cholesky factor. In particular $b^{-C_0} M\preceq\Sigma\preceq M$, by the independent-copy variance identity using the base label. Suppose for some fixed $c>0$
$$
       \lambda_{\min}(\Sigma)\ge N^c,\qquad
         \max_{i,a}|L^{-1}v_{ia}|\le N^{-c}.                       \tag{1}
$$
Use a fixed exponent $C_1>30+2C_0$. Suppose that for $\theta\in[-1/2,1/2]^r$, if any $|\theta\cdot v_{ia}|\ge1/4$ among positive-probability labels then
$$
                 E(\theta)=\sum_{i,a} q_{ia}\|\theta\cdot v_{ia}\|_{\mathbb T}^2
                                      \ge b^{C_1}.                  \tag{2}
$$

Given a polynomial-bit rational matrix $D$ with $r$ columns, and a realisation $y=DS$, one can sample $S$ conditionally on $DS=y$, with total variation error $\nu$ averaged over $y$. The work and printing costs after preprocessing are $\operatorname{poly}(b)$ per call. Preprocessing consists of $\operatorname{poly}(b)$ additive sums of site records computable in $\operatorname{poly}(b)$ work per site. The statement is uniform over the matrix, and the guarantee holds for each $y$ up to its posterior tail error as made precise below. It can also be used with extra random variables independent of this product law when choosing the matrix.

### Point probabilities near the mean

Put $B=b^2$ and $T=b^6$. For any integer $x$ with $z=L^{-1}(x-\mu)$ satisfying $|z|\le B$,
$$
   \Pr(S=x)=(1+o(1))
       \frac{\exp(-|z|^2/2)}{(2\pi)^{r/2}\det L}.                     \tag{3}
$$
The comparison is uniform and the probability can be evaluated to relative error $\nu$ in $\operatorname{poly}(b)$ work from the additive records. Moreover $\Pr(|L^{-1}(S-\mu)|>B/2)=\nu$.

For a proof define $X_i=L^{-1}(Y_i-\mathbb EY_i)$, $U=\sum_i X_i$, and
$\mathcal M(w)=\mathbb E e^{w\cdot U}$ for complex vectors using bilinear products. For $|w|\le 10(r+1)T$ one has a branch at zero of each site log moment and
$$
                   \log\mathcal M(w)=\tfrac12 w\cdot w+o(1).         \tag{4}
$$
Indeed $|X_i|\le 2N^{-c}$, $\sum_i\mathbb E|X_i|^2=r$, and $\sum_i\mathbb E X_i X_i^\top=I_r$. The sum of the exponential remainders is $O_r(T^3N^{-c})$, and the logarithm corrections are $O_r(T^4N^{-2c})$. The real form gives the stated tail bound by exponential Markov in each signed coordinate.

Tilt the law by $e^{\lambda\cdot U}/\mathcal M(\lambda)$, with $\lambda=z$. The site probabilities change by factors in $[1/2,2]$ by (1). For frequency $\theta\in[-1/2,1/2]^r$, the modulus of the tilted characteristic function of $S$ at $2\pi\theta$ is at most
$$
                      \exp(-c_1 b^{-C_0} E(\theta)).
$$
This follows by multiplying the site bounds from one minus the squared modulus and retaining the base-label pairs in the two-copy expectation of $1-\cos$. If any phase before reduction is large use (2). Otherwise $E=\theta^\top M\theta\ge\theta^\top\Sigma\theta$. In this latter case one may improve the estimate to $\exp(-c_2\theta^\top\Sigma\theta)$, since all single phases have absolute value below $1/4$, so every pair difference has absolute value below $1/2$ and all pairs can be used in that same expectation.

Apply the lattice inversion formula with $\xi=2\pi L^\top\theta$. Its central cube $[-T,T]^r$ is contained in the transformed integration region by (1). The omitted integral in $\xi$-coordinates is at most $2^{-b^9}$ for large $N$, by the preceding bounds and the polynomial upper bound on $\det L$. Hence the tilted probability times $(2\pi)^r\det L$ equals, up to that error,
$$
            \int_{[-T,T]^r}
              \exp\big(\log\mathcal M(\lambda+i\xi)
                         -\log\mathcal M(\lambda)-i z\cdot\xi\big)\,d\xi .
                                                                     \tag{5}
$$
By (4) the integrand is $e^{-|\xi|^2/2}$ times $1+o(1)$ uniformly. The integral is $(2\pi)^{r/2}+o(1)$. Undoing the tilt multiplies by
$\mathcal M(z)e^{-|z|^2}=\exp(-|z|^2/2+o(1))$. This proves (3).

For computation, store $\mu,\Sigma$ and the coefficients through total degree $Q=b^{10}$ of
$$
       \sum_i \log\!\left(
           \sum_{j=0}^{Q}\frac{\mathbb E[(w\cdot(Y_i-\mathbb EY_i))^j]}{j!}
                     \right) \pmod{\text{total degree }> Q}.          \tag{6}
$$
All are sums of site data before the common substitution $w=L^{-\top}w_{\rm new}$. Fixed-dimensional polynomial arithmetic computes each summand, with polynomial-bit common denominators by the common dyadic precision and factorial bounds. One can clear denominators before summation. On the central complex box of (4), scaling each substituted argument by a scalar of modulus at most two still keeps the site exponential argument uniformly small. The site log moment is analytic and bounded by one there. Cauchy's estimate in this scalar gives truncation error $O(2^{-Q})$ through degree $Q$, and its coefficients are precisely those obtained by (6) and substitution.

Use the polynomial log moment in (5), Taylor expand the exponential to degree $O_r(T^2+b^{10})$ with a sufficiently large constant, and integrate monomials. The exponent is $O_r(T^2)$ by (4) and its exact real part is nonpositive. The Taylor and logarithm errors can thus be kept at most $2^{-b^8}$ on the cube. Use polynomially many guard bits for the Cholesky operations, determinant and coefficients on all these fixed-dimensional boxes as in [[CONDITIONAL_POLYNOMIAL_SUMS]]. The tilted integral has a uniform positive lower bound. Undoing the tilt and computing the elementary constants to sufficient relative precision proves the required relative accuracy. All exponents have polynomial-bit magnitude bounds and logarithms of probabilities in (3) have size polynomial in $b$.

### An affine slice

Clear denominators in $DS=y$ and use integer normal form to obtain its full solution set
$$
                     x=x_0+Uk,\qquad k\in\mathbb Z^s
$$
with linearly independent columns of $U$. If there are no solutions, give a bounded fallback. If the solution is unique, return it. These operations use the polynomial integer algorithms cited in [[AFFINE_LATTICE_POSTERIORS#Inverse lattice decomposition|Inverse lattice decomposition]]. In the metric $\Sigma^{-1}$, reduce the columns of $U$ by the same basis reduction as in (5) of that result. Let $\ell_j$ be their Gram–Schmidt lengths. They satisfy $\ell_{j+1}\ge\ell_j/\sqrt2$ and all size-reduction coefficients are bounded by $1/2$.

Let $k^*$ be the real minimiser of $|L^{-1}(x_0+Uk-\mu)|^2$, computable by rational linear algebra. For any $x$ in this slice with $|L^{-1}(x-\mu)|\le B$,
$$
                        |k_j-k_j^*|\le C_r B/\ell_j .                 \tag{7}
$$
Indeed projection of $U(k-k^*)$ onto the successive orthogonal directions gives $|k_j-k_j^*+\sum_{l>j}\gamma_{jl}(k_l-k_l^*)|\le B/\ell_j$ for $|\gamma_{jl}|\le1/2$. Apply backward substitution using $\ell_l\ge 2^{-(l-j)/2}\ell_j$.

Split the indices at the first $\ell_j>1$, calling it and all later ones the long indices. All long lengths are at least $2^{-r/2}$; the other indices form a short prefix with lengths at most one. Either part may be empty. Enumerate the long integer tuples in the boxes from (7), enlarged by two at each endpoint. There are $\operatorname{poly}(b)$. For each such tuple $l$, compute the real short-coordinate minimiser $k^*(l)$ and the minimal squared distance $d(l)^2$ to the mean with the long part fixed. Put $d_*^2=\min_l d(l)^2$, using a fallback if the list is empty or $d_*>B/2$. All squared lengths and distances are rational and bit lengths are polynomial, so these tests can be exact. A slice containing even one point within radius $B/2$ of the mean in this metric cannot require fallback.

Propose a uniform long tuple from the list, and independent uniform short integers in
$$
              \lfloor k_j^*(l)\rfloor+
                  [-\lceil C_r B/\ell_j\rceil-2,\,
                    \lceil C_r B/\ell_j\rceil+2]\cap\mathbb Z .
$$
Here the interval of integers is translated by the indicated floor. The numbers of choices are independent of the long tuple. The analogue of (7) for the short prefix ensures that every slice point within radius $B$ is covered. All candidates have the same proposal probability. Reject outside this radius. For remaining candidates accept with probability
$$
                   \frac{\Pr(S=x)}
                 {2(2\pi)^{-r/2}(\det L)^{-1}e^{-d_*^2/2}}.            \tag{8}
$$
It is at most one by (3) for all large $N$. Conditional on acceptance the law is exactly the desired conditional product sum restricted to radius $B$.

The mean acceptance probability on any non-fallback slice is at least an inverse polynomial in $b$. Choose a minimising long tuple, of probability at least $b^{-O(1)}$, and short coordinates within $2/\ell_j$ of the corresponding real minimisers. There are at least $c/\ell_j$ such integers at each short coordinate, so the chance of all these restrictions is at least $c_r B^{-r}$. The squared distance is then at most $d_*^2+C_r'$ by Gram–Schmidt and the length ratios, using orthogonality to the residual at the minimiser. This is within $B^2$, and (3) gives a constant acceptance lower bound there. This proves the claim.

Use polynomially many attempts in $b$, with the exponent chosen to make exhaustion probability $\nu$. Sample all bounded uniform integers by rejection from a binary interval, with $b^2$ attempts, and use polynomial precision and fair bits for (8). The errors of these choices and evaluations are $\nu$ even after all attempts. At fixed $y$ the conditional sampling error is bounded by $\nu$ plus the posterior probability of $|L^{-1}(S-\mu)|>B/2$, since a fallback slice has no point within radius $B/2$, and otherwise we discard only points beyond $B$. Averaging proves the assertion.

### Application with arbitrary label weights

Suppose at each site an independent categorical choice $a$ of probability $p_{ia}$ gives an integer vector $a_{ia}\in\mathbb Z^d$ bounded by $N^C$, with $\operatorname{poly}(b)$ choices per site. Use a most probable label as label zero. For the initial exposition assume polynomial-bit rational probabilities. Apply [[AFFINE_LATTICE_POSTERIORS#Inverse lattice decomposition|Inverse lattice decomposition]] to all positive-probability differences $a_{ia}-a_{i0}$, $a\ne0$, with these probabilities as weights. Labels of probability less than $N^{-C'}$, for a sufficiently large fixed $C'\ge C+2$, may first be marked exceptional. Together with the exceptional indices of the lattice theorem the total exceptional weight is at most $N^\epsilon$ for any fixed $\epsilon>0$, using a smaller exponent in that theorem. The nonexceptional differences are $A v_{ia}$ in its normalised integer coordinates, with $v_{i0}=0$. Use the theorem with a polynomial threshold $P(b)\ge 8 b^{C_1+2}$, where $C_1$ also takes account of the polynomial label count bound.

Independently flag site $i$ with probability $e_i$ equal to its total exceptional mass. On a flag use an exceptional label with the conditional probabilities. Otherwise choose among the ordinary labels with the conditional probabilities $q_{ia}=p_{ia}/(1-e_i)$. These latter probabilities may be rounded to a common dyadic grid of sufficiently high polynomial precision before defining the product experiment. Their positive lower bound is an inverse polynomial in $N$, so rounding them to relative error $\nu$ while keeping the sum one changes the whole law by $\nu$. Use that $1-e_i\ge p_{i0}\ge b^{-C_0}$, choosing $C_0$ with slack. Denote the flag set by $H$. The total vector of the original labels is
$$
            T=\sum_i a_{i0}
                  +\sum_{i\in H}(a_{ia_i}-a_{i0})+A S,\qquad
             S=\sum_{i\notin H}v_{ia_i}.                              \tag{9}
$$

For all but probability $\nu$ over the flags, the ordinary sum conditional on $H$ satisfies (1) and (2). In rank zero it is constant and nothing is needed. To prove the assertion in positive rank, write $M_0=\sum_{\rm ordinary}p_{ia}v_{ia}v_{ia}^\top$ and let $M_H$ be the analogous sum of $q_{ia}$ over unflagged sites. Before the negligible rounding, $\mathbb E M_H=M_0$. Each site's contribution in the metric of $M_0$ has norm at most $N^{-c'}$ by the leverage conclusion of the lattice theorem. For any unit vector in that metric the scalar quadratic forms are independent, nonnegative, bounded by $N^{-c'}$, with summed expectation one. The bounded-variable exponential estimate and a fixed sufficiently fine net in the fixed dimension give $M_0/2\preceq M_H\preceq 2 M_0$ except with probability $\nu$. Rounding with relative error $\nu$ only requires constant slack in these bounds. The comparison of $\Sigma$ with $M_H$ and the lattice theorem give (1) for a possibly smaller $c>0$.

Similarly write $E_0(\theta)$ for the full ordinary energy with the $p_{ia}$, and $E_H(\theta)$ for the unflagged energy with the $q_{ia}$. Its expected value is $E_0$ before rounding. Each site contributes at most one, so at a fixed $\theta$ of $E_0\ge P(b)/2$, the lower tail below $E_0/2$ has probability at most $e^{-c'P(b)}$. Use a regular net of mesh $N^{-C''}$ in the fundamental cube for a sufficiently large constant $C''$. Both energies are Lipschitz with polynomial-in-$N$ bounds by the polynomial vector sizes, so this mesh can incur at most unit additive error. The polynomial net size and the exponential bound show that, except with probability $\nu$, every $\theta$ with $E_0>P(b)$ has $E_H\ge b^{C_1}$. If any unflagged positive label has phase of absolute value at least $1/4$ before taking residues, the lattice theorem forces $E_0>P(b)$. This proves (2).

Consequently the following procedure is available. Given any initial product draw, retain the exceptional **sum** in (9), and the additive mean, covariance and log-moment records of the ordinary sites. Also retain an observation $DT$, for a polynomial-bit rational matrix $D$ chosen independently of the ordinary label draws conditional on the flags and exceptional data. The ordinary draws can then be forgotten. Draw $S$ by the affine procedure above with map $DA$ and the observed right side adjusted by the deterministic and exceptional contributions. Return (9) with this new $S$. The joint law of the retained quantities and $T$ is reproduced up to total variation $\nu$. Indeed the proof applies conditional on the entire flag and exceptional configuration and any supplied independent external variables. The algorithm uses only the indicated summaries of that configuration. This statement is a resampling result conditional on the supplied summaries, and does not require access to a sample of the flags given $DT$ alone.

All retained records are sums of site functions of just the original label, with polynomially many polynomial-bit coordinates in $b$. The ordinary label for a flagged site need not be generated. For a batch one can sample the original labels by fixed masks and recover all the integer and cleared-denominator sums by [[ALL_FIXED_BREAKPOINTS#Finite banks|Finite banks]], approximating cumulative probabilities to a sufficiently fine grid. These marginal approximations cost $\nu$ by total variation coupling to the product experiment. In a larger calculation the same records can be included as terminal lists of [[ALL_FIXED_BREAKPOINTS]]. The inverse decomposition costs $\widetilde O(N^2)$ for the fixed input list; the remaining per-column work is $\operatorname{poly}(b)$. If the supplied metadata are malformed the finite procedures can give bounded fallback on rank, size or precision failures, since the proved guarantees only require the good product histories.

The argument at this point needs polynomial-in-$N$ integer value bounds in fixed dimension and the availability of the additive metadata for the specified list. It does not yet supply a way to recover new metadata for arbitrarily chosen subsets conditional on a previous aggregate.

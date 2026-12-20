# Wick contractions with a hidden mean

[Master](../../MASTER.md) · **Proposed proof**

The calculation uses independent Gaussian Wick ordering even when the supplied table has a hidden mean. The second argument gives the approximation and the third makes its evaluation deterministic.

1. [Rechecking the norm after Wick contraction](#recursive-wick-contraction)
2. [Contracting Wick sums with unknown concentrated Gaussian shifts](#hidden-shift-wick-contractions)
3. [Deterministic contraction from one partially observed Gaussian table](#deterministic-hidden-shift)
4. [Precision and cancellation details](#precision-details)

Section and equation numbers are local to each argument.

<a id="recursive-wick-contraction"></a>

## Rechecking the norm after Wick contraction

The contraction theorem [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md) computes every term **exactly** at the stated cost when each leaf has paid one order and there is at least one order paid. For approximation, there is a different rule which removes the leaf condition entirely. It uses a weight bound on one vertex per component in empirical $L^2$ only. No clock or matrix-query structure is needed in the lemma itself.

### Theorem

Put $\epsilon=n^{-1/2}$ and $\widetilde O$ for fixed powers of $1+\log n$. Use independent standard real Gaussian tables $G^{(m)}$ on $[n]^2$. Take a fixed graph $D$ with named oriented edges, parallel edges and loops allowed, and no isolated vertices. Write $e,v,t$ for its edge, vertex and connected-component counts and $r=e-v+t$ for its total cycle rank. Use **unrestricted** labels and fixed unary weights $w_x$ at the vertices. For each component all but possibly one weight have maximum $\widetilde O(1)$. The exceptional weight need only have $\|w_x\|_{2,\rm emp}\le\widetilde O(1)$, where $\|w\|_{2,\rm emp}^2=n^{-1}\sum_i w(i)^2$. Write
$$
   F_D=\epsilon^{e+h}\sum_{\lambda:V(D)\to[n]}
      \prod_{x\in V(D)} w_x(\lambda(x))
        :\!\prod_{a\in E(D)}
                    G^{(m_a)}_{\lambda(s_a)\lambda(t_a)}\!:,
                      \qquad h\ge t.                               \tag{1}
$$
The exponent $h$ may be any fixed real number for the estimate. In the applications it is an integer. A polylogarithmically bounded overall multiplier is allowed. All assertions hold conditionally when the coefficients and graph are deterministic given public data, with the Gaussian tables independent of those data.

For each integer $k\ge0$ there is a fixed finite combination of ordinary graph evaluations $\widehat F_D$ such that
$$
         \|F_D-\widehat F_D\|_{2,G}\le\widetilde O(\epsilon^{k+1}).
                                                                    \tag{2}
$$
Every ordinary connected graph evaluated has cycle rank $\le k$. In particular the arithmetic and fixed-stage printing costs are
$$
                              O(n^{2+\lceil k/2\rceil}).
$$
For $k=0$ all the evaluations are forests. All intermediate numbers on polynomial boxes have polynomial magnitude and the calculation has at most polynomial error amplification. When (1) has a known or analytically factored scalar multiplier $\sigma$, (2) is multiplied by $|\sigma|$.

It suffices in (1) to have one weight per component of empirical second norm $\widetilde O(\epsilon)$, with all others of polylogarithmic maximum, and take $h=0$. Divide those weights by $\epsilon$ first. The number of leaves and their positions are arbitrary. The graphs and all exponents are fixed independently of $n$.

### Proof

First, for any fixed even moment,
$$
   \|F_D\|_{2a,G}\le\widetilde O_a(\epsilon^{e-v+h})
                    \le\widetilde O_a(\epsilon^r).                  \tag{3}
$$
For second moments this is the coefficient norm calculation of [open wick interface](graph-bounds.md#open-wick-interface). The ordered edge list determines every vertex label, so the squared sum of coefficients before normalization is at most $\prod_x \sum_i |w_x(i)|^2=\widetilde O(n^v)$. Symmetrization contracts and the Wick inner product costs only a fixed factorial. For higher even moments pair the $2a$ copies of the Wick monomial using only edges between copies. This formula follows by multiplying the Hermite generating functions and taking expectation. Each pairing contracts coefficient tensors slot by slot on distinct copies. The scalar obtained is bounded by the product of the Frobenius norms. To see this, repeatedly merge two tensors by contracting all indices between them, permuting slots to perform a matrix multiplication and using $\|AB\|_F\le\|A\|_F\|B\|_F$. Outer products preserve the product norm. The number of pairings is fixed. This proves (3), and also the usual bound of fixed moments by the second norm for bounded-degree Gaussian polynomials by applying the same argument to symmetric coefficient tensors degree by degree.

If $r>k$, return zero using (3). Otherwise proceed recursively. A compatible pair of edges of the same name identifies their source labels and their target labels and removes both edges. A partial matching of $p$ such pairs leaves a Wick product on $e'=e-2p$ edges with the original normalization. Multiply weights at merged vertices. Any resulting isolated vertex contributes a scalar sum, to be computed directly.

The identity used in the recursion depends on connectivity.

* For one connected component, form the **ordinary** evaluation of (1) with the same scaling. Subtract a copy of the Wick evaluation of each nonempty partial matching quotient, retaining the original scaling and multiplying by the isolated-vertex sums. Indeed the ordinary product equals the sum over partial pairings of the matched covariances times the Wick product on the remaining positions. This follows by multiplying the Hermite generating function by the exponential of half the covariance form and polarizing in all edge slots, also at coincident labels.
* With several components, form the product of the separate **Wick** evaluations. Distribute the exponent $h$ among them, giving each at least one. Subtract the same sort of Wick evaluations of quotients, now only for nonempty partial matchings with **every pair between distinct original components**. This follows by multiplying Wick generating functions, which leaves the exponential of the cross covariances only. It is essential that there is no internally matched pair in this second operation.

All recursive Wick evaluations have fewer edges than the parent. We check that each with at least one edge satisfies the hypotheses of (1), up to polylogarithmic factors. This check is made before expanding any more pairs.

#### Restoring one edge per pair

In the first operation take the whole connected graph as a single cluster. In the second operation cluster the original components by the equivalence relation generated by the pairs linking them. Unmatched components are unchanged. In a matched cluster write $l$ for the number of original components, $h_0\ge l$ for the exponent assigned to them, $p$ for the number of pairs in that cluster, $i$ for the number of newly isolated vertices after identification, and $a$ for the number of remaining components with edges.

With **one edge restored per pair** the quotient of the cluster is connected. Indeed both edges of a pair have the very same image after identification. Restoring just one gives the full graph image with parallel copies suppressed at those pairs, and each cross pair links the images of its original components. Thus
$$
                            i+a\le p+1.                            \tag{4}
$$
If all weights have bounded maximum, absorbing $n$ per isolated sum into the normalization gives exponent
$$
                    h'=h_0+2p-2i\ \ge\ l+2a-2.                     \tag{5}
$$
In particular $h'\ge a$ whenever $a\ge1$. When $a=0$ the sum has become a scalar. If $l\ge2$ it costs at most a polylogarithm by (5). The only other case is the complete disappearance of the whole graph in the connected operation. This scalar can cost an extra $\epsilon^{-1}$ in magnitude, but is evaluated exactly and multiplies no recursive error.

#### Concentrated weights

There are at most $l$ exceptional weights in a cluster. Leave at most one in each surviving component, with the same empirical second norm convention. Every additional exceptional weight there can be bounded in maximum at cost $\epsilon^{-1}$ by the elementary second norm bound. At an isolated vertex with $d$ exceptional weights, after extracting $n$, use Cauchy–Schwarz on up to two weights, spending only $(d-2)_+$ factors of $\epsilon^{-1}$ on the remaining ones. If $a\ge1$ the total number spent is at most $l-1$, since at least one of any nonempty exceptional list needs no such bound. Subtracting this from (5) still leaves at least $2a-1\ge a$. Explicitly multiply each weight paid for by $\epsilon$ and reduce the new exponent by one. If $a=0$ at most $(l-2)_+$ such factors are spent, so the earlier scalar estimates still hold. These are upper bounds on the number spent even if some exceptional weights have zero norm. No division by their norms is needed.

Summing over clusters gives the hypotheses for every nonscalar recursive call. In the disconnected operation a vanished matched cluster always has $l\ge2$, precisely because all pairs are cross pairs. This prevents a negative-power scalar from multiplying a retained approximation.

#### Error and cost

Induct on the edge count. Dropping a large-rank quotient by (3) costs $\widetilde O(\epsilon^{k+1})$ for each fixed even norm. The products in the disconnected operation preserve these estimates, by a telescoping difference, Hölder and (3), using any needed higher fixed even powers in the induction. All approximate factors are also bounded in every fixed even norm by the same induction. Sums over the finitely many matching choices do not affect the exponent. This proves (2).

Only connected ordinary sums of cycle rank at most $k$ are needed. Trees take $O(n^2)$ by leaf messages. For $k\ge1$ the elimination part of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md) takes $O(n^{2+\lceil k/2\rceil})$ per connected graph. The schedule is fixed and every weight update, isolated-vertex sum, scalar multiplication and graph evaluation uses fixed arity products and bounded-depth stages of sums with polynomial fan-in. On polynomial boxes this gives both claims on numerical size and sensitivity. The ordinary operations have fixed index schemes for printing. Dyadic safeguards and the NAND implementation of [local computation](../theorems/LOCAL_COMPUTATION.md) incur only polylogarithmic overhead for any fixed inverse-polynomial final tolerance. This proves the theorem. $\square$

### Consequence for an expansion

Suppose a fixed collection of unrestricted Wick sums with site coefficients as in [open wick interface](graph-bounds.md#open-wick-interface) admits the following organization after **global cancellations**. In every nonempty connected component at least one vertex has a factor with empirical second norm at most $\widetilde O(\epsilon)$, with polylogarithmic maximum for the remaining factors. A shared $\epsilon$ cannot be used in two components. Then every order $k$ costs at most the exponent in this theorem to approximate that collection through root error $\widetilde O(\epsilon^{k+1})$. This applies in particular when uncharged outputs must lead to a later input as in [observable adjoints](adjoints.md#observable-adjoints), even if a leading **input** at an isolated leaf has nonzero mean. A shift of the Gaussian law of the evaluation matrix would require an additional calculation. The theorem here concerns iid Gaussian evaluation conditional on all coefficients.

<a id="hidden-shift-wick-contractions"></a>

## Contracting Wick sums with unknown concentrated Gaussian shifts

Suppose that a matrix table has an unknown mean of bounded rank and has been compressed orthogonally by a bounded number of unknown Gaussian observations. The table itself is supplied. Its mean entries and the diagonals of the removed orthogonal projections can have order one. There is a half-budget contraction rule even when those observations are unavailable. It uses the observed table to estimate the portions of **path products** concentrated at a small set of labels. Arithmetic on those portions requires only separated unary factors. The remaining graph is controlled by a fractional matching bound. A change to the Wick recursion keeps degrees from dropping below the threshold needed for this argument.

### 1. Statement

Throughout $\epsilon=n^{-1/2}$ and $\widetilde O$ allows fixed powers of $1+\log n$. A negligible error is smaller than every fixed inverse polynomial in $n$. The graph, numbers of matrix names and all rank bounds are fixed. The observed real tables have law
$$
                 X^{(a)}=m^{(a)}+Q_{V_a}G^{(a)}Q_{U_a},              \tag{1}
$$
where $G^{(a)}$ are independent $n$ by $n$ standard real Gaussian matrices. The matrices $Q$ project onto orthogonal complements. Assume
$$
 \dim U_a,\dim V_a,\operatorname{rank}(m^{(a)})\le r,\qquad
 \epsilon\|m^{(a)}\|_F\le\widetilde O(1),\qquad
 \|m^{(a)}\|_{\max}\le\widetilde O(1).
                                                                    \tag{2}
$$
These parameters are fixed, possibly under conditioning. Only the $X$ and the unary weights below are provided to the algorithm. The constants in its construction may use $r$ and uniform bounds in (2). Sides and names may be reused arbitrarily.

Use a directed multigraph $D$ without isolates, with $e$ named edges. Vertex labels run unrestricted over $[n]$. At vertex $x$ put a unary factor $w_x$ of polylogarithmic maximum. It may also have a fixed number $a_x$ of extra unary factors of ordinary **unnormalized** $\ell^2$ norm at most a polylogarithm, called ports. Denote the full product by $w'_x$. All weights are fixed under the conditioning of (1). Suppose
$$
                      \deg x+a_x\ge2\quad\text{for every }x.       \tag{3}
$$
The Wick convention is that of independent standard entries, even at the observed tables. Write
$$
       F_D(X)=\epsilon^{e+h}
          \sum_{\lambda:V(D)\to[n]}\prod_x w'_x(\lambda x)
             :\!\prod_{\alpha\in E(D)}
               X^{(a_\alpha)}_{\lambda(s_\alpha)\lambda(t_\alpha)}\!: .
                                                                    \tag{4}
$$

**Theorem.** For $h\ge1$ fixed and every integer $k\ge0$ there is a randomized calculation using no access to any $m,U,V,G$ such that
$$
       \|\widehat F_D-F_D\|_2\le\widetilde O(\epsilon^{k+1}),\qquad
       \text{work}\le\widetilde O(n^{2+\lceil k/2\rceil}).          \tag{5}
$$
The norm includes the observations and the algorithm's private randomness. For $k\ge1$ the power can be reduced to $9/4+\lfloor(k-1)/2\rfloor+\delta$ for any fixed $\delta>0$. Under dyadic and uniform input assumptions specified in §8, both the printing and circuit bounds have the same exponents. For $k=0$ returning zero suffices in (5).

Consequently ordinary polylogarithmic vertex weights and the condition $h\ge\ell+1$, with $\ell$ the number of leaves, suffice in (4). Spend one power of $\epsilon$ on a constant port at each leaf. We also give a version without the spare power in §7. Known scalar multipliers simply multiply the error bound. The theorem concerns the Gaussian graph calculation, leaving to an application the derivation of the graph list and access to its actual weights.

The need for some structural operation beyond a static cycle-rank test is visible in a simple example. Subdivide every edge of any connected cubic graph once. Orient all edges from the old vertices to the subdivision vertices. Give every edge a separate matrix name with $m_{ij}=\mathbf1_{\{i=1\}}$ and empty frames. With unit weights, the expectation of (4) is precisely $\epsilon^h$ since each old vertex must have label 1 and every subdivision vertex is free. This holds for cubic cores of arbitrarily large treewidth. Their edge amplitudes concentrate in low-rank path products.

### 2. Color splitting and an unused table

Let $p=e+1$. For each name independently add $p$ Gaussian tables $Y_j$, independent of the observed data, whose joint covariance at each entry is $pI-\mathbf1\mathbf1^\top$, with distinct entries independent. For example use $\sqrt p$ times each of $p$ independent tables minus their average multiplied by $\sqrt p$. Set $X_j=X+Y_j$ and note $X=p^{-1}\sum_j X_j$. Then (4) equals the average over all $p^e$ assignments of one color $j$ per edge of the same Wick sum on the $X_j$ using formal covariance $pI$ on the enlarged list of entry names. Indeed the averaging map sends that covariance to $I$. Equivalently substitute it into the Wick generating function before polarizing the $e$ individual slots. This identity holds pointwise, including repeated entries.

Fix an assignment. Some color $b$ is unused. It will supply path information throughout the entire recursive calculation of this assignment. Suppress the name index and let
$$
             \Pi H=H-Q_V H Q_U,\qquad L_j=\Pi Y_j .
$$
Here $\Pi$ is an orthogonal projection on the matrix space with its Frobenius inner product. Its **values** have matrix rank at most $2r$. Condition for analysis on all $L_j$ and the full unused table $X_b$, for every name. The remaining tables now have the joint law
$$
              X_j=m+L_j+\sqrt p\, Q_V G_j Q_U,\qquad j\ne b,
                                                                    \tag{6}
$$
with independent standard residual tables. Indeed the projected complements of $G+Y_j$ have covariance $pI$ across colors on that complement, and are independent of all $L_j$. Only the unused color enters the construction of new unary factors below.

Introduce independent auxiliary standard Gaussian tables $H_j$ and the complex matrices
$$
        T_j=\epsilon(m+L_j+\mathrm i\sqrt p\,\Pi H_j),\qquad
        R_j=\epsilon\sqrt p\,Q_VG_jQ_U,\qquad \mathrm i^2=-1 .
$$
For a polynomial in the normalized tables $\epsilon X_j$, its Wick ordering at formal covariance $p\epsilon^2 I$ is obtained by the following operation. Substitute $T_j+R_j$, Wick order only the residual $R$ factors with their true centered covariance, and average over the $H_j$. This is the generating-function identity since the imaginary shift supplies the missing negative quadratic form on $\operatorname{range}\Pi$. The same operation applies to products of polynomials where all residual slots are Wick ordered **jointly**. The auxiliary $H_j$ for evaluation colors are never used by the algorithm.

For the unused color, independently sample $H_b$ and form the accessible matrix
$$
                         B_b=\epsilon(X_b+\mathrm i\sqrt p\,H_b).
$$
In (6) also condition on this additional randomness. The following observation concerns the law before this conditioning. Products of entries of the $T_j$, without conjugates, have the same expectations as when every color is replaced by the one matrix $B_b$ of its respective name. In fact the means are $\epsilon m$ and the covariances without conjugates between any colors of the same name are $-\epsilon^2\Pi$ as operators on entries, zero across names. For $T$ this follows from $(p\delta_{jl}-1)\Pi-p\delta_{jl}\Pi=-\Pi$. For $B_b$ it follows from $pI-\Pi-pI=-\Pi$. Apply the Gaussian moment formula by complex linearity. This equality holds for repeated colors and after transposes.

### 3. Estimating path products in maximum norm

Consider any fixed nonempty path word $P$ in the normalized matrix slots and their transposes, with diagonal matrices of products of the original **ordinary** unary weights interleaved at internal vertices. Endpoints are the two free matrix indices, possibly to be identified later. There are only finitely many words needed, even after arbitrary identifications and deletions of original slots, since no ordinary unary occurrence is duplicated within a word. No port appears inside such a word.

Outside negligible probability the following bounds hold simultaneously:
$$
 \begin{gathered}
     \|T_j\|_{\rm op}+\|B_b\|_{\rm op}\le\widetilde O(1),
       \qquad\|T_j\|_{\max}\le\widetilde O(\epsilon),\\
     \operatorname{rank}P(T)\le 5r,\qquad
     \|P(T)\|_{\rm op}\le\widetilde O(1),\qquad
           \|P(B_b)-P(T)\|_{\max}\le\widetilde O(\epsilon).        \tag{7}
 \end{gathered}
$$
The first line uses (2), Gaussian coordinate tails and the standard spectral bound for normalized Gaussian matrices, also valid for the projected pieces by triangle inequality. For instance a $1/4$-net of the unit sphere of size at most $9^n$ on each side and the scalar Gaussian tail prove a constant spectral bound off $\exp(-c n)$ and all fixed moment bounds. Each $T_j$ has rank at most $r+2r+2r$. The expectations of the two path products agree by §2.

For their fluctuations, each entry of either path product is a polynomial of bounded degree in the underlying independent standard normals. The Euclidean norm of its gradient is bounded by $C\epsilon$ times a product of the operator and diagonal norms with ones added, by differentiating one slot at a time. Each normalized matrix slot depends on the underlying Gaussians by a linear map of Frobenius operator norm $O(\epsilon)$ plus a shift. Thus the Gaussian Poincaré inequality bounds each variance by $\widetilde O(\epsilon^2)$, using the same spectral moment estimates. This inequality for polynomials follows immediately from the orthonormal Hermite expansion, where the squared gradient expectation weights degree $l$ by $l$. The real and imaginary parts can be treated separately. For degree $\le e$ the $2a$ norm of the centered polynomial is at most $C_e a^{e/2}$ times its second norm, for integers $a\ge1$. One may see this by expanding each homogeneous chaos into Wick tensors as in [recursive wick contraction](contractions.md#recursive-wick-contraction). Every pairing across copies is bounded by the product of the tensor norms, and at most $(2ae)^{ae}$ pairings occur. Take $a=\lceil 1+\log n\rceil$ with extra logarithmic slack and use a union bound to get (7). No concentration is claimed for a path with an arbitrary data-dependent diagonal in its interior.

#### Visible low-rank approximation

We need a deterministic fact. Suppose a complex table $B$ differs entrywise by at most $\eta=\widetilde O(\epsilon)$ from a rank-$r_0$ table $A$ of polylogarithmic operator norm, with $r_0$ fixed. We can take $\eta\ge\epsilon$ and known. Given $B$ alone, $\widetilde O(n^2)$ arithmetic and comparisons produce
$$
        C=\sum_{\nu\le O_{r_0}(\log^2 n)} u_\nu v_\nu^\top,\qquad
        \|u_\nu\|_2,\|v_\nu\|_2\le\widetilde O(1),\qquad
                         \|C-A\|_{\max}\le O_{r_0}(\eta).          \tag{8}
$$
All these norms of vectors are ordinary Euclidean norms. The construction has a fixed layout with comparisons and polynomial magnitude and precision guards. A direct maximum-pivot outer product without controlling its support need not have the required two norm bounds.

For the proof, the singular value decomposition of $A$ gives nonnegative vectors $a,b$ of polylogarithmic second norm with $|A_{ij}|\le a_i b_j$. For instance put the square roots of the singular values on both factors and take row norms of those factors. For each pair of dyadic scales $u,v$ from $2^{-\lceil2\log_2 n\rceil}$ through $2^{\lceil2\log_2 n\rceil}$ form the bipartite graph
$$
                           |B_{ij}|>\eta+uv.
$$
It has a cover of cost $\widetilde O(1)$ with cost $u^2$ per row and $v^2$ per column. Indeed use all $a_i>u$ and $b_j>v$. Compute a cover of at most twice this cost by a row-major sweep. Start each vertex with its cost as remaining budget. At a present edge assign the minimum of its remaining endpoint budgets to that edge and debit both vertices. The vertices with zero remaining budget cover all edges. Their cost is at most twice the mass assigned to edges. Any cover costs at least the assigned mass by checking the budgets of its vertices. This is a fixed scan with one row register and carried column registers, hence has quadratic circuit size per pair of scales.

Give each row its largest selected scale $\widehat a_i$ over all covers, using the bottom scale by default, and similarly $\widehat b_j$ for columns. The sums of their squares are polylogarithmic by the total cover costs. In particular no selected scale is the top scale at large $n$. The graph tested at $2\widehat a_i,2\widehat b_j$ cannot have edge $ij$, so
$$
                 |B_{ij}|\le\eta+4\widehat a_i\widehat b_j.
$$
Group rows and columns into bins with the same assigned scale. In a block of scales $u,v$ with $uv\le\eta$ use zero. In each remaining block the initial maximum is at most $5uv$, and its dimensions $n_1,n_2$ satisfy $n_1 u^2,n_2 v^2\le\widetilde O(1)$.

Starting with that block as residual, at most $r_0$ times choose an entry $p_*$ of largest modulus, stopping if the maximum is at most $\eta$. Subtract the pivot column times the pivot row divided by $p_*$. The residual maximum at most doubles at a step. Use the two factors $u$ times the pivot column divided by $p_*$ and the pivot row divided by $u$, extended by zero outside this block. Their norms meet (8) by the block dimensions and growth bound. The final residual maximum is $O_{r_0}(\eta)$. Indeed, if $r_0$ steps took place and the last residual maximum $t$ is positive, choose the $r_0$ pivot rows and columns in order followed by those of the last maximum. Their square submatrix of the original block has an $LDU$ factorization with unit triangular factors having entries bounded by one, by the successive maximal pivots. Every diagonal pivot is at least $2^{-r_0}t$ in modulus. Thus the least singular value of this submatrix is at least $c_{r_0} t$. Its distance in operator norm to a matrix of rank at most $r_0$ is at most $(r_0+1)\eta$ by the hypothesis. This proves the bound. There are $O(\log^2 n)$ blocks. They can each be implemented by masking the original $n$ by $n$ array, without variable-size layouts. This proves (8).

Use (8) on every required $P(B_b)$ from (7), allowing a small dyadic perturbation as in §8. With $C_P$ the result, on the event there
$$
        L_P=P(T)-C_P,\qquad
        \|L_P\|_{\max}\le\widetilde O(\epsilon),\qquad
        \|L_P\|_F+\|L_P\|_*\le\widetilde O(1).                       \tag{9}
$$
Here $*$ denotes the nuclear norm, bounded by the product-norm estimates in (8) and the bounded rank and operator norm of $P(T)$. For a path of length one we may use $C_P=0$ directly. All new factors are measurable from the unused color, the supplied unary weights and independent auxiliary randomization. In the conditioning of §2 they are fixed independently of the residuals in (6).

### 4. A first norm estimate

In the calculation for one assignment regard each slot as normalized, with formal Wick covariance $p\epsilon^2 I$ throughout. Temporarily set aside the spare scalar $\epsilon^h$. We allow isolates with at least two ports and port factors computed from the unused table. For reading (6), condition also on all auxiliary randomness used to construct these ports. A good event concerning (7) and (9) depends only on the $L_j$, the unused data, the auxiliary $H_j$ and the randomization of the approximations, all independent of the residuals in (6).

Every graph subject to (3) has root second moment $\widetilde O(1)$ with the spare scalar omitted. Use the imaginary shift representation of §2, with Jensen's inequality for the average. Fix the subset of slots selecting a residual. Pass the $Q$'s onto the coefficient tensor, which does not increase its Frobenius norm. Expand each $T$ by its bounded rank into outer products with two arms of second norm $\widetilde O(1)$. For the remaining coefficient tensor on the residual slots, the $L^2$ norm of Wick evaluation is at most the square root of the factorial of their number times the ordered tensor's Frobenius norm. This follows by symmetrizing on the single space of standard coordinates, including every color and matrix name, and using the Hermite isometry. In particular it holds with repeated uses of the very same entry.

A vertex incident to no residual is summed in absolute values. Its at least two arms or ports give a polylogarithmic bound by Cauchy–Schwarz. At a vertex incident to a residual the label is fixed by the ordered slot indices, so the coefficient norm sums in $\ell^2$. One port or arm then suffices. A vertex of this latter kind with no port or arm costs $\sqrt n=\epsilon^{-1}$, but uses at least two residual incidences by (3). Thus the number of such losses is at most the number of residual slots, which supply an $\epsilon$ each. This proves the estimate on the good auxiliary event.

Here and below the proof on its complement uses polynomial bounds. All original graph sizes, degrees and depths of products of sums are bounded. All entries of the Gaussian inputs and imaginary shifts have moments at most polynomial in $n$ at every fixed order. Visible approximations are capped at polynomial magnitudes, a guard never active on the good event. Polylogarithmically many choices of terms can be included in those bounds. Therefore every expression estimated here has polynomial fourth moment even on the full space. Cauchy–Schwarz gives a negligible contribution to the second moment from a negligible-probability auxiliary event. The estimates apply conditionally and uniformly when (1)–(3) are imposed after a prior conditioning. In particular §4 proves (5) at $k=0$.

### 5. A stronger estimate after removing concentrated path contributions

At any stage keep the whole graph together under **one** Wick ordering. Collapse maximal paths whose internal vertices are unported and have degree two. Terminate a path at the first other vertex, allowing equal endpoints. Components consisting entirely of unported vertices of degree two are kept as scalar cycles, including loops of length one. An isolate gives an ordinary scalar with two or more ports. No assumption on the connectivity of the graph is needed.

Before Wick ordering, every nonscalar collapsed path is an ordinary matrix word $P$ with diagonal factors as in §3. Its symbols have the assigned colors and use normalized variables. Split this formal matrix polynomial into
$$
                  C_P + D_P,\qquad D_P=P-C_P.                     \tag{10}
$$
Expand this choice for each path. A $C_P$ choice expands into separated terms of (8), consuming the whole path and creating one port at each endpoint. In a loop both are placed at its one vertex. The count of terms is polylogarithmic. A $D_P$ choice keeps a path edge. Scalar cycles remain intact, with their product also inside the joint Wick ordering. Throughout, only the ordinary vertex weights enter path interiors.

For each term let $H$ denote the multigraph of remaining path edges with all loop edges erased, retaining the vertices. Let $H_*$ erase also all edges incident to vertices of degree one in $H$, in one round. Define
$$
       M(H_*)=\sum_{xy\in E(H_*)}
            \left(\frac13+\frac16\mathbf1_{\{\deg_{H_*}x,\deg_{H_*}y\ge4\}}\right).
$$
The indicator requires both endpoints to have degree at least four. We claim a root second moment bound, still before $\epsilon^h$, of
$$
                           \widetilde O(\epsilon^{M(H_*)}).        \tag{11}
$$

#### Residual tensor maps

Fix a pattern of residual slots in the joint imaginary shift representation. With no residual a $D_P$ gives precisely $L_P$ of (9). For a positive number $l$ of residual slots, its ordered coefficient map from a matrix test $A$ on the endpoints to a tensor on those slots has norm $\widetilde O(\epsilon)$ between Frobenius spaces. To see this, temporarily use distinct Gaussian variables on all slots in this tensor. Their polynomial is
$$
             (\epsilon\sqrt p)^l D_0 G_1 D_1\cdots G_l D_l.
$$
The $D_i$ in this display denote products of intervening $T$'s, diagonal weights and orthogonal projections. They have polylogarithmic operator norm. Reversals can be absorbed into permutations of the entry indices of $G_i$. Contracting the endpoints against a test gives ordered coefficient norm
$$
     (\epsilon\sqrt p)^l \|D_l A^\top D_0\|_F
             \prod_{i=1}^{l-1}\|D_i\|_F
        \ \le\ \widetilde O(\epsilon)\|A\|_F,                       \tag{12}
$$
by direct summation and $\|D_i\|_F\le\sqrt n\|D_i\|_{\rm op}$. Contracting a whole scalar cycle uses the trace test of norm $\sqrt n$, giving $\widetilde O(1)$. Its zero-residual term is a bounded trace by the rank and operator estimates on $T$.

These maps tensor together on ordered slots. Reuse of Gaussian entries only affects the subsequent joint symmetrization and the fixed factorial bound in §4. It follows that each positive-residual path, including a loop path, gains one $\epsilon$. For estimating the input tensor to the maps, a label is summed in $\ell^2$ if incident to such a path and in $\ell^1$ otherwise. Indeed, the incident labels are determined jointly and injectively by the ordered tuple of endpoint pairs, with only consistent tuples used. Before squaring one may use absolute values on the remaining label sums. There is no independence assertion about the numerical values of different paths.

#### Mixed sums over labels

Call the vertices incident to a positive-residual path active. Every zero-residual loop $L_P$ gives two ports because $\sum_i |(L_P)_{ii}|\le\|L_P\|_*$. Incorporate these into the port counts $a_x$ in this paragraph. Let $q_x$ be the number of positive-residual loops at $x$, $m$ the number of nonloop edges and
$$
                    c_x=(2-a_x-\mathbf1_{\{x\text{ active}\}})_+ .
$$
Take any fractional matching on the zero-residual nonloop edges, with $0\le z_f\le1$ and incident sums at most $c_x$. Then the root exponent from (12) and the label sums is at least
$$
                    m+\sum_x q_x-\sum_x c_x+\sum_f z_f .           \tag{13}
$$
To check it, square the sum, duplicating every inactive label and sharing every active label between the two copies. On counting measure use Hölder in each independent label, allocating exponent $2/z_f$ to the factor $L_P$ for edge $f$ in each copy. Its norm on its two labels is at most $\widetilde O(\epsilon^{1-z_f})$ by (9), using the maximum when $z_f=0$. Allocate exponent two to ports up to two at an inactive vertex in each copy, up to one at an active vertex in each copy. Use the maximum for any further ports and for ordinary unary factors. At a label the reciprocal exponents sum to at most one by the capacities. The unused fraction costs the corresponding power of $n$ by applying Hölder also to the constant one. This form of the product-space inequality follows by applying Hölder successively at each variable with each factor retaining the same exponent at all its arguments. After the square root, the uncovered factors contribute
$\epsilon^{-\sum_x(c_x-\sum_{f\ni x}z_f)}$.
Including the displayed norms and (12) gives (13).

Section 3 of [fractional cover and work](graph-bounds.md#fractional-cover-and-work) shows that the maximum in (13) is at least $M(H_*)$. For clarity its starting graph replaces **all** remaining loops by two ports each. Every vertex then has degree plus ports at least three, or has degree plus ports two with a port, by the path construction. Its fractional assignment uses $z_{xy}=\min(c_x/d_x,c_y/d_y)$ on nonloop edges at the starting capacities and nonloop degrees $d_x$. Turning a subset of these edges into positive-residual paths cannot decrease the bound. At a newly active endpoint with positive capacity and removed mass $u$ the lost matching value charged there is at most $u/2+(1-u)_+\le1$, paid by the capacity reduction. At a vertex with positive-residual loops the actual capacity can increase from zero to at most one, paid by $q_x$. These arguments are simultaneous as proved there. This yields (11) after the finite sum over patterns and averaging the auxiliary Gaussians.

### 6. Computing retained terms and paying for every new leaf

Assume $k\ge1$ and reserve the original spare scalar until the end. We aim for root error $\widetilde O(\epsilon^k)$ before this scalar. We recursively approximate whole graphs of raw normalized slots with (3), including graphs whose ports were created at earlier steps. Every call has the same color split and unused table. All port bounds are simultaneous by (7)–(9). The procedure also works on a graph with no slots, where the remaining products of unary sums are exact.

Apply (10) to each call as in §5. Drop a whole term when $M(H_*)\ge k$. This is permitted by (11) even if the separate ordinary products in the expansion of $D_P$ would be very large. For a remaining term we first compute an ordinary surrogate.

Two distinct slots form a **forbidden pair** if they have the same name and color and meet at an unported vertex of degree two in the same argument position, both first or both second. Such a vertex is interior to a path or belongs to a scalar cycle. Each pair is listed once even when it meets this condition at both ends. On an ordinary word $P$ form $P^*$ by inclusion–exclusion over sets of disjoint forbidden pairs in it. Contracting one such pair removes its slots and contributes $p\epsilon^2$ times equality of both corresponding endpoints. The sign is minus for each pair. Use the same operation on scalar cycles, including wraparound adjacency.

For one open word a selected pair at an interior vertex $x$ simply replaces the adjacent two factors and that vertex by the identity matrix times $p\epsilon^2\sum_i w_x(i)$. This identity acts between the two other endpoints. They may coincide as graph vertices when the word is used, in which case its diagonal is used. Disjoint pairs have disjoint interior vertices and these replacements compose, including when successive identities occur. For scalar cycles one can use the same calculation inside a trace. For a cycle of length two there is only one possible pair, giving $p\epsilon^2(\sum_i w_x(i))(\sum_j w_y(j))$ when compatible. Thus all ordinary modified words and cycles cost a fixed number of square matrix products or cheaper operations. The expanded terms of (10) with paths already replaced by $C_P$ contain no corresponding slots.

Now compute the ordinary state sum with $P^*-C_P$ on every remaining path edge and the modified scalar cycles. Loops just give unary factors and edges incident to degree-one vertices are inexpensive to remove. By §1 of [fractional cover and work](graph-bounds.md#fractional-cover-and-work) the other operations take at most $\lfloor M(H_*)/2\rfloor$ successive label fixings, permitting both work bounds in (5) since
$$
                  \lfloor M(H_*)/2\rfloor\le\lfloor(k-1)/2\rfloor.
$$
This follows for either parity, including a fractional potential. In particular $3+\lfloor(k-1)/2\rfloor=2+\lceil k/2\rceil$.

Expand this ordinary surrogate into jointly Wick-ordered products at the formal covariance. The no-pair contribution is exactly the desired term. All other contributions correspond to nonempty compatible partial matchings containing **no** forbidden pair. Indeed for a fixed matching of the chosen ordinary slots, each subset of its forbidden pairs can be the initial inclusion–exclusion choice. The total coefficient vanishes unless this subset has only the empty option. Paths touched by a matching must supply their original slots. Untouched factors $P-C_P$ can be expanded into the two choices, with the minus sign when $C_P$ is taken, and its separated arms again give ports. A change of endpoint degrees after taking any such $C_P$ choice cannot create a new unported degree-two vertex, since every deleted incidence creates a port. This proves the identity with the stated forbidden pairs even after regrouping the untouched choices.

Subtract the surviving nonempty matching contributions by recursion. For one such matching of $s$ pairs, identify corresponding endpoints and erase paired slots, carrying all unary factors and ports along. On the graph immediately before these identifications every effective degree $b_y=\deg y+a_y$ is at least two. For a resulting class $x$ let $r_x$ count the matched endpoint pairs in that class, including those whose equality was already present. Each slot pair has two endpoint pairs. The new effective degree is
$$
                       b'_x=\sum_{y\in x} b_y-2r_x,\qquad
                       \sum_x r_x=2s .
$$
We have the pointwise inequality
$$
                               (2-b'_x)_+\le r_x .                 \tag{14}
$$
It is immediate for $r_x=0$ or $r_x\ge2$. A failure for $r_x=1$ requires $b'_x=0$, hence a single original vertex of effective degree two whose two actual incidences were paired at that vertex. It was unported and those slots formed a forbidden pair. This is excluded.

Consequently out of the factor $p^s\epsilon^{2s}$ we can pay one constant port $\epsilon$ for every unit in (14). It has second norm one. Any remaining power of $\epsilon$ can stay in the scalar coefficient, which is bounded. The resulting graph satisfies (3) and has strictly fewer raw slots. Any new ordinary unary factors inside a path word still come from the original ordinary weights, because a vertex carrying a port is never put in a path interior. There is a fixed finite list of possible ordinary words for all these operations. All new port occurrences are products or separate uses of factors from (8), original ports and the constant port. Scalar isolates may be left in the graph. No step uses the residual data to choose a port.

The recursion depth is at most $e$, the number of calls and terms is polylogarithmic, and every recursive error is multiplied only by bounded scalar coefficients. In particular there is no need to multiply approximations to separate Wick factors. The triangle inequality proves root error $\widetilde O(\epsilon^k)$ for the initial assignment. Average the assignments of §2 and restore $\epsilon^h$ to obtain (5). The work is as claimed including the unused path computations from §3. The real part of the output can be taken for real data.

### 7. Other powers of width

The preceding argument gives a more flexible rule. With the normalization (3) and a nonnegative integer $h$ one may drop whenever $h+M(H_*)\ge k+1$ and preserve this same $h$ throughout the recursion. If $h\ge k+1$ the whole graph is negligible at the requested accuracy by §4. Otherwise let $j=k+1-h>0$. The work powers are
$$
                  3+\lfloor(j-1)/2\rfloor
         \quad\text{or}\quad 9/4+\lfloor(j-1)/2\rfloor+\delta.      \tag{15}
$$
In particular paying a leaf charge at every original leaf with **no** spare scalar suffices for the original half-budget power when $k$ is odd. At even $k$ (15) by itself gives $9/4+k/2+\delta$. A separate improvement would be necessary for that case if the application supplies no additional charge. The obstruction to the specific potential argument already occurs for a cubic graph on four vertices, which has $M=2$ and takes one label fixing in the displayed procedure.

### 8. Precision, circuit size and printing

Assume input parameters are uniformly computable fixed constants where needed for guards, with supplied arrays available to the chosen inverse-polynomial accuracy and bit lengths polylogarithmic. The bounds concern a prescribed fixed error order, so arbitrary larger fixed polynomial exponents in that accuracy are allowed. A negligible-probability exceptional event on the data with polynomial moment bounds can be included. More explicitly, for any desired power $B$ in the transfer error, it suffices to supply all data within $n^{-A}$ off probability $O(n^{-A})$ for a sufficiently large fixed $A=A(B)$, assuming polynomial fourth moment bounds for the ideal target. Exact ordinary weights and dyadic tables are covered by the same proof. The algorithm clips the supplied arrays and auxiliary draws to sufficiently large polynomial boxes and caps the magnitude of the separated factors there. With $A$ sufficiently large these guards are inactive off a failure event of probability $O(n^{-A})$ or negligible. One may cap other register values at larger powers following the bounds below.

Here is a way to avoid any continuity requirement for pivot or cover decisions. Round the real and imaginary parts of each unused path entry to a mesh $\Delta$ with $n^{-3}/2\le\Delta\le n^{-3}$, a power of two, using $\Delta\lfloor t/\Delta+U\rfloor$ for a uniform offset $U$ on a fine finite dyadic grid of $2^a$ points of $[0,1)$. Take the offsets independently of the data and Gaussian draws. This rounding, also imposed in the ideal calculation, changes (7) by $O(\Delta)$. All comparisons and pivot choices now use exactly the rounded entries. If numerical path values differ by at most $\gamma$ from ideal values, the probability of unequal rounded values is at most $2\gamma/\Delta+2^{1-a}$ per real component, by counting offsets. With $a$ a sufficiently large constant times $\log n$ and the input and Gaussian coupling accuracy high enough, a union bound over the fixed list of paths and $O(n^2)$ entries gives agreement except with probability at most any prescribed inverse power. Offsets work before conditioning, and are fixed in the conditional norm proofs. Choose the visible threshold $\eta$ dyadic above the required polylogarithmic multiple of $\epsilon$ including the small rounding allowance.

The cover algorithm uses dyadic budgets and squared moduli. The pivot arithmetic on each block can be done exactly over complex rationals. Every pivot step uses a fixed number of scalar operations per entry and bounded-depth rational arithmetic on the chosen previous entries, with a polylogarithmic bit length since the pivot count is fixed. Comparisons and routing of the maxima have quadratic size in $n$ up to polylogarithms by scanning all entries and selecting a row and column with masks. A zero or stopped pivot is skipped using a guarded denominator. All pivot divisions for an active step use modulus above $\eta$. The separated factors may either be rounded to very fine dyadics in the ideal and implemented calculation alike, or used with a common denominator within each block since the pivot denominators are shared. The first option changes (8) and (9) by negligible amounts at logarithm-squared bit precision and makes all later tables dyadic. The guard and stopping choices are identical on coupled rounded tables.

For the ordinary contractions use dyadic approximations to normalization constants and the exact square multiplication on dyadic tables from [faster closed wick contractions](graph-bounds.md#faster-closed-wick-contractions) or direct cubic work. After the rounded choices agree, polynomial magnitude and polynomial amplification follow from the slow formulas by boundedly many stages of pointwise products and polynomial-length sums, followed by at most polylogarithmically many signed additions. Thus sufficiently accurate dyadic inputs and draws incur $O(n^{-B})$ transfer error on the agreement event. The same bounds ensure all register lengths are polylogarithmic, using the cleared fixed denominators for fast products. All outputs on failure are polynomially bounded by guards. Their contribution and that of the ideal calculation there meet any fixed required second moment power by increasing the agreement probability, using Cauchy–Schwarz with the fourth moment bound from §4. Gaussian draws used here number $O(n^2)$ up to constants and can be coupled to the required accuracy at polylogarithmic cost per coordinate by the dyadic Gaussian sampler in [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). No auxiliary evaluation-color $H_j$ is drawn in the calculation.

Finally all matchings, words, colors and recursion shapes before the polylogarithmic bin and factor indices come from fixed finite lists. Every bin, including empty ones, and every pivot position up to the fixed count can use the same full table layout. Enumerating all indices and printing these circuits takes at most the claimed size times a polylogarithm. The only independent random bits beyond the Gaussian sampling are the offsets just described. The result is uniform and uses no advice.

<a id="deterministic-hidden-shift"></a>

## Deterministic contraction from one partially observed Gaussian table

**Theorem.** In [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) the algorithm can be deterministic, with unchanged work, printing and error powers. It suffices to have a single observed Gaussian table of the indicated type accessible to any prescribed inverse-polynomial precision, including its ordinary scaling. All the bits used to replace the randomization can be taken from sums of **off-diagonal** entries of this table. There is no diffuseness assumption on the unknown frames, and their estimation is unnecessary.

More precisely, suppose that conditional on some history the observation has law
$$
            X=m+Q_V G Q_U,\qquad \dim U,\dim V\le r,
$$
where $G$ is standard iid and $r$ is fixed. Other observed arrays in the contraction theorem use independent residual tables given the history. The history may contain all initial unary factors and earlier data determining the mean and frames. Given $X$ to sufficiently high inverse-polynomial precision, one can deterministically obtain $C n^2\lceil\log_2(n+1)\rceil$ bits for any fixed $C$ with the following joint coupling. There are a table $X^\sharp$ of the same conditional law and an independent uniformly random string $S$ of that length, jointly independent of other residuals given the history. Outside probability $O(n^{-B})$ the extracted string equals $S$ and
$$
                          \|X-X^\sharp\|_F\le n^{-B}               \tag{1}
$$
for any prescribed fixed $B$. The extraction uses $\widetilde O(n^2)$ size and printing time. The required accuracy of the supplied entries is $n^{-A}$ with $A$ fixed given $C,B,r$, allowing also an event of that probability on which it fails. If the input approximation has only an unconditional exceptional probability, add this probability to the final coupling failure unconditionally.

In particular, this is an error guarantee under the conditional observation law of the contraction theorem. The extracted bits are a deterministic function of supplied data, so the guarantee does not assert independence from the exact observed table itself.

### 1. A fixed list of well-conditioned coordinates

Put $q=4r+1$, $l=\lfloor n/(2q)\rfloor$, $d=l^2$. Choose disjoint ordered index blocks $I_1,\dots,I_q,J_1,\dots,J_q$ each of length $l$ in order along $[n]$. For all sufficiently large $n$, $d$ is a fixed positive fraction of $n^2$ up to rounding. Define the matrix-space map
$$
                       D X=\sum_{a=1}^q X_{I_a,J_a} .
$$
For any test $F$ of shape $l$ by $l$, the adjoint $D^*F$ consists of $q$ disjoint copies in separate block rows and block columns, with all other entries zero. It has Frobenius norm $\sqrt q\|F\|_F$ and operator norm $\|F\|_{\rm op}$. Thus
$$
 \begin{split}
  \operatorname{Var}\langle F,DX\rangle
       &=\|Q_V D^* F Q_U\|_F^2\\
       &\ge q\|F\|_F^2
          -\|(I-Q_V)D^*F\|_F^2-\|D^*F(I-Q_U)\|_F^2\\
       &\ge(q-2r)\|F\|_F^2 .
 \end{split}
$$
The upper bound is $q\|F\|_F^2$. Consequently the covariance $\Sigma$ of $x=DX$ on $\mathbb R^d$ has a fixed spectral lower bound, uniformly over all unknown frames. Conditioning on any collection of **additional** independent linear constraints is also allowed if this lower bound persists. In particular if an orthogonal projection removes the span of the projected diagonal observations as well, the lower bound still holds as follows.

For an arbitrary diagonal matrix $L$, before the $Q$ projections the cross block from all $I_a$ to all $J_a$ of $D^*F-L$ still consists of the $q$ copies. Left and right projections change that cross block by a matrix of rank at most $2r$. Its distance in Frobenius norm from the original $q$ copies is bounded below in the following sense,
$$
               \|Q_V(D^*F-L)Q_U\|_F^2
                             \ \ge\ (q-2r)\|F\|_F^2 .             \tag{2}
$$
Indeed restrict to that cross block and take an orthogonal projection killing the column space of the rank-$2r$ change, losing at most $2r\|F\|_{\rm op}^2$ of the original squared norm. Minimizing the left side over $L$ proves the additional claim, by the formula for distance to the span of the projected diagonals. Thus the same extraction works if the diagonal data are withheld or fixed.

### 2. Joint coupling on small cubes

Let $P$ denote the conditional residual covariance on the full observation space, an orthogonal projection in the cases above. The Gaussian regression
$$
  X=m+P D^* \Sigma^{-1}(x-Dm)+X_\perp
$$
uses a centered residual independent of $x$, and the linear map has bounded Euclidean operator norm depending only on $r$. Choose $h=2^{-a}$ with $a=\lceil(B+6)\log_2(n+1)\rceil$, and let $Z=\lfloor x/h\rfloor$ coordinatewise. Conditional on $Z$ the Gaussian density on its cube is almost uniform in total variation except on a negligible set of cubes. In detail, with negligible exceptional probability the cube meets $\|x-Dm\|_2\le n(1+\log n)$ by the spectral upper bound and coordinate Gaussian tails. Within any such cube the logarithmic density gradient is $O_r(n(1+\log n))$, and its diameter is at most $nh$. The ratio of the largest density to the smallest is therefore at most $\exp(O_r(n^2 h(1+\log n)))$. The normalized density of $x/h-Z$ on the unit cube differs from one in total variation by $O(n^{-B-3})$.

Conditional on $Z$, couple $x/h-Z$ to a uniform $U$ on the unit cube using the common density, so that they coincide outside the above failure probability. Draw $x^\sharp$ independently of this pair with the original conditional law in the same cube. Use the same $X_\perp$ in the regression to define $X^\sharp$. All draws can be coupled independently of $X_\perp$ and the other residuals given the history. Then $U$ is independent of $(x^\sharp,Z,X_\perp)$ given that history, and $X^\sharp$ has the correct law. The distance in (1) is at most $O_r(nh)$ deterministically.

Choose $b=c\lceil\log_2(n+1)\rceil$ with $c$ an integer large enough for the required bit length. The extracted string concatenates the $b$ bits of
$$
                      \lfloor 2^b (x/h-\lfloor x/h\rfloor)\rfloor
$$
at each coordinate, truncated to the desired total length. Replace $x$ here by the observable sum of the supplied dyadics. With exact $x$ this string agrees with the analogous one from $U$ outside the coupling failure event. For entry errors at most $n^{-A}$, the string can then change only if a coordinate of $U$ lies within $q n^{-A}/h$ of a mesh boundary of spacing $2^{-b}$. This costs at most $2d(2^b+1)q n^{-A}/h$ in probability. Choose $A$ sufficiently large. This last union bound requires no independence of the supplied approximation errors. The extraction consists of fixed block additions and digit selection at known scales.

### 3. Application to the graph calculation

The color splitting and pilot construction in [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) use $O(n^2)$ Gaussian variables and $O(n^2)$ finite offsets up to fixed factors. At any fixed transfer accuracy they use at most $C n^2\lceil\log_2(n+1)\rceil$ random bits. For instance one may use the continuous uniform coupling and the elementary two-uniform normal sampler of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md) with a sufficiently large constant times $\lceil\log_2(n+1)\rceil$ bits in place of the precision parameter there. Its resulting tail and coupling errors are at most any fixed inverse power. The offset precision in §8 of the contraction proof already has this form. All remaining guards and calculations there are deterministic. The random bits for a fixed finite collection of diagrams may be obtained in one extraction.

Choose the ideal transfer tolerances first, hence the bit constant $C$, then take $B$ larger than the required data precision and failure exponents, finally $A$ from §2. Compare the supplied observation to $X^\sharp$, with the string from $U$ supplying independent ideal bits. The coupled data discrepancies and bit error now meet the transfer hypotheses. Conditional on the history the ideal data and string have the exact independence used in the norm and rounding bounds. The supplied approximations need only be close on the coupling event. Thus the offset and pivot argument there applies without any conditioning on a successful coupling. The ideal target itself is a fixed-degree polynomial with polynomial amplification on the good boxes. Its change under (1) is therefore within the requested transfer accuracy by increasing $B$. The complement contributes the desired small second moment by the same guarded-output and fourth-moment estimates. This proves the theorem. The case with no needed Gaussian table is trivial for this contraction problem.

If matrices are supplied in a known normalization such as $X/\sqrt n$, use that scale to recover $X$ at any prescribed inverse-polynomial accuracy. The visible precision in [visible model words](observable-inputs.md#visible-model-words) and [recovering trained site digits](observable-inputs.md#recovering-trained-site-digits) is ample on the indicated essential matrix words. The off-diagonal block choice was made so this argument can also apply with a missing diagonal independently of the work needed to justify a graph theorem in that model.

<a id="precision-details"></a>

## Precision and cancellation details

We detail the estimates in [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions), [fractional cover and work](graph-bounds.md#fractional-cover-and-work), [deterministic hidden shift](contractions.md#deterministic-hidden-shift) and [adjoint leaves](adjoints.md#adjoint-leaves).

### Spiky contractions

The scalar factor outside the sum is $\epsilon^h$ with *normalized* raw slots $W=\epsilon X$ and formal Wick covariance $\epsilon^2 I$ per original entry. In the applied theorem it is $\epsilon^{p-\ell}$ after placing one $\epsilon$ as an $\ell^2$ port at each leaf.

* Giving the $e$ slots separate colors and averaging recovers the same Wick polynomial pointwise. On the residual matrix complement the vectors $G+Y_j$ have conditional covariance $pI$, where here $p=e+1$ as in the proof being reviewed. In the removed space the output uses only $\Pi Y_j$. Thus conditioning on all these removed components and on one unused color leaves the other residual blocks jointly independent. Rank bounds on matrices in the removed space hold on each realization since $\Pi H=(I-Q_V)H+Q_VH(I-Q_U)$.
* The imaginary augmentation in the removed space has the negative covariance which is still needed after Wick ordering the residual blocks at their own covariance. Before conditioning, the holomorphic covariance between any two of the resulting low-rank terms from a common name is $-\epsilon^2\Pi$, **independently of their colors**. The unused matrix with an independent imaginary iid table has the very same covariance without conjugation. Therefore path means match even at one common diagonal label and for arbitrary transposes and color repetitions. For a path entry every differentiated slot contributes $O(\epsilon)$ times the outer product of two partial-path vectors of polylogarithmic norm in each fixed moment. The Frobenius gradient bound follows. The resulting tail event for (7) concerns only conditioning variables and the imaginary auxiliaries in the proof. At every recursive stage all interior unary occurrences of a path are original weights. The pilot-derived ones remain ports on endpoints. This precludes using the path concentration bound with an adaptive interior diagonal.

* The cover construction does provide both arm norms in (8). For scales $u,v$ selecting rows with $a_i>u$ and columns with $b_j>v$ costs at most their total squared norm. Debit of the minimum remaining budgets produces a feasible fractional edge packing. Summing costs of saturated endpoints counts each deposited mass at most twice. At the pair of next larger scales a label pair is uncovered, hence has value at most $\eta+4uv$ in its assigned bin. Within the bin, complete pivoting multiplies the maximum bound by at most two per step. If there are $r_0+1$ nonzero successive pivots, the lower and upper unit triangular matrices on those rows and columns have off-diagonal entries bounded by one. Inverse norms are bounded in fixed dimension. Their last pivot therefore has size $O_{r_0}(\eta)$ by distance to rank $r_0$. The query result need only approximate a single bounded-rank table in maximum norm. No spectral error bound on the perturbation is assumed.
* For each retained path with at least one residual slot, view the ordered coefficient as a tensor **before symmetrizing**. Isometric identification of slot tensor spaces for repeated names does not merge or contract the slots. Moving a projected residual onto the deterministic maps is a contraction. The endpoint-to-slot operator in (12) has norm at most $\widetilde O(\epsilon)$ even when the endpoints are then equated. A scalar cycle has the additional trace test cost $\sqrt n$. An uncut loop has nuclear norm bounded by the rank argument in (9), so the $\ell^1$ norm of its diagonal is bounded in the complex case as well. In the doubled bound a nonloop uncut kernel in $L^{2/z}$ of counting measure costs $\epsilon^{1-z}$ by interpolation between the maximum and Frobenius bounds. Sharing active variables across copies gives each active vertex capacity one before port charges. Inactive labels duplicated in separate copies each have capacity two. Unused Hölder exponent gives exactly the loss $\epsilon^{-\sum c_x+2\sum_f z_f}$ after the square root. The product of the kernel and path bounds then gives (13). Overlaps between positive-residual loops and active nonloop paths are correctly addressed by increasing the zero capacity of those loop vertices back to at most one and paying with the loop. The mass-removal proof of §3 of [fractional cover and work](graph-bounds.md#fractional-cover-and-work) handles all affected endpoints simultaneously. In particular the matching is only needed in the norm estimate.

The recursion for subtracting Wick corrections is sound. Each disjoint forbidden pair at an unported degree-two vertex contributes $-p\epsilon^2$ with the two far labels identified, including for a folded two-edge path. No such pair can straddle different words, since their shared endpoint would be unported of degree two. Adjacent disjoint pairs producing successive identities preserve their product as ordinary matrix products. In a two-cycle with coincident orientation the pair is counted once. For each compatible matching the sum of inclusion–exclusion choices is zero if even one forbidden pair is present. A removed path replaced by two arms cannot create a new unported endpoint. The only possible deficit of two with just one contracted endpoint pair is precisely the single forbidden vertex, proving (14). The labels on isolates are still summed and the two ports pay that sum. All recursive scalars are bounded after allocating the required constant ports, including in disconnected graphs. No products of separate approximate Wick sums enter.

The work proof decreases $M$ by at least two per high-degree label fixing, including when the suppressed degree-two neighbors together form a cycle. If a whole cubic component is $K_4$ at the start, one fixing is paid by $M=2$. In particular a fractional saving of less than one still permits the bound $\lfloor M/2\rfloor\le\lfloor(k-1)/2\rfloor$ on $M<k$. Direct multiplication gives the half exponent. The optional faster bound uses the explicit all-field upper bound in [Vassilevska Williams, Theorem 1 and §4.1](../../resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md), also checked against its [primary PDF](https://people.csail.mit.edu/virgi/rectangularmultopt.pdf). The case $b=1$ of the shape $(b,1,1)$ gives $9/4$. Selecting a fixed rational bilinear base formula with any positive exponent slack, clearing fixed denominators at each of $O(\log n)$ recursion levels, and using the exact dyadic result on the input tables justifies the bit and printer exponents. Only the upper bound is used.

### Bit extraction

The block sum in [deterministic hidden shift](contractions.md#deterministic-hidden-shift) has the claimed entry covariance bounds. Its adjoint is a union of $4r+1$ identical blocks with disjoint row and column sets. Left and right projections together can lose at most $2r$ times the squared operator norm. Even after subtracting an arbitrary diagonal before the projections the final cross block changes by a matrix of rank at most $2r$. This proves the diagonal variant too. The uniform bits in the proof are independent of the **coupled nearby table** and other residuals conditional on the supplied history. The regression residual can be reused when resampling in each cube. This gives a coupling error $O(nh)$ because the inverse of the compressed covariance has bounded norm. Uniformity in total variation on the fine cube follows by multiplying its diameter by the gradient bound on the log density. No union bound over the exponential number of cubes is needed. When choosing the extraction constants, first fix the required inverse powers after the calculation, then the total constant multiplying $n^2\log n$ in the bit count, then the cube fineness, finally the supplied precision. The band $2^{-b/2}$ is smaller than every fixed inverse power for $b=\lceil\log_2(n+1)\rceil^2$, even after these successive choices. The outputs remain close even when supplied errors are arbitrary functions of all the exact inputs. All pivot decisions are on a rounded pilot table with prior offset coupling.

The ideal calculation when needed can extract its constant-one and zero NAND wires from any supplied model bit, in the dense case. If no supplied model bit is needed at all the value of any formal constant can be generated by a private bit on which the result is independent. The inference estimator definition otherwise permits independent random inputs throughout. The stronger deterministic assertion here concerns the value of the returned estimate, even when a constant input wire is synthesized.

### Leading leaves in the observable extension

In [spiky interpolation](conditioned-matrices.md#spiky-interpolation) the iid reference used by the estimator has **empty frames**, zero deterministic completion and the corrected readout of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance). The proof of [adjoint leaves](adjoints.md#adjoint-leaves) becomes exact with no residual $O(\epsilon)$ coefficient. At $p=\ell$ each leaf consumes exactly one power. A projected covariance paid at two leaves uses private opposite columns with zero site mean in its endpoints, so vanishes. A first-order correction at an input or a singleton output has zero expectation as well. Indeed the columns in its local factors are model inputs and model full replies and the innovation, all centered. Pairing to a nonleaf would use an extra power. The only remaining singleton rule is the Gaussian shift derivative for the centered $h_j$ or $y_j$ at that site. The uncharged interiors use ordinary cumulants. After the identity toggle of (15) of [observable adjoints](adjoints.md#observable-adjoints), every head of a latest assigned call is a leaf.

At fixed leaf labels let $Z_\alpha=X^*_{n e_i t_\alpha}$, $t_\alpha=h_j$ or $y_j$, in the raw Gaussian score space. The shift derivatives in the relevant directions insert the jointly Wick-ordered product of these $Z_\alpha$, since their covariances with the raw scores are exactly the singleton first cumulants with one additional score argument. Equivalently integrate the exponential with the negative original Gaussian quadratic form. After the triangular integral, take the corresponding coefficient with transformed coordinates $Z'_\alpha$ but unchanged negative quadratic term. This use of an enlarged formal score space needs no uniform estimate on its covariance since the identities are exact at each $n$ and the shift derivatives on the original space were already defined by the rough marginal.

For a latest output $\alpha$ the coordinate $Z'_\alpha=Z_\alpha$ by model centering and Gaussian oddness. Earlier increments have no current innovation and later ones have a new innovation. Its covariances with other outputs are unchanged. Its covariances with all inputs are still zero since their transformations only use earlier scores. Finally its covariance with the transformed readout vanishes **exactly** by the corrected observable adjoint. Thus the exponential expectation times the readout test is independent of its parameter after the quadratic subtraction, including for a repeated site. Its required coefficient is zero. Hence all terms with $p=\ell$ can be discarded jointly. The identity applies to either the original or centered test and to every positive degree, regardless of any degeneracy among the other score coordinates.

These checks justify all the graph hypotheses needed for the application with $h=p-\ell\ge1$. Additional pathwidth improvement for the unshifted cycle-rank result [faster closed wick contractions](graph-bounds.md#faster-closed-wick-contractions) follows as written using [Gaspers, §1.1](https://serggasp.github.io/pathwidth-site/papers/sparse-pathwidth-short/sparse-pathwidth-short.pdf), whose uniform coefficient for maximum degree three is $3\arccos(5/6)/(4\pi)$. Its application requires a separate combinatorial bound for the shifted case. The general uniform estimate [Gaspers, Theorem 1.1](https://arxiv.org/abs/2611.05146) by edge count gives a first improvement there already, since $M\ge m/3$.

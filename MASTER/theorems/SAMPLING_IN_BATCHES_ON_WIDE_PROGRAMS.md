# STATEMENT

**Theorem 8.** For every $A\in\mathcal A_{\rm wide}$ and $r\ge1$ there is an advice-free estimator with [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|polynomial advantage]] up to $N^r$. Write $\lambda=\lceil\log_2(N+1)\rceil$. There are $\eta>0,C,j$ such that for every power of two $B\le\sqrt N$ a circuit reading only $W$ and private randomness, costing and printing in at most $C t_I\lambda^j B^{1-\eta}$, computes $Y\in[0,2]$ satisfying for every $s$,

$$
\mathbb E(\mathbb E[Y\mid W]-\mu_N(W))^2\le C_sN^{-s},\qquad
\mathbb E\operatorname{Var}(Y\mid W)\le CV_N/B+C_sN^{-s}.
$$

# PROOF

Fix an integer $R\ge r$, $b=\lambda^2$, $m\le N^R$, and write $L=B$. A tilde hides polynomial factors in $\lambda$, including printing. Write $\nu$ for an error bounded by $O_s(N^{-s})$ for every fixed $s>0$, which may change at each use. The vector and matrix constructions below also work for [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]], uniformly over the trained model.

## Reduction to real inference

Give each assignment its own name and prune instructions with no path to the output. Each live vector reaches a mean or row product reading all $N$ entries. Tracing paths backwards through entrywise operations and every summand of a product gives $\Omega(N)$ edges for a live reduction and $\Omega(N^2)$ for a live square product.

Expand the live schoolbook templates with formal model inputs, mark paths backwards and read the model-node numbers at their uses in the supplied inference part. Operand positions and template order survive pruning. This takes $\widetilde O(t_I)$ without printing training. Complete unused bits of a model word by a valid value of minimum magnitude consistent with the used bits. This preserves the circuit output.

For wide programs every surviving training draw contributes a crossing bit and costs $\lambda^{O(1)}$ edges. By [[SIZES|Theorem 2]] and admissibility, $t_T\le\lambda^{O(1)}t_I$ and $N\le\lambda^{O(1)}t_I$. Thus one can also replay the printer to identify the model bits. Only live scalars would give total cost $\lambda^{O(1)}$, impossible for large $N$.

Alternatively if $t_I<N^2/4$, some off-diagonal word of every square matrix is unused. For polynomially bounded words intermediate sums do not saturate and adding rounded terms is exact. Simultaneously permuting coordinates and both indices of square matrices preserves the output. Move any off-diagonal entry to the unused position, zero it and undo the permutation. Repeat, including for fresh matrices. The remaining diagonal action is local. Complete pruned words after this step.

Every Gaussian draw is $O(\sqrt b)$. Fixed forward and reverse instructions use polynomially bounded learning rates, polynomial-length sums, products and masks. Induction bounds all model entries by $N^{O(1)}$, including after training. No derivative has to be recomputed. Let $f_w(z)$ be real inference with ordinary Gaussian inputs and clipping to $[0,2]$. On polynomial boxes the intermediate values and Lipschitz constants are polynomial by the product difference inequality and nonexpansiveness of maxima and clipping. Rounding costs $N^{O(1)}2^{-b}$ by [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]].

Couple $Z=\Phi^{-1}(U)$ to the rounded quantile at the midpoint of the mesh-$2^{-4b}$ interval containing $U$. Outside tails of probability $O(2^{-b})$, the quantile derivative is $O(2^b)$ by $\Phi(-x)\le C\Phi'(x)$ for $x\ge0$. The draws differ by $O(2^{-b})$. Union bound over $O(N^2)$ draws. For original output $Y_w$ and $v(w)=\operatorname{Var}f_w(Z)$,

$$
\mathbb E|Y_w-f_w(Z)|^2=\nu,\qquad
|\mathbb E f_w(Z)-\mu_N(w)|=\nu,\qquad \mathbb E_W v(W)=V_N+\nu.
$$

Indeed mean and variance differences for bounded outputs are at most the $L^2$ distance and eight times that distance, respectively. Regularity absorbs these errors even relative to $V_N N^{-s}$.

## Shared shifts for local vectors

For a finite abelian group $G$, let $X$ be uniform on $G^N$, $D$ independent, and $F(X,D)$ have variance $\sigma^2$. Draw independent uniform labels $h_i\in\{1,\ldots,L\}$, offsets $U_i\in G$, shifts $T_{\ell s}\in G$ and copies $D_s$. Set

$$
X_i^{(s)}=U_i+T_{h_i s},\qquad A_L=L^{-1}\sum_{s=1}^L F(X^{(s)},D_s).
$$

Each column has the correct law by the independent offsets. Center $F$ and put $g=\mathbb E_D F$. Conditional on $h,U$ the columns are independent with common mean $P_hg(U)$, where $P_h$ averages over shifts within label groups. The expected conditional variance is at most $\sigma^2/L$.

A character $\prod_i\chi_i(x_i)$ survives the averaging precisely when $\prod_{i:h_i=\ell}\chi_i=1$ for every group. For a nonconstant character expose all labels except one with $\chi_i\ne1$. Only a group with product $\chi_i^{-1}$ and all other products trivial can accept this index. Thus survival probability is at most $1/L$. Orthogonality gives

$$
\mathbb E_{h,U}|P_hg(U)|^2\le L^{-1}\sum_{\chi\ne1}|\widehat g(\chi)|^2\le\sigma^2/L.
$$

Total variance gives $\operatorname{Var}A_L\le2\sigma^2/L$. Labels must be independent before splitting into blocks. For example, on $\mathbb Z/2\mathbb Z$ the parity character survives every partition into even groups.

## Polynomial description of a local reduction

List reductions in order. Keep the model vector and row entries at each coordinate. With $y$ the fixed-length tuple of scalar inputs and previous reductions and $z_i$ the local fresh draws, substitution expresses each reduction as

$$
c_N\sum_i p_i(y,z_i),\qquad c_N\in\{N^{-1},N^{-1/2}\}.
$$

Each expression uses addition, product and maximum. A transposed row times a scalar is local. Evaluate intervening scalar operations separately. Approximate fixed coefficients and normalisations to $2^{-b}$ by dyadics, then use exact dyadic arithmetic.

Use two factors of $\mathbb Z/2^{4b}\mathbb Z$ per local normal, with product group $G$ (possibly trivial). Convert representatives to midpoints $u,v$ and approximate $\sqrt{-2\log u}\cos(2\pi v)$. Continuous uniforms give a standard normal. Outside $u<2^{-b}$ or $1-u<2^{-b}$ the radial derivative is at most $C2^{3b/2}$, so midpoint errors are negligible.

For $u\le1/2$ write $u=2^{-j}t$, $1/2\le t\le1$, $1\le j\le4b+1$, and use $-\log u=j\log2+\sum_{n\ge1}(1-t)^n/n$. Otherwise write $1-u=2^{-j}t$ and use $-\log u=2^{-j}t\sum_{n\ge1}(1-u)^{n-1}/n$. Truncate at $Cb$. After extracting scale, the square-root argument lies in $[1/4,C'b]$. For a square power of two $B_0\in[2C'b,8C'b]$ expand $\sqrt{B_0}\sqrt{1-(1-x/B_0)}$. The tail after $C''b^2$ terms is at most $4B_0^{3/2}(1-1/(4B_0))^{C''b^2}$. Use $O(b)$ cosine terms. The log series at $1/2$, $\pi=16\arctan(1/5)-4\arctan(1/239)$ and bisection supply constants. With guard bits and sufficiently large constants the error is at most $2^{-b}$. The fixed compositions have polynomial degree and coefficient length.

Each modular shift requires one wrap test per factor. Enumerate the polynomial pieces and maximum branches with fixed tie choices. There are constantly many draws and maxima locally. Thus each summand is specified by polynomially many signs and dyadic polynomials in the shift and $y$, with degrees and bit lengths polynomial in $b$. Dyadic sums through finitely many stages preserve this bound. Scalar draws remain independent across columns.

## Computing many sums exactly

For fixed dimension, $k$ such piecewise polynomials and $L$ dyadic queries, with $k,L\le N^{O(1)}$, all $L$ sums of $k$ values can be computed and printed in $\widetilde O(k^D+L)$ for a fixed integer $D\ge2$. The following argument includes zero tests, ties and degeneracies.

**Root tests.** For $p$ of degree $n>0$ form the Hermite matrix

$$
H_p(a)_{ij}=\sum_{p(\alpha)=0}m_\alpha a(\alpha)\alpha^{i+j},\qquad 0\le i,j<n
$$

over distinct complex roots with multiplicities $m_\alpha$. Its form is $\sum m_\alpha a(\alpha)u(\alpha)^2$. Interpolation permits all values respecting conjugacy. Each nonzero conjugate pair contributes one positive and one negative direction. Thus $H_p(1)$ has rank the number of distinct complex roots and $H_p(a)$ has signature $\sum_{\alpha\ {\rm real}}\operatorname{sgn}a(\alpha)$.

Use Newton identities for power sums and characteristic coefficients. For real-rooted characteristic polynomials Descartes’ variations count positive and negative roots exactly after deleting zero roots, since the two upper bounds sum to at most the remaining degree. Taking $a=1,t-X$ and testing $p(t)=0$ counts roots below $t$ and detects equality. After clearing denominators the $j$th power sum denominator divides the leading coefficient to power $j$ and root bounds control numerators. Matrix traces likewise use polynomial bit lengths.

For two indexed roots clear denominators in the product polynomial of degree $n$ and coefficient bit bound $B_1$. Roots have magnitude $\le1+2^{B_1}$. The primitive square-free part has leading coefficient at most $2^{B_1}$ in magnitude. Its nonzero integer discriminant, bounding other distances by $2(1+2^{B_1})$, gives separation $2^{-O(n^2(B_1+1))}$. Bisection with root counts compares roots in polynomial bit cost.

**Projection.** Project the coefficients in the last variable of each polynomial. For each polynomial and pairwise product, project the characteristic coefficients of $H_p(1)$ at every possible positive specialised degree, truncating higher terms and clearing denominators. For $s$ polynomials this produces $O(s^2)\operatorname{poly}(b)$ polynomials of degrees and bit lengths polynomial in $b$ independently of $s$. Indeed each uses at most two inputs, polynomial-length products and polynomially many monomials in fixed dimension. Scale by a common power of the leading coefficient and use matrix traces. Recurse to dimension zero, retaining $k^{O(1)}\operatorname{poly}(b)$ tests.

**Cells.** Above a connected cell of constant projected signs each polynomial vanishes identically or has fixed degree. Rank fixes the number of distinct complex roots for each polynomial and pairwise product. Around distinct roots take disjoint disks. Continuity with multiplicity keeps the same multiplicity per disk nearby, and fixed distinct count forces one distinct root per disk. Conjugation preserves real roots. Pairwise products preserve coincidences. Hence the ordering and labels of roots are locally constant and therefore constant throughout the cell. Their continuous graphs and intervening open regions, including the outer ones, form connected sign-invariant cells. Starting at dimension zero this includes lower-dimensional cells. Each lift increases counts by a factor at most one plus twice the total degree.

**Batched location.** Sort query prefixes by cell identifier and choose one actual dyadic representative per occupied cell. At that representative compute the ordered root labels with ties merged. Allocate polynomial worst-case slots. At each level binary-search the appropriate list for each query, specialising the retrieved polynomial at the query’s own prefix and comparing its next coordinate to the indexed root. Append the graph or interval index. For each search depth sort requests and records by address, propagate records by prefix scans and sort back. Bitonic sorting uses $O(n\log^2(2n))$ uniformly printable comparators and each level needs $O(\log(k+2)+\log(b+2))$ rounds. On each occupied full cell use a representative to select and sum the $k$ polynomials coefficientwise. Retrieve one polynomial per query and evaluate it. Polynomial record sizes and fixed dimension give the claimed cost.

## Vector batch cost

Sort coordinates by label with their offsets and local data. Split groups into blocks of size at most $k=\lfloor L^{1/D}\rfloor$, padding with zeros and retaining each group’s shift. Use the largest required $D$. There are at most $N/k+L\le2N/k$ blocks since $kL\le N$. Compute within-group ranks, mark block starts by integer division, prefix-sum and route by sorting.

At each reduction a block of label $\ell$ has queries $(T_{\ell s},y_s)$ for all $s$. Sort block requests with the $L^2$ shifts by $(\ell,s)$, shifts first, propagate along equal keys and sort back. Sum block results by column. The total cost is

$$
\widetilde O(N+L^2+(N/k)(k^D+L))
=\widetilde O(NL^{1-1/D})=\widetilde O(t_I L^{1-1/D}).
$$

Clip each column to $[0,2]$. The single-column coupling and shift estimate give the actual finite-bit batch mean $B_L$ the bounds

$$
|\mathbb E[B_L\mid w]-\mu_N(w)|=\nu,\qquad
\operatorname{Var}(B_L\mid w)\le2v(w)/L+\nu.
$$

## Printing exact matrix products

For polylogarithmic-bit dyadics and $M\le N$, the larger of printing time and circuit size satisfies, for each fixed $\delta>0$,

$$
T(M,M,M)=\widetilde O_\delta(M^{9/4+\delta}),\qquad
T(M^2,M^2,M)=\widetilde O_\delta(M^{4+\delta}).
$$

Use [[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.md|the square exponent]] and [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent]] at $1/2$ over $\mathbb Q$. For $\rho=9/4$ or $4$ choose a sufficiently large fixed block parameter $a$ with a rational bilinear formula of rank $r_0\le a^{\rho+\delta/2}$. Indeed expand a circuit of $O(a^{\rho+\delta/4})$ gates around rational matrices avoiding zero denominators. Retain degrees at most one in each input increment. Each product adds at most two products of linear forms to the mixed term. Expand inversion to second order at its nonzero constant. The mixed output is the desired product. A large $a$ absorbs constant factors.

Pad to a power of $a$. Form the prescribed block combinations, recurse and combine. For $v_0=2$ or $4$ the work satisfies $W(M)\le r_0W(M/a)+O_a(M^{v_0})$, giving $O_\delta(M^{\rho+\delta})$. Hard-code the fixed formula and clear coefficient denominators at each linear stage. Each adds $O_a(1)$ bits to scale and magnitude. There are $O(\log M)$ stages and one scalar multiplication along a path. Exact integer arithmetic and division by the known scale, including indexing and printing, cost only polylogarithmic overhead.

## Dense matrices and fresh queries

Here $t_I=\Omega(N^2)$. Stack $L$ independent simulations. Block each given matrix into squares of side $L^2$ and the other factor into $L^2\times L$ blocks. With padding and addition the cost, including transposes, is $\widetilde O_\delta(\lceil N/L^2\rceil^2L^{4+\delta})=\widetilde O_\delta(N^2L^\delta)$ for $0<\delta<1$.

For each fresh matrix with at most $J_0$ calls, pad to size $N+J_0$ with independent Gaussian entries. At call $j$ extend the argument by $\epsilon e_j$, $\epsilon=2^{-\lfloor\lambda^{3/2}\rfloor}$. Observe the full response but use only its first $N$ entries with original normalisation. Couple the upper left block to the original. When entries are bounded by $b$, the direct error per call is at most $b\epsilon$. The tails and propagated errors are negligible.

Maintain the conditional Gaussian law $H+PGQ$ with fresh standard Gaussian $G$, projections initially $P=Q=I$ and $H=0$. For padded forward argument $a$ set $u=Qa/\|Qa\|$, draw fresh standard normal vector $g$, return $Ha+\|Qa\|Pg$, then update

$$
H\gets H+(Pg)u^\top,\qquad Q\gets Q-uu^\top.
$$

Indeed $Gu$ is independent of $G(Q-uu^\top)$ and only $PGu$ is revealed. Swap projections and transpose $H$ for transpose calls. Conditional on history each argument is fixed, so induction covers adaptive interleaved calls. Earlier arguments vanish in the new padding coordinate, so $\|Qa\|\ge\epsilon$ and likewise on the other side. Constantly many rank-one updates take $\widetilde O(N)$ per call and column.

Use $\gamma_b$ innovations. Off negligible tails all exact quantities are polynomially bounded. With denominators at least $\epsilon/2$, each stage amplifies errors by $(N/\epsilon)^{O(1)}=2^{o(b)}$. Thus errors stay $2^{-b+o(b)}\ll\epsilon$ and preserve that bound. Use exact dyadic dot products and block products, rounding after each call, and bisection for norms and division to $2^{-b}$. Use a bounded fallback on overflow or small denominators, events of negligible probability. The other $\widetilde O(NL)$ work fits the cost. Independent columns satisfy the same conditional batch bounds.

## Spending the budget

Uniformly print schoolbook arithmetic or unroll short polynomial-time computations in time-by-tape arrays. Mask data-dependent loops at worst-case bounds. Long arrays use fixed scans, loops and sorting networks. Convert to NAND, generate constants from a private bit, append output identities and prune backwards. Clip final averages to $[0,2-2^{-b}]$ and round to the $b$-fractional-bit grid. Clipping is nonexpansive and rounding negligible.

For cost $\widetilde O(t_I L^{1-\alpha})$ take rational $\alpha=1/D$ locally or $1-\delta$ in the dense case. Put $q=\min(N,m)$ and

$$
L=2^{\lfloor(\log_2 q)/2\rfloor},\qquad
J=2^{\lfloor\log_2m-(1-\alpha/2)\log_2L\rfloor}.
$$

Average $J\ge1$ conditionally independent batches. Since $L\asymp q^{1/2}$ and $JL\asymp mL^{\alpha/2}$, the cost is $\widetilde O(mt_I q^{-\alpha/4})$ and the error $O(V_N/(m q^{\alpha/4}))+\nu$. For $q\ge\lambda^P$ a large fixed $P$ absorbs printing and size overhead. Regularity and $m\le N^R$ absorb $\nu$. Otherwise use [[SAMPLING_THEN_ENUMERATION|Theorem 5]] at a loss of at most $\lambda^{P\alpha/4}$ in the error. Also use it for small widths and $m>N^R$.

Compare rational powers by integer powers. Find $\lambda$ by halving, stopping if it exceeds $m$, which implies the small-budget case. Otherwise capped comparisons take $O(m)$ steps. Test $m>N^R$ by $R$ successive divisions of $m-1$ by $N$. One constant $\kappa$ now suffices. Averaging the conditional bounds over $W$ gives the batch statement. At finitely many small widths use $B$ ordinary samples and enlarge the constant.

# RELATION TO MOTIVATION

For $B=N^\beta$ dense columns, [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|Corollary 2]] gives $\tau(\beta)=2$ for $0\le\beta\le1/2$ and $\tau(\beta)=1+\beta+1/(4\beta)$ thereafter. Separate products cost $\Theta(N^{2+\beta})$. The savings exponent is $\beta$ up to $1/2$ and $1-1/(4\beta)$ thereafter. For $\beta=1/2,3/4,1,2$ the savings are respectively $1/2,2/3,3/4,7/8$. This stays below one for fixed $\beta$. Work independent of fresh inputs may also be reusable. At order-$k$ budgets and for large $k$, [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] reaches error $V_NN^{-\beta_k+\delta}$ on all of $\mathcal A_{\rm gd}$.

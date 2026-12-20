# STATEMENT

**Theorem 43.** Fix an integer $b\ge1$ and a rational $0<\delta<1$. At size $n$ let $B=n^b$, $h=nB$. On input an $n\times n$ matrix $D$ of independent fair signs, suppose a uniform polynomial preprocessing circuit, possibly randomized, outputs a description of a linear map $S$ on $h$ coordinates. Require
$$
       \Pr\{\|S-I_B\otimes D\|_F^2\le n^{-\delta}Bn^2\}
                   \ge 1-O(1/\log^2 n).                         \tag{1}
$$
Here and below vectorize column by column. Use dyadic coefficients of polylogarithmic bit length. Require application of $S$ on dyadic arguments of any fixed polylogarithmic bit length to take $\widetilde O(h)$ bit cost and printing time, with exact outputs. Arbitrary static wiring printed by preprocessing is allowed. The preprocessing size, evaluation cost and bit bounds are worst-case upper bounds. The accuracy condition is the only high-probability requirement.

Under (1), [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] holds without advice. In fact exact products of arbitrary binary matrices of sizes $n\times n,n\times n^{k+1}$ can be computed with negligible failure probability, uniformly in $\widetilde O(n^{k+2})$ size and printing time for all sufficiently large fixed $k$.

A special case of (1) would be a fast bilinear algorithm whose coefficient tensor differs from rectangular multiplication in relative *squared Frobenius norm* by at most $n^{-\delta'}$ for any fixed $\delta'>0$. Contracting its error tensor with a random sign matrix gives expected squared Frobenius error equal to the squared norm of that tensor. Markov's inequality gives (1) with any smaller positive $\delta$, subject to the bit and cost conditions.

# PROOF

## Offline trimming

We will use ordinary polynomial preprocessing for matrices of size $O(h)$ or smaller. The following elementary fact makes its precision requirements explicit. Given a dyadic matrix $M$ and a positive dyadic $t$, one can remove a matrix with a supplied two-factor description of rank at most $4\|M\|_F^2/t^2$ to leave operator norm at most $2t$ and Frobenius norm at most $2\|M\|_F$. The dimensions, entry bit lengths and bit length of $t$ are polynomially bounded, and the computed factors have polylogarithmic bit length when the given entries and $t$ do. Assume here that dimensions are polynomial in $n$.

For detail, diagonalize $M^\mathsf TM$ by successive plane rotations up to off-diagonal Frobenius error at most $t^2/16$, or stop earlier with that guarantee. Taking a largest off-diagonal entry and diagonalizing its two indices decreases the sum of off-diagonal squares by at least a fraction $1/O(h^2)$ of itself. One may take exact rational orthogonal rotations approximating these two-dimensional rotations, with the decrease at least half as large while above tolerance. Indeed the entries of every current matrix are bounded by $\|M\|_F^2$. Approximation much smaller than $t^2/(100h(1+\|M\|_F^2))$ in the rotation entries makes the new selected entry at most half its previous size. All interactions with other indices preserve their total squared norm exactly. The diagonalizing angle has absolute value at most $\pi/4$ and the rational half-angle parametrization gives such rotations by square roots and bisection. The number of rotations and the bit lengths even with a running product of denominators are polynomial.

Remove $MQQ^\mathsf T$ for the columns $Q$ of the accumulated orthogonal transformation corresponding to diagonal values above $t^2/2$. Their number is at most $2\|M\|_F^2/t^2$ by the trace. On the remaining columns the squared norm as an operator is at most $t^2/2+t^2/16$. The orthogonal projection does not increase the Frobenius norm. If $M\ne0$, rounding both factors to sufficiently many bits makes the additional Frobenius error at most $\min(t,\|M\|_F)/4$, since a nonzero input entry has magnitude at least two raised to minus its bit length. Use zero if $M=0$. This proves the fact. The same rotation of $M$ also shows that if $\|M_0\|_{\rm op}\le t/4$, the number of removed columns from $M$ is at most $16\|M-M_0\|_F^2/t^2$, since on each such column $u$ of the rotation, $\|Mu\|>t/\sqrt2$.

## Simulating arbitrary matrices

We first obtain the following property for arbitrary square dyadic $A$ of size $n$ and polylogarithmic bit length. With probability $1-\nu$, where $\nu$ is negligible, preprocessing returns a dyadic map $P_A$ satisfying
$$
              \|I_B\otimes A-P_A\|_F^2\le n^{-\eta} B\|A\|_F^2,
                     \qquad \eta=\delta/4 .                       \tag{2}
$$
Computing the map on one argument uses $\widetilde O(h)$ ordinary work and a bounded number of additional linear operations each having supplied factors of inner dimension $O(h n^{-\alpha})$ for a fixed $\alpha>0$. All intermediate entry bit lengths are polylogarithmic. We account for the additional linear operations below.

Take $\alpha=\delta/8$. Choose a dyadic power of two $\tau$ between $n^{\alpha/2}\|A\|_F/\sqrt n$ and twice that quantity. Handle zero directly. Use offline trimming at $t=\tau$ and write $A=A_0+L$ with $\|A_0\|_{\rm op}\le 2\tau$ and $L$ supplied in rank $O(n^{1-\alpha})$. The cost of $I_B\otimes L$ is an allowed additional operation.

### Coupling two Gaussian matrices

Put $m=1024n$ and let $G,H_0$ have shapes $n\times m,m\times n$ with all entries independent standard normal. There is a coupling of $G$ to a matrix $H$ with the same marginal distribution as $H_0$ so that, with overwhelming probability,
$$
            GH=(m/(16\tau)) A_0,\qquad
            \|G\|_{\rm op},\|H\|_{\rm op}\le 2\sqrt m .           \tag{3}
$$
This section uses ideal reals. Write $P=(GG^\mathsf T)^{1/2}$, $Q=(H_0^\mathsf T H_0)^{1/2}$ and $U=P^{-1}G$. Complete $U$ by an orthogonal frame of another $n$ rows $V$, sampling uniformly in its orthogonal complement. Set
$$
            F=P^{-1}\frac m{16\tau} A_0 Q^{-1},\qquad
            H=(U^\mathsf TF+V^\mathsf T(I-F^\mathsf T F)^{1/2})Q .
$$
If the singular values of $P,Q$ are outside $[\sqrt m/2,2\sqrt m]$ use $F=0$ in the second formula. Otherwise $\|F\|_{\rm op}\le1/2$. Conditioned on $P,Q$, the stacked frame is uniform by right rotation invariance. Thus the parenthesized factor has orthonormal columns with rotation-invariant law, the same as the frame of $H_0$ given $Q$. This proves the marginal assertion. On the good event (3) follows from $UV^\mathsf T=0$.

The exceptional probability is exponentially small. For example for a fixed unit direction the squared length after applying $G^\mathsf T$ has a chi-square law with $m$ degrees of freedom. The moment generating function $(1-2s)^{-m/2}$ bounds the probability of leaving $[m/2,3m/2]$ by $2e^{-m/32}$. Take a $1/8$-net of at most $17^n$ unit vectors by packing. Controlling the quadratic form $GG^\mathsf T/m-I$ on this net by $1/2$ bounds its norm by $(1/2)/(1-2/8)=2/3$. The same reasoning applies to $Q$. For construction of $V$, take a fresh $n\times m$ Gaussian array restricted to the complement, normalizing its rows by the inverse positive square root of its Gram matrix. Its nonzero ambient dimension is $m-n$, giving the same bounds with $m-n$ in place of $m$.

### Using the sign hypothesis

Each $n\times n$ square subblock of either array separately is iid Gaussian. Approximate an entry by
$$
       z'=\sum_{j=1}^r w_j d_j(z),\qquad d_j(z)\in\{-1,1\},
       \qquad \sum_j |w_j|\le O(\log n)
$$
with dyadic weights and $r=O(\log n)$. On the interval of radius $2^{\lceil\log_2\log_2(n+2)\rceil}$ about zero use a power of two equal intervals of width at most $n^{-10}$ and round to their centers, taking the extreme centers beyond the range. The signed binary digits of the center are odd functions of the entry off the endpoints. Hence every digit matrix on one subblock has the distribution in (1), irrespective of dependence across uses. With probability $1-o(1)$ all entries are in range and all $O(\log n)$ applications of (1) succeed. By the triangle inequality the sums of these maps on all subblocks give
$$
   \|S_G-I_B\otimes G\|_F,\quad\|S_H-I_B\otimes H\|_F
       \le O(\sqrt{Bmn}\,n^{-\delta/2}\log n)=:E_* .
$$
The dimensions are at most $1024h$.

Trim $S_G$ at a dyadic threshold $t\in[8\sqrt m,16\sqrt m]$. Since $I_B\otimes G$ has operator norm at most $t/4$, the rank removed is $O(E_*^2/m)=O(h n^{-\alpha})$. The removed matrix has Frobenius norm $O(E_*)$, by the triangle inequality on the removed orthonormal columns and rounding the two factors with extra precision so their product has error at most $n^{-10}$. Write $\widehat S_G$ for the trimmed map. Then
$$
  \|\widehat S_G S_H-I_B\otimes GH\|_F
       \le \|\widehat S_G\|_{\rm op} E_*+
            \|\widehat S_G-I_B\otimes G\|_F\|H\|_{\rm op}
       \le O(\sqrt m E_*) .
$$
Use the map $I_B\otimes L+(16\tau/m)\widehat S_G S_H$, rounding the scalar multiplier to relative error at most $n^{-10}$. The error relative to $\sqrt B\|A\|_F$ is at most $O(n^{\alpha/2-\delta/2}\log n+n^{-10})$. This gives (2).

### Finite precision and reliability

Only the digit arrays need Gaussian generation. Couple all independent entries to continuous Gaussians within $2^{-\log_2^2 n}$ except with negligible probability by the Gaussian sampling of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] with increased precision. Use $G/\sqrt m$, $H_0/\sqrt m$, the normalized auxiliary array and $A_0/\tau$, all bounded on the good event. The Gram matrices used in normalization have spectra in a fixed compact subinterval of $(0,\infty)$ there, as does $I-F^\mathsf TF$. Compute square roots and inverse square roots by the binomial series after multiplying the argument by a fixed positive constant to put its distance from $I$ below a fixed constant less than one. Take $O(\log^3 n)$ terms. The Lipschitz bound follows by telescoping each power and summing the resulting geometric derivative bound. Operator error due to entry rounding in a matrix product is bounded by dimensions times the entry error times bounds on the two factors. A sufficiently large fixed power of $\log n$ in bit precision therefore gives negligible entry errors, including conversion back by $\sqrt m$. Use the formulas without the $F=0$ fallback and with fixed size caps in the arithmetic. On the good event the probability of a digit discrepancy is negligible by the bounded density of every ideal marginal and a union bound over polynomially many endpoints and entries.

Repeat this preprocessing independently $\lceil\log_2^2(n+2)\rceil$ times. Verify rank costs, bit bounds and (2) directly by computing the maps on all basis vectors. Rational exponents in tests can be cleared by fixed powers. On the good events above there is slack in the constants for the tests. Except with negligible probability at least one map passes. Use any passing map, or a bounded fallback if none passes. All computations, including these checks, have fixed polynomial bounds independent of the final number of online columns.

## Correcting a succession of residuals

Let $n_0=n$ and define
$$
 n_{j+1}=n_j^{b+1},\qquad B_j=n_j^b,\qquad
 M_0=A,\qquad M_{j+1}=I_{B_j}\otimes M_j-P_{M_j}.
$$
Now take $A$ to be a bit matrix. Use (2) a fixed number $J$ of times chosen so that $\eta\sum_{j<J}(b+1)^j>6$. All $M_j$ are computed explicitly in preprocessing and are dyadic of polylogarithmic bit length at fixed $J$. Conditional on success,
$$
      \|M_J\|_F^2\le T n^{-6}\|A\|_F^2,\qquad
              T=n_J/n=\prod_{j<J} B_j.
$$
By telescoping, $I_T\otimes A-M_J$ is a sum of replicated $P_{M_j}$.

Take any input $X$ of $T$ bit columns. Randomly permute its columns and independently multiply them by fair signs. Apply this last sum to the result, undo the signs and permutation, and round to integers. For any one original column $x$, its squared error before rounding has expectation at most
$$
            (n/T)\|M_J\|_F^2\le n^{-3}.
$$
Indeed it goes to a uniform output block. Within any fixed output block row of $M_J$, cross terms between contributions from distinct input blocks average to zero by the signs. Each remaining squared contribution is bounded by the squared Frobenius norm of its block times $n$. Thus every individual original column is correct after rounding except with probability at most $4n^{-3}$. Use independent repetitions of the signs and permutation and take a majority with $\lceil\log_2^2(n+2)\rceil$ trials. The resulting error probability is negligible even after a union bound over a fixed polynomial number of columns, including the preprocessing errors. Random permutations can be obtained by sorting long random keys.

## Online cost

For a product with the short side on the left, transpose the rectangular routine of [[UNEQUAL_RECTANGULAR_PRODUCTS|Lemma 6]] with one operand fixed. In the exact rational bilinear algorithm there, run the left substitutions as usual, reverse the two other linear maps with transposed coefficients and retain the same diagonal multipliers. This exchanges the two right-hand dimensions and computes the transpose. Reversing additions and distributing each scalar factor takes linear work in the original edges and boundary sizes. The lemma bounds the common denominators, lengths and stage counts of the linear substitutions by polylogarithms, so the same bit bounds apply to their transposes.

To run $S$ with data-dependent wiring, number its gates in topological order, padding to a power of two, and include input positions and output copies. To evaluate a consecutive interval, evaluate its first half, route the signals crossing to its second half, and evaluate its second half. An interval of length $s$ has at most $2s$ target operand slots. Use sorting and copying on the first half's gate outputs and second half's operand requests, testing the source indices for membership in the first half. Inputs to the interval from earlier intervals are already present in their slots. This takes $\widetilde O(s)$ work at the split and hence $\widetilde O(h)$ for the full circuit. Both the uniform printer and bit simulation fit this bound. Preprocessing can include the topological sort.

Take an additional $n^c$ groups of $T$ columns, for sufficiently large fixed integer $c$. For $j<J$ each additional linear operation at level $j$ has outer dimensions at most $1024 n^{a_j}$ for $a_j=(b+1)^{j+1}$ and a supplied two-factor description of inner dimension at most $O(n^{a_j-\alpha(b+1)^j})$. It acts identically on at least $n^c$ argument vectors. Choose $c$ with
$$
              a_j-\alpha(b+1)^j<a_j c/(a_j+c)
$$
for all the finitely many $j$. Apply [[UNEQUAL_RECTANGULAR_PRODUCTS]] and its transposed form, using constant tiling or padding for the factors $1024$ and other constants. This costs $\widetilde O(n^{a_j+c})$ per $n^c$ vectors. Each level therefore takes $\widetilde O(n^{1+c}T)$ work and printing time on all its arguments, which includes all ordinary calls to (1). All dimensions, bit lengths, dyadic sums and number of repetitions are as required.

Since $T$ is a fixed power of $n$, split $n^{k+1}$ columns into groups of $n^c T$ for large fixed $k$. The polynomial preprocessing is paid once for each left matrix and fits by increasing the order threshold. This proves the stated result on bit products.

## From bit products to estimators

Split each dyadic factor into signs and bit positions. Summing the shifted bit products adds only a polylogarithmic factor. Round only at the points specified by the inference simulation.

Use [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS]] and the independent-column dense simulation of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Each fresh Gaussian square matrix is simulated by rank-one conditional updates with private padding in $\widetilde O(n)$ per column and query, even for repeated queries and transposes. All model square products are now available at the indicated cost. The remaining operations and averaging fit $\widetilde O(n^{k+2})$ too. With ideal dense products the mean squared error is at most $O(V_N/n^{k+1})$ plus a negligible quantity by the independent-column coupling. Use new preprocessing for each model multiplication to ensure the adaptive guarantee and clip the final result. A union bound and boundedness give only a negligible additional error. This is absorbed by [[REGULAR]]. A live square product gives $t_I=\Omega(n^2)$, so the pair fits [[MECHANISTIC_TO_ORDER_K]] using [[SAMPLING_THEN_ENUMERATION]] below threshold and enlarging constants for small widths. Use [[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON]] in the absence of live square products.

## Limits of the reduction

One possible construction uses a butterfly factorization with low ranks on complementary blocks. The following argument counts dense transfer coefficients. The equation numbers in this section are local.

Let $D$ be an $n$ by $n$ matrix of independent fair signs, $B\ge 1$, $h=nB$. Fix two isometries $U,V:\mathbb C^h\to\mathbb C^H$, allowing $H\ge h$, and set
$$
           M=U (I_B\otimes D) V^*,\qquad \|M\|_F^2=nh .
$$
Fix levels $s=0,\ldots,L$, with $L\ge1$. At every level partition the $H$ rows and $H$ columns separately and form all cells $C=I\times J$ of the product partition $\mathcal P_s$. The row partition coarsens and the column partition refines at every step. Start with singleton rows and end with singleton columns. No balance or bound on branching is needed.

At each level allow an arbitrary matrix $Y_s$ of order $H$, with
$$
 d_C=\operatorname{rank}Y_s[C]\qquad (C\in\mathcal P_s).
$$
Use distinct cell names at different levels. Define the transition cost
$$
 \mathcal T=\sum_{s=0}^{L-1}
       \sum_{\substack{C\in\mathcal P_s,\ C'\in\mathcal P_{s+1}\\ C\cap C'\ne\varnothing}}
                 d_C d_{C'} .
$$
For one common matrix $Y$, this counts the dense transfer coefficients in the usual construction. In a cell $I\times J$ one stores $d_C$ coordinates of $Y[I,J]x[J]$ in a basis for the column space. Propagate from the singleton-column end towards the singleton-row end. In that order the transition from $I'\times J'$ to $I\times J$ restricts each contribution to $I$ and adds over $J'\subseteq J$. This needs a matrix of size $d_C$ by $d_{C'}$ per intersecting pair. The theorem counts the coefficient slots for dense transfers even if some particular transfer could be performed more cheaply.

**Restricted lower bound.** Put $\ell=\lceil\log_2(2H(L+1))\rceil$. With probability at least $1-\exp(-c n^2/(L+1)^2)$, simultaneously for every choice of the approximants,
$$
 \sum_{s=0}^L\|Y_s-M\|_F^2\le nh/16
   \quad\Longrightarrow\quad
 \mathcal T\ \ge\ \frac{c\,nh}{(L+1)^4\ell^5}.                 \tag{1}
$$
Here $c>0$ is absolute. In particular the bases and partitions can be chosen from a fixed list of size $\exp(o(n^2/(L+1)^2))$ when $L$ is polylogarithmic. If $H\le n^{O(1)}$, the error tolerance includes the power saving in (1) of Theorem 43 with a single common approximant. For $H=h$ and balanced binary trees, each level has $h$ cells and there are $2h$ intersecting pairs at each step. A uniform bound on all block ranks must then be at least $\sqrt n/\operatorname{polylog}n$.

### Replacing adaptive ranks by fixed projectors

For every cell write $M[C]=\sum_a D_a A_a$, with $a$ indexing the $n^2$ signs and deterministic $A_a$ of that cell's shape. Put
$$
                 \mu_C=\sum_a\|A_a\|_F^2=\mathbb E\|M[C]\|_F^2 .
$$
At each level the sum of these numbers is $nh$. Fix orthonormal eigenbases in decreasing eigenvalue order for
$$
                  \sum_a A_a A_a^*,\qquad \sum_a A_a^* A_a .
$$
For every dyadic integer $d=1,2,4,\ldots,2^{\lceil\log_2 H\rceil}$ let $P_{C,d}, Q_{C,d}$ project onto the first $Kd$ vectors of the respective bases, capped at the available dimension. Here $K$ will be a positive integer. Write
$$
          Z_{C,d}=(I-P_{C,d}) M[C] (I-Q_{C,d})=\sum_a D_a B_a .
$$
Both covariance matrices $\sum B_a B_a^*$ and $\sum B_a^*B_a$ have operator norm at most $\mu_C/(Kd)$ and trace at most $\mu_C$. This follows by first bounding the projector on the other side by the identity and using the eigenvalue order.

Let $E_{C,d}$ be the sum of the squares of the largest $d$ singular values of $Z_{C,d}$, padding with zeros. Then
$$
                      \mathbb E E_{C,d}\le\sqrt{3/K}\,\mu_C .             \tag{2}
$$
Indeed put $Z=Z_{C,d}$. In $\mathbb E\operatorname{tr}(ZZ^*ZZ^*)$ the nonzero terms pair the four indices in one of three ways. Treating the all-equal terms three times only increases the result. Two pairings give the traces of the squares of the covariance matrices. In the third use
$$
 \big|\operatorname{tr}(B_a B_b^* B_a B_b^*)\big|
               \le \|B_a B_b^*\|_F^2
$$
and sum to bound it by the trace of the square of the second covariance matrix. The resulting estimate is $3\mu_C^2/(Kd)$. Now use $E_{C,d}^2\le d\operatorname{tr}(ZZ^*ZZ^*)$ and Cauchy–Schwarz.

There are at most $2\ell$ choices of $d$. Take $K=\lceil 10^6 (L+1)^2\ell^2\rceil$. By (2) and Markov's inequality, with probability at least $9/10$,
$$
                   \sum_{s,C,d} E_{C,d}\le nh/8 .                       \tag{3}
$$
For each cell round its actual rank $d_C$ up to the next power of two (leaving a power of two unchanged), then use the corresponding projectors $P_C,Q_C$. If $d_C=0$, set both to zero. Their ranks are at most $2K d_C$. For $d_C>0$ the projected approximant $(I-P_C)Y_s[C](I-Q_C)$ has rank at most the rounded $d$. Hence
$$
      \|(I-P_C)M[C](I-Q_C)\|_F^2
         \le \|Y_s[C]-M[C]\|_F^2+E_{C,d}.
$$
Indeed the squared distance from $Z$ to any matrix of rank at most $d$ is at least $\|Z\|_F^2-E_{C,d}$, by projecting away its column space. At rank zero the same bound holds with no second term.

Let $\mathscr R_s$ and $\mathscr C_s$ be the two orthogonal projections on matrix space acting in every cell by left multiplication by $P_C$ and right multiplication by $Q_C$, respectively. They commute. On (3), every choice of $Y_s$ with total squared error at most $nh/4$ satisfies
$$
          \sum_{s=0}^L \|(1-\mathscr R_s)(1-\mathscr C_s) M\|_F^2
                            \le 3nh/8 .                               \tag{4}
$$

### Passing between successive levels

At the initial level one can replace $\mathscr C_0$ by zero without changing (4). Indeed on each cell of positive rank $\mathscr R_0$ already acts by the identity. At the last level similarly replace $\mathscr R_L$ by zero. The commuting projections at each level then give
$$
 \sum_s(\|\mathscr R_s M\|_F^2+\|\mathscr C_s M\|_F^2)
                            \ge (L+1)nh-3nh/8 .
$$
For successive levels $\mathscr R_s$ and $\mathscr C_{s+1}$ commute as well. On every intersection of $I\times J$ and $I'\times J'$ they act by left and right projections on the same rectangle $I\times J'$, since $I\subseteq I'$ and $J'\subseteq J$. Thus
$$
 \|\mathscr R_s M\|_F^2+\|\mathscr C_{s+1} M\|_F^2
                     \le nh+\|\mathscr R_s\mathscr C_{s+1}M\|_F^2 .
$$
Summing and using the endpoint convention proves
$$
                   \sum_{s<L} \|\mathscr R_s\mathscr C_{s+1}M\|_F^2
                                \ge 5nh/8 .                            \tag{5}
$$

For each intersection, every coefficient of the restricted matrix in the two fixed eigenbases has the form $u^* M v$ for unit vectors supported on the respective index sets. The sum of the squared moduli of its sign coefficients is at most one. In fact, split $U^*u,V^*v$ into $B$ blocks $f_t,g_t$ of length $n$. The matrix of coefficients is $\sum_t \overline f_t g_t^{\mathsf T}$, of Frobenius norm at most $\sum_t \|f_t\|\|g_t\|\le1$. Therefore
$$
                   \Pr(|u^* M v|\ge t)\le 4\exp(-t^2/4)
$$
by the real sign tail bound on real and imaginary parts. There are exactly $H^2$ coefficients per transition before selecting the projections, as the intersections partition the matrix. With probability at least $9/10$ all these squared moduli are at most $40\ell$ simultaneously. On this event the left side of (5) is at most
$$
                   40\ell\,(2K)^2\,\mathcal T .
$$
This proves the conclusion for error at most $nh/4$ on an event of probability at least $4/5$, with an absolute constant in the cost bound.

### Probability and adaptive choices

For fixed bases and partitions let $\mathcal B$ be the set of signs admitting total squared error at most $nh/16$ and cost strictly less than the bound just obtained. If nonempty, write $f(D)$ for Hamming distance to $\mathcal B$. For sign matrices at distance $s$ the squared distance of the two matrices $M$ is $4Bs$ by isometry. Consequently if
$$
                        f(D)\le \frac{n^2}{64(L+1)}
$$
then the approximants for the nearest member of $\mathcal B$ also give error at most $nh/4$ for $D$, by the triangle inequality on all $L+1$ levels at once. Hence $\mathbb E f\ge n^2/(80(L+1))$.

Revealing the $n^2$ signs one at a time, the successive increments of conditional expectation of $f$ are conditionally symmetric pairs bounded in modulus by $1/2$. This uses the one-bit Lipschitz property of Hamming distance. Their conditional exponential moments at real argument $t$ are at most $\exp(t^2/8)$, since $\cosh u\le\exp(u^2/2)$. Multiplying the bounds and optimizing the exponential Markov inequality gives
$$
          \Pr(D\in\mathcal B)\le \exp(-2(\mathbb E f)^2/n^2).
$$
This proves (1) after decreasing $c$ and gives the assertion for lists by a union bound.

The result applies to near-linear computation by dense transfers between these cells. It gives no lower bound for unrestricted circuits, for changing bases with arbitrary long descriptions depending on $D$, or for the accuracy of the final estimator in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON]].

# RELATION TO MOTIVATION

A single fixed batch exponent and a single power saving in relative squared Frobenius error suffice. The accuracy need not increase with the requested order. The hypothesis is open, and the restricted lower bound leaves general circuits free to share work across blocks.

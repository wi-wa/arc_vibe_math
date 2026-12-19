# STATEMENT

**Lemma 5.** The budget $N^k$ in Theorem 22(a) can be lowered to $N^{\lceil k/2\rceil}$, which is smaller for every $k\ge2$. The proof uses the Gaussian expansion method of Theorem 22.


Fix $A\in\mathcal A^\circ_{\mathrm{wide}}$ and an integer $k\ge0$. There is an advice-free [[ESTIMATOR|estimator]] with a constant $K$, both depending only on $A,k$, such that for every $N\ge1$,
$$
\boxed{\quad
a_{N,m}\le K(1+\ln N)^K\frac{V_N}{N^{k+1}}
\quad\text{whenever}\quad
m\ge K(1+\ln N)^K N^{\lceil k/2\rceil}.
\quad}
\tag{1}
$$
Since $\lceil k/2\rceil\le k$, this implies that $A$ is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]], including $k=0$.

The class in [[CLASSES]] consists of regular, fixed-length wide programs with Gaussian initialisation, no training updates and no scalar operands in inference. Its entrywise instructions may use fixed rational coefficients. The result is an existence claim for each fixed architecture and order. It allows one program to work at all widths and budgets.

Here $W$ consists of the model bits used by inference, $Y$ denotes one output, $\mu_N(W)=E[Y\mid W]$, $V_N=E\operatorname{Var}(Y\mid W)$ and $a_{N,m}=E(\widehat\mu-\mu_N(W))^2$, as in [[STAGED_PROCESS]] and [[ERROR_AND_ADVANTAGE]]. The circuit and its printer must each cost at most $\kappa m t_I(A,N)$ at **every** budget. Only $W$ and private fair bits are circuit inputs.

**Proof idea.** After observing a fixed number of matrix products computable from the model, the unknown part of each matrix is Gaussian. Comparing two runs with correlated Gaussian parts shows that a polynomial of bounded degree captures the conditional mean to the required accuracy. Each degree is a sum over graphs. Cancelling the leading terms before choosing the graphs to keep limits their cycle ranks to $k$. We can then eliminate at least two cycles per label we have to enumerate.

# PROOF

## 1. Reduction to Gaussian calculations

Write $L=1+\ln N$, $\varepsilon=N^{-1/2}$ and $\widetilde O$ for a bound allowing a fixed power of $L$. Negligible means $O_q(N^{-q})$ for every fixed $q>0$. Constants below may depend on $A,k$.

By [[WIDE_ARCHITECTURE]] and [[CLASSES]], no instruction reads a scalar variable. A row transpose would need such an operand. The only live scalar is the final one, a vector mean or a row product. A last scalar draw on its own would have pruned size polynomial in the precision $b=\lceil\log_2(N+1)\rceil^2$, violating [[ADMISSIBLE]], and a constant has zero noise. A row is used only at the last readout and is independent of its vector argument. The live program otherwise consists of Gaussian draws, coordinatewise sums, products and maxima with fixed coefficients, and scaled square matrix calls in either orientation.

First use standard real Gaussians, exact arithmetic and $\operatorname{cl}$, the clamp to $[0,2]$. Couple each printed draw to this Gaussian by using a uniform $U$ for the inverse normal CDF and the midpoint of its cell of size $2^{-4b}$ for the printed quantile. Outside tails of probability $O(2^{-b})$ the two values differ by $O(2^{-b})$, including rounding, by the quantile derivative bound in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. A union bound covers $O(N^2)$ draws. The fixed program has polynomially bounded magnitudes and error amplification on polynomial boxes, and [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]] bounds the arithmetic error by $N^{O(1)}2^{-b}$. The difference in clamp endpoints is $2^{-b}$. Thus the two bounded outputs differ negligibly in $L^2$.

For a full discrete model the mean over fresh bits equals $\mu_N(W)$, because only $W$ enters the circuit. Integrating the coupling over the fresh draws at fixed coupled models and using Jensen transfers the conditional means with negligible $L^2$ error. The noise also transfers with negligible error by the identity $V_N=\tfrac12 E(Y-Y')^2$ for two fresh outputs on the same model.

### The public data and the expansion

The proof of the expansion is in [[GAUSSIAN_TRANSCRIPTS]], §§1–4, with the independent-site calculation in [[MARKED_SITE_SUMS]]. At a reference site $c,z$ are independent lists of standard normals, $E_0$ is reference expectation, and $P$ averages over $z$ alone. For a model matrix, split every input field $h$ into $Ph$ and $h-Ph$. Orthogonalise the public and private parts separately against earlier inputs for that matrix and orientation. A fresh matrix has one private list. Exact zero remainders give pointwise identities, by continuity and full support. A retained response has the representation $r+y$ of (1) in [[GAUSSIAN_TRANSCRIPTS]], with $r$ a fixed combination of earlier opposite inputs and $y$ a new independent normal in the reference law. Public queries can all be made first using just the model. Let $C=(c_i)_{i\le N}$ be the actual public data.

For a scaled model matrix $A_\nu=M_\nu/\sqrt N$, take the public inputs $U_0,V_0$ in its two orientations. Conditionally on $C$,
$$
A_\nu=H_\nu+\varepsilon(I-\Pi_{V_0})G^{(\nu)}(I-\Pi_{U_0}).
\tag{2}
$$
Here $\Pi$ denotes projection onto the column span, $H_\nu$ is the known part given by (3) of [[GAUSSIAN_TRANSCRIPTS]], and $G$ is a tuple of independent standard Gaussian matrices independent of $C$. The clamped output and its conditional mean given the real model take the forms
$$
\operatorname{cl}(s_N)+\rho_N F,\qquad
\operatorname{cl}(s_N)+\rho_N f_C(G),\qquad f_C(G)=E[F\mid C,G].
$$
For a mean $\rho_N=\varepsilon$ and $s_N$ is the reference expectation of its summand. For a row $\rho_N=1$ and $s_N=0$. In either case
$$
F=\psi_N(T),\qquad
\psi_N(x)=\frac{\operatorname{cl}(s_N+\rho_N x)-\operatorname{cl}(s_N)}{\rho_N}
$$
where $T$ is the centred sum of the final summands divided by $\sqrt N$. We have $|F|\le 2\sqrt N$.

The expansion lemma in §4 of [[GAUSSIAN_TRANSCRIPTS]] holds off a public exceptional set of probability $O(N^{-q})$ for any required fixed $q$. Call the remaining $C$ good. For every fixed $J$, the conditional expectations of $F$, $F^2$, and $F$ times a fixed number of local marks and regular functions of empirical brackets as specified there, admit computable expansions through $\varepsilon^J$ with error $\widetilde O(\varepsilon^{J+1})$. The marks may have coincident site indices. For two runs with independent fresh randomness and correlated residuals of entrywise correlation $t\in[0,1]$, the expansion of $E[F_1F_2\mid C]$ has coefficients polynomial in $t,s$ of bounded degree for either choice $s=\pm\sqrt{2t(1-t)}$, with uniform error. At leading order the two $T$'s are independent given $C$, each with law $\mu_C+\lambda Z$ for $Z$ standard normal, $\lambda\ge0$ constant and $\mu_C$ a tight linear combination of public deviations. The clamp is retained exactly in these integrals.

## 2. The required noise scale

We show $V_N\gtrsim\rho_N^2$, the lower bound in [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE]]. In one run the constraints (7) of [[GAUSSIAN_TRANSCRIPTS]] eliminate the constrained coordinates of the sums in time order by exact affine identities. The coefficients of the free coordinates are population constants. Thus $T$ is a public shift plus a fixed linear functional of the free coordinates. In the leading law (16) there, those coordinates are an affine image of independent normals with triangular linear part and diagonal one. If $\lambda=0$ the linear functional must vanish. Since the identities are exact, the real output would then be model-determined, giving negligible discrete noise. If a mean has $s_N\notin[0,2]$, the concentration in §3 there puts $S=s_N+\varepsilon T$ outside the clamp interval on that same side except with negligible probability. This again gives negligible noise. Both possibilities contradict the polynomial lower bound in [[REGULAR]].

Use the expansion at $J=0$ for $F^2$ and for $F_1F_2$ at $t=1$. At that endpoint the runs use the same model. Consequently on good $C$,
$$
E[\operatorname{Var}(F\mid C,G)\mid C]
=\operatorname{Var}_Z\psi_N(\mu_C+\lambda Z)+\widetilde O(\varepsilon).
$$
Since $\lambda>0$, $s_N\in[0,2]$ and $\rho_N\le1$, $\psi_N$ has slope one on $[0,1]$ or $[-1,0]$. For bounded $|\mu_C|$ two separated subintervals there each have probability bounded below. This bounds the variance below by a positive constant. Tightness gives a fixed bound on $|\mu_C|$ on a set of probability at least $1/2$ for large $N$. Integrating and transferring to the printed draws gives
$$
V_N\ge c_A\rho_N^2.
\tag{3}
$$
Decrease $c_A>0$ for finitely many widths by admissibility.

## 3. A finite Hermite degree suffices

Condition on good $C$ and decompose $f_C=\sum_{j\ge0} f_{C,j}$ by total Gaussian Hermite degree in $G$. With $G'$ an independent copy, put
$$
K_C(t)=E_{G,G'} f_C(G) f_C(tG+\sqrt{1-t^2}G')
=\sum_{j\ge0}t^j\|f_{C,j}\|_2^2.
\tag{4}
$$
To see the eigenvalue $t^j$, condition the Gaussian generating function $\exp(\langle x,G\rangle-\|x\|^2/2)$ for the second argument on $G$. Its conditional expectation is the generating function at $tx$. Compare coefficients. Polynomials are dense in Gaussian $L^2$, since a function orthogonal to them has Gaussian-weighted Fourier transform entire with all derivatives zero at zero. Parseval justifies the endpoint $t=1$.

This kernel equals the two-run expectation above. Expand through $J=2k+1$, average the two signs of $s$, and replace $s^2$ by $2t(1-t)$. The result is a polynomial in $t$ of some fixed maximum degree $D$, with uniform error $\widetilde O(N^{-k-1})$. A degree bound comes simply from counting the powers in the finite calculation. The coefficients can depend on $C,N$.

Take the divided difference $\mathcal D$ of order $D+1$ at fixed distinct nodes $1=t_0>t_1>\cdots>t_{D+1}\ge0$. It vanishes on the approximating polynomial. Applying the divided-difference recursion to $(1-xt)^{-1}$ gives $x^{D+1}/\prod_i(1-xt_i)$. Comparing coefficients shows $\mathcal D[t^j]\ge1$ for $j>D$, since the expansion includes the power $t_0^{j-D-1}=1$ and all terms are nonnegative. The divided difference is a fixed linear combination of point evaluations. By (4),
$$
\sum_{j>D}\|f_{C,j}\|_2^2\le\mathcal D[K_C]
=\widetilde O(N^{-k-1}).
\tag{5}
$$
This step uses no derivative of the network output.

## 4. Recovering the low degrees as sums over graphs

For an ordered list $\alpha$ of $e$ entries of $G$, let $\mathopen{:}G_\alpha\mathclose{:}$ be the Wick product, obtained by taking those derivatives of the generating function at $x=0$. Repetitions are allowed. For $1\le e\le D$,
$$
f_{C,e}=\frac1{e!}\sum_\alpha M_\alpha{:}G_\alpha{:},
\qquad M_\alpha=E[F{:}G_\alpha{:}\mid C].
\tag{6}
$$
Indeed $E[{:}G_\alpha{:}\,{:}G_\beta{:}]$ counts permutations matching the entries of $\alpha$ to those of $\beta$, by the product of two generating functions or the Wick–Isserlis identity in [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|Theorem 5.5]]. Grouping lists by multiplicities gives (6), and Cauchy–Schwarz gives for any array $B$
$$
\left\|\frac1{e!}\sum_\alpha B_\alpha{:}G_\alpha{:}\right\|_2^2
\le\frac1{e!}\sum_\alpha |B_\alpha|^2 .
\tag{7}
$$

### Coefficients from one transcript

Consider a private query to a model matrix. In the orientation of this call use (5)–(6) of [[GAUSSIAN_TRANSCRIPTS]]. The earlier input arrays $U,V$ include the public ones, $h^\circ=(I-\Pi_U)h$, $v=\|h^\circ\|^2/N$, and $d$ is the conditional mean of the response variable $y$. The new observation is of the remaining Gaussian block on the unit direction $h^\circ/\sqrt{Nv}$. In the coordinates of $G$ it adds $\Delta$ to the conditional mean and subtracts $\Omega$ from the conditional covariance, where
$$
\Delta_{ij}=\varepsilon (y-d)_i h^\circ_j/v,\qquad
\Omega_{ij,i'j'}=\varepsilon^2
(\mathbf1_{i=i'}-(\Pi_V)_{ii'})h^\circ_jh^\circ_{j'}/v .
\tag{8}
$$
Interchange the two ends for a transpose call. In fact the newly revealed vector is $(y-d)/\sqrt v$ in the output complement of the column space of $V$. Its outer product with the unit input gives $\Delta$, and its covariance times the input projection gives $\Omega$. Different matrix names occupy separate blocks.

Condition successively on the transcript, including fresh vector and row draws and fresh matrix answers. Fresh observations impose no additional conditions on $G$ once the earlier history is fixed. By Gaussian conditioning, the conditional expectation of the generating function is
$$
\exp\left(\sum_{\text{private model calls}}
\big(\langle x,\Delta\rangle-\tfrac12 x^\top\Omega x\big)\right).
\tag{9}
$$
The output is determined by the transcript. Thus $M_\alpha$ is the expectation of $F$ times the indicated derivative of (9). Distribute the listed entries among the calls. At each call split its assigned entries into singles contributing $\Delta$ and pairs contributing $-\Omega$.

Use these formulas on the concentration window, with bounded cutoffs around the population Gram matrices. The error per list from the complement is smaller than any prescribed inverse power of $N$ by choosing the window accordingly. This follows by applying Cauchy–Schwarz to the original $F{:}G_\alpha{:}$, since $|F|\le2\sqrt N$ and its Wick factor has second moment at most $e!$. The cutoffs depend only on the transcript.

### Counting powers

Each derivative contributes one $\varepsilon$ in (8), including two per pair. After extracting $\varepsilon^e$, use the one-run expansion to order
$$
J_1=2D+k .
$$
All appearing factors are site fields and rational functions of the empirical brackets, with safe denominators on the window. In particular $\varepsilon V[V,V]^{-1}w$ in $d$ uses $\varepsilon w=[Z,h]-[V,r]$. Expand in the same sums as the likelihood. There are $O(N^{2e})$ lists at degree $e$. Even ignoring the extracted $\varepsilon^e$, (7) bounds the total squared error of the coefficient approximations at this degree by
$$
\widetilde O\big(N^{2e}\varepsilon^{2(J_1+1)}\big)
=\widetilde O(N^{-k-1}).
\tag{10}
$$
The same order suffices for degree zero, $E[F\mid C]$.

For $e>0$ draw a named directed edge for each entry. Its two ends carry the row and column indices. In the expansion the following rules apply.

* The leading factors of $h^\circ$ and $y-d$ are $h$ and $y$. Both have $P$-mean zero at a private model query. Every correction to either has at least one extra $\varepsilon$ since $a$ and the coefficients of $d$ vanish at the population brackets. Also $v^{-1}$ starts at one.
* An identity in $\Omega$ joins two ends at a degree-two vertex with weight one. Its alternative, $\Pi_V=\varepsilon^2 V[V,V]^{-1}V^\top$, supplies an extra $\varepsilon$ for each of the two separate ends.
* Each other end is a site mark. The partition formula in [[MARKED_SITE_SUMS]] merges the ends in each block into a vertex. A singleton of a leading centred mark requires an extra $\varepsilon$. For any other single end this factor is already present by the previous two rules.

Consequently the result is a bounded number of terms of the form
$$
\varepsilon^{e+p} A_C
\sum_{i_1,\ldots,i_v=1}^N
\left(\prod_{a=1}^v w_a(c_{i_a})\right)
{:}\prod_{j=1}^e G^{(\nu_j)}_{i_{s_j}i_{t_j}}{:}.
\tag{11}
$$
Here $v$ now denotes the vertex count. Distinct vertices may have equal labels. The coefficients $A_C$ and all the local weights are $\widetilde O(1)$ on good $C$. If $\ell$ counts vertices of degree one, the extra powers at those ends give
$$
p\ge\ell,\qquad \|\text{term}\|_2^2=\widetilde O(N^{-(e-v+p)}).
\tag{12}
$$
Indeed every vertex is incident to some edge, so its label is recovered from the ordered list of edge indices. Apply (7) to the $N^v$ assignments with coefficient size $\widetilde O(\varepsilon^{e+p})$, absorbing fixed factorials. This reasoning includes loops, parallel edges and equal labels.

### Cancellation before truncation

For every $e>0$, cancel the entire $p=0$ sum **before imposing any restriction on $e-v+p$**. To verify this, fix the ordered indices and their assignment to calls. At order zero the marked expansion gives the common leading expectation of $F$ times the reference moment of all the local marks at their actual sites, including coincidences. After stripping the powers of $\varepsilon$, the single and pair factors from (8) are $y_i h_j$ and $-\mathbf1_{i=i'}h_jh_{j'}$. At the last call with at least one assigned entry, the new reference $y$ is a vector of independent standard normals, independent of $h$ and of all earlier factors given $C$ and the earlier reference variables. For any formal test matrix $x$,
$$
E_y\exp\big(\langle x,yh^\top\rangle-\tfrac12\|xh\|^2\big)=1 .
$$
The derivative of positive degree at that call is therefore zero after averaging. It sums exactly the single and pair choices of that call. The same argument uses $x^\top$ for the other orientation. Thus all $p=0$ terms together vanish, without any cost or any truncation error.

Keep precisely the remaining terms with $e-v+p\le k$. Each discarded term has squared norm $\widetilde O(N^{-k-1})$ by (12), and there are boundedly many. Let $\widehat f$ be the resulting sum plus the degree-zero approximation. Using (5), (10), (12) and the triangle inequality gives, on good $C$,
$$
E_G\big[(\widehat f-f_C(G))^2\mid C\big]
=\widetilde O(N^{-k-1}).
\tag{13}
$$
The index-list calculation defines a fixed collection of graph formulas. The estimator never enumerates the $O(N^{2e})$ coefficient lists.

## 5. Why the graphs fit the budget

The full contraction argument is in [[CONTRACTING_WICK_GRAPHS]]. For clarity, a retained positive-degree graph satisfies
$$
0\le\sum_x(\deg x-2)_+=2(e-v)+\ell
\le 2k-2p+\ell\le2k-1,
\tag{14}
$$
because $p\ge1$ and $p\ge\ell$. For $k=0$ this is impossible, so the public degree-zero calculation alone suffices.

Wick inversion replaces disjoint pairs of edges by minus their covariance. A nonzero pair identifies the two sources and the two targets and removes the paired edges. Removing one incidence at each of two distinct vertices of degrees $a,b$ and merging them changes their contribution to $(a+b-4)_+\le(a-2)_++(b-2)_+$. At the same vertex the degree drops by two. Apply this twice per pair, also for loops. Thus (14) bounds the excess after inversion. Every connected component of cycle rank $r$ has $2(r-1)$ bounded by that excess, so $r\le k$ by integrality.

Absorb loops and combine parallel tables. A vertex of degree at most two can be summed over in $O(N^3)$ operations, creating at most a table on its two neighbours and never increasing cycle rank. If the remaining connected simple graph has minimum degree at least three, it has rank at least three. Choose a leaf of a spanning tree and fix its label in each of $N$ branches. The remaining graph is connected, and its rank falls by the degree of that vertex minus one, at least two. A branch therefore fixes at most $\lfloor(k-1)/2\rfloor$ labels. Components multiply separately. Since the graph size is fixed, for $k\ge1$ all contractions together cost
$$
O(N^{3+\lfloor(k-1)/2\rfloor})=O(N^{2+\lceil k/2\rceil}).
\tag{15}
$$

## 6. The advice-free estimator

### Evaluation from the model

Recover the wired model positions by replaying the live instruction templates, as in the reduction of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Complete each partially observed model word independently conditional on its wired bits by [[LOCAL_COMPUTATION]], §2. This costs polynomial time in $b$ per word and restores the joint model law up to negligible total variation. It preserves the target $\mu_N(W)$.

1. Compute the public data $C$. Form the empirical moments and deviations, the degree-zero approximation, the coefficients and all local weights for (11). They are obtained from the one-run series in [[GAUSSIAN_TRANSCRIPTS]]. The two-run series was used only to fix the finite degree bound $D$.
2. When a positive degree is needed, use a fresh independent Gaussian matrix $G_0^{(\nu)}$ for each required model matrix. Form
$$
\widehat G^{(\nu)}
=\sqrt N(A_\nu-H_\nu)+G_0^{(\nu)}
-(I-\Pi_{V_0})G_0^{(\nu)}(I-\Pi_{U_0}).
\tag{16}
$$
By (2), in the real calculation this has exactly the joint law of $G^{(\nu)}$ with $C$ and the model. The first term recovers the residual on which the conditional mean depends. The other terms supply independent entries in the complementary Gaussian subspace. All public projections have bounded rank and cost $O(N^2)$ per matrix.
3. Evaluate the retained (11) at $\widehat G$ by §5. Add the degree-zero approximation and return $\operatorname{cl}(s_N)+\rho_N\widehat f$ clamped to $[0,2-2^{-b}]$ and rounded to the output grid.

### Accuracy on bits

By [[LOCAL_COMPUTATION]], §1, local Gaussian expectations at any prescribed inverse-polynomial accuracy cost $\operatorname{poly}(L)$ bit operations each. This applies to the population projections, the conditional moments, and the Gaussian integrals of polynomial corrections against (2) of [[GAUSSIAN_TRANSCRIPTS]]. All dimensions and series orders are fixed by $A,k$. Only the finite choices of zero remainders, positive rational lower bounds on fixed pivots and fixed precision constants must be built into the program. No real constant is supplied as advice.

Use the stipulated Gaussian sampler for the independent fillers, coupled as in §1. Choose good public data with failure probability $O(N^{-k-3})$ and restrict the underlying Gaussian draws and fillers to polynomial boxes with a failure bound at least as strong. The public normalised Gram inverses are bounded there. Membership in the good public set is used only for the analysis. Local functions have polynomial difference bounds, including at maxima. Compare each local routine to its exact value at its given argument, then use those difference bounds to propagate argument errors. The remaining operations have polynomial magnitudes and polynomial amplification of absolute errors. Indeed they are fixed compositions of bounded inversions, products of bounded arity, and sums of polynomial length with exact dyadic addition before rounding. The number of elimination and branching levels in §5 is fixed. Use guard bits and sufficiently large constant multiples of $\lceil\log_2(N+1)\rceil$ bits for the required inverse-polynomial working accuracy. Reject unsafe inverses or overflow with a bounded output, with slack so this never happens on the indicated good events for large $N$.

The real estimate has squared error $\widetilde O(\rho_N^2N^{-k-1})$ on good $C$ by (13) and (16). Clamping to $[0,2]$ cannot increase error. The changed endpoint and final rounding cost at most $2\cdot2^{-b}$ in absolute value. Choose the working precision so all other numerical errors on the good events are $O(N^{-k-3})$ in absolute value. On failures both output and target are bounded in $[0,2]$. Since $\rho_N^2\ge1/N$, the coupling, total variation bound, and (3) now give
$$
E(\widehat\mu-\mu_N(W))^2
=\widetilde O(\rho_N^2 N^{-k-1})
=\widetilde O(V_N N^{-k-1}).
\tag{17}
$$

### Printing time and all budgets

A live reduction costs $\Omega(N)$ edges and a live square product costs $\Omega(N^2)$ by the schoolbook template argument in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Identifying the wired bits takes $\widetilde O(t_I)$ time. Without a live square product there is no residual matrix and the whole calculation uses $\widetilde O(N)$ work. Otherwise the public calculations and (16) cost $\widetilde O(N^2)$. Combining (14)–(15) with these costs gives $\widetilde O(t_I N^{\lceil k/2\rceil})$.

Each local computation has a polynomial worst-case time bound in $L$ and can be unrolled as a Boolean circuit with polynomial overhead in $L$. The longer loops over labels use fixed bounds and address formulas. They print uniformly with at most polylogarithmic overhead per operation. Use NAND gates, obtain constants from a private bit, remove unused nodes backwards and put identity gates on the ordered output bits as in [[CIRCUIT]]. These steps bound both printing time and edge count by
$$
C_1 t_I\,\lceil\log_2(N+1)\rceil^{C_2}N^{\lceil k/2\rceil}
$$
for fixed positive integers $C_1,C_2$.

Use the construction when $m$ reaches the displayed bound divided by $t_I$, ignoring surplus budget. Compare by successive integer divisions, or cap the integer products at the budget. Computing the dyadic logarithm by halving costs $O(1+\log N)=O(t_I)$ steps. At smaller budgets and finitely many small widths print one inference copy with private fresh inputs. It has cost and printing time $O(t_I)$ and error $V_N$. Thus one constant $\kappa$ works for every $N,m$ in [[ESTIMATOR]]. Enlarge $K$ in (1) to dominate the switch threshold, the error constant and logarithmic power in (17), and $N^{k+1}$ at the exceptional finite widths. This proves (1) with no explainer. $\square$

# RELATION TO MOTIVATION

This lemma is part of the proof of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]].

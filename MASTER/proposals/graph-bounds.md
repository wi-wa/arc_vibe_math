# Graph bounds for retained terms

[Master](../../MASTER.md) · **Proposed proof**

The first three arguments price contractions of closed graphs. The last identifies which data must be retained if further contractions are allowed.

1. [Lower work exponents for the retained Wick graphs](#faster-closed-wick-contractions)
2. [From fractional matching loss to contraction work](#fractional-cover-and-work)
3. [Pathwidth after concentrated observations](#pathwidth-after-concentrated-observations)
4. [An exact and filtered interface for partially contracted Gaussian diagrams](#open-wick-interface)

Section and equation numbers are local to each argument.

<a id="faster-closed-wick-contractions"></a>

## Lower work exponents for the retained Wick graphs

For $k\ge1$ put

$$
 w_k=\max\!\left(2,\ \max\{\operatorname{pw}(Q)\mid
 Q\text{ connected simple cubic},\ |V(Q)|\le 2k-2\}\right),
 \qquad
 \tau_k=\min\!\left(\tfrac94+\left\lfloor\tfrac{k-1}{2}\right\rfloor,\
 w_k+\frac{1}{4(w_k-1)}\right).
$$

Ignore the inner maximum when its set is empty. Here $\operatorname{pw}$ denotes pathwidth. The parameter $k$ and all graph sizes in the following statements are fixed as $N$ grows.

**Theorem.** Under the hypotheses of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md), the retained Wick sum can be computed in $O_{H,k,\delta}(N^{\tau_k+\delta})$ arithmetic operations for every fixed $\delta>0$. The same conclusion holds whenever each ordinary component after Wick inversion has cycle rank at most $k$. On dyadic inputs with polylogarithmic bit lengths the circuit size and uniform printing time are $\widetilde O_{H,k,\delta}(N^{\tau_k+\delta})$. In particular

$$
 \tau_k\le 2+\lceil k/2\rceil-3/4,\qquad
 \tau_k\le \frac{3}{2\pi}\arccos(5/6)\,k+o(k)<.280\,k
$$

where the second inequality before the final bound is an asymptotic statement as $k\to\infty$ and the final strict inequality holds for all sufficiently large $k$. The constant multiplying $k$ is approximately $0.27964425$.

**Estimator consequence.** For every architecture of [random wide networks are mechanistic at every order](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md), integer $k\ge1$ and fixed $\delta>0$, an advice-free estimator attains

$$
 a_{N,m}\le C(1+\ln N)^C V_N N^{-k-1}
 \quad\text{for}\quad m\ge C(1+\ln N)^C N^{\tau_k-2+\delta}.
 \tag{1}
$$

At $k=0$ keep the original budget. In particular orders one and two use $N^{1/4+\delta}$ passes up to polylogarithms. For every sufficiently large fixed $k$, the budget exponent in (1) can be taken below $.280k-2$. The extra power $\delta$ is explicit because an arithmetic exponent need not be attained without slack.

### Proof

#### Fast products of fixed shape

For every fixed integer $b\ge1$, multiplying an $N^b$ by $N$ matrix by an $N$ by $N$ matrix costs $O(N^{1+b+1/(4b)+\delta})$ arithmetic operations over $\mathbb Q$. This follows from [The Exponents For Rectangular Matrix Multiplication Are Also Tight](../../resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md), Theorem 1, by permutation of the three slots. For a given $\delta$ a finite rational bilinear formula at a sufficiently large fixed base gives the bound by recursion, as in [batched sampling comes within a vanishing power of every order](../theorems/BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER.md), §Rectangular products. Padding to a power of the base changes dimensions by fixed factors. The linear maps on either side of the recursive products number $O(\log N)$ levels. Clearing a fixed denominator at every level and doing the combinations exactly keeps the bit growth polynomial in the input bit length and $\log N$. The index loops and rational constants are fixed by the shape and $\delta$ and admit a uniform printer. This argument works for transposed products and $b=1$ as well.

#### First bound, using the cycle-rank recursion

Use the ordinary components from Wick inversion. Remove self loops into unary tables and combine all parallel factors pointwise, reversing arguments where required. A leaf elimination costs $O(N^2)$. A degree-two elimination with two distinct neighbours forms

$$
 D(i,j)=\sum_a B(i,a)w(a)C(a,j).
$$

This is one square multiplication after a diagonal rescaling. It costs $O(N^{9/4+\delta})$ by the preceding paragraph. A last isolated vertex gives a scalar sum. The new binary table can be merged into another edge if present. None of these operations increases cycle rank.

When no such elimination remains, a simple connected component has minimum degree at least three and at least four vertices. Hence its rank is at least three. Fix one label at a leaf of a spanning tree, turn its incident factors into unary weights and iterate. Each branch has rank at most the parent's rank minus two because at least three edges and one vertex were removed and the graph stays connected. This is the recursion of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md). There are at most $\lfloor(k-1)/2\rfloor$ successive fixings and $O_H(N^{\lfloor(k-1)/2\rfloor})$ stages in total. The first exponent follows.

#### Second bound, using a cubic graph

Perform the same eliminations without the label fixings. Each remaining simple connected component $L$ has minimum degree at least three. Replace a vertex of degree $a$ by a path of $a-2$ vertices with a total of $a$ free incidences, giving every path vertex degree three after reconnecting the original edges. For $a=3$ this is a single vertex. Each internal path edge carries the equality table and the original unary weight is placed at just one vertex of the path. The numerical state sum stays unchanged. The new graph $Q$ is simple and connected, and

$$
 |V(Q)|=\sum_{x\in V(L)}(\deg_L(x)-2)=2(r(L)-1)\le2k-2 .
$$

All ordinary factors remain unary or binary. Equality tables may be treated as ordinary input matrices.

Take a path decomposition of $Q$ of width $w\le w_k$. Order vertices by first occurrence in a bag, breaking ties arbitrarily. After any prefix, its processed vertices with neighbours still to come form a frontier of size at most $w$. Indeed the bag introducing the next vertex contains them all, by the interval property of each vertex's bags and coverage of its future edge. The bag also contains the next vertex. At the last prefix the frontier is empty. The order can equally be found by exhaustive search over the fixed graph to minimise maximum frontier size.

Maintain the product of all factors supported within the prefix, summed over its labels outside the frontier. The table is indexed by the frontier. Let $W=w_k$, and process a new vertex $x$. If the old frontier has size less than $W$, direct multiplication and summation over at most $W$ arguments costs $O_H(N^W)$. If it has size $W$, at least one of the $W+1$ labels must leave the new frontier.

- If an old vertex $a$ leaves, write $j$ for the other $W-1$ old labels. Compute $\sum_{i_a}T(j,i_a)B(i_a,i_x)$ using one product of shape $(W-1,1,1)$ in exponent notation. Here $B$ is the edge factor with $x$, taken to be one if absent. The other arriving factors depend only on $(j,i_x)$. Multiply them pointwise and sum out any further labels leaving the frontier.
- If only $x$ leaves, pick one old vertex $a$ and put every new factor except $B(i_a,i_x)$ into $D(j,i_x)$, including the unary weight at $x$. Compute $\sum_{i_x} D(j,i_x)B(i_a,i_x)$ by the same shape and multiply the result with $T(j,i_a)$. This handles the case of no previous neighbour by setting missing binary factors equal to one.

The cost per stage is $O_{H,\delta}(N^{W+1/(4(W-1))+\delta})$. Forming the factors and extra reductions fits this exponent. The initial eliminations also fit since $W\ge2$. This proves the second work bound.

The pathwidth assertion used here is [Gaspers, *Path Decompositions of Sparse Graphs via Gaussian Sweeps and Faster Exponential Algorithms*, Theorem 1.1(a)](https://arxiv.org/abs/2611.05146), with a [short proof in §§2 and 5](https://serggasp.github.io/pathwidth-site/papers/sparse-pathwidth-short/sparse-pathwidth-short.pdf). It gives $\operatorname{pw}(Q)\le c_3 |V(Q)|+o(|V(Q)|)$ uniformly for maximum degree at most three, with $c_3=3\arccos(5/6)/(4\pi)$. For every $\xi>0$ all sufficiently large cubic cores therefore have width at most $(c_3+\xi)(2k-2)$ and the remaining finite sizes have bounded width. This proves $w_k\le2c_3k+o(k)$. The older published bound [Fomin and Høie, *Pathwidth of cubic graphs and exact algorithms*](https://doi.org/10.1016/j.ipl.2005.10.012) independently gives $w_k\le k/3+o(k)$ by the same argument.

#### Rounding, printing and the estimator

At the mathematical elimination stages the table entries are fixed compositions of bounded-arity products and sums of polynomial lengths. A fast multiplication computes the exact result on the supplied dyadics. It need not incur a rounding error at each recursive linear combination. On polynomial boxes the slow formulas therefore still give polynomial magnitude and polynomial total amplification bounds for perturbations to supplied entries. A fixed number of graph stages and the cleared-denominator recursion keep worst-case bit lengths polylogarithmic. Routing, indexing, padding and printing incur at most polylogarithmic overhead. If desired, reserve a fraction of $\delta$ inside the fast-product algorithm.

Use this contraction at the final stage of [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion). That proof supplies the conditional approximation, $V_N\gtrsim\rho_N^2$, the public calculations, model completion, exceptional probability $O(N^{-k-3})$, and the clipping and rounding transfer. The replacement computes exactly the same Wick sums, with the same input precision guarantees. For a live square product $t_I=\Omega(N^2)$, so the circuit and printing costs are $\widetilde O(t_I N^{\tau_k-2+\delta})$. Without one, the degree-zero computation alone costs $\widetilde O(t_I)$. Choose any rational exponent strictly between $\tau_k-2$ and $\tau_k-2+\delta$ for the estimator's switch threshold, and a smaller rational slack for its product routines. Integer powering and comparisons with capped products decide the threshold in $\operatorname{poly}(\log N)$ operations. As in the cited proof, use one ordinary inference below threshold and at the finite exceptional widths. This proves (1) with constants allowed to depend on the architecture, $k,\delta$. No advice is used.

The present theorem computes all retained terms exactly in real arithmetic.

<a id="fractional-cover-and-work"></a>

## From fractional matching loss to contraction work

Here $H$ is any fixed undirected multigraph, with degree $d_x$ counting a loop twice. Directions and names do not affect the argument. Write $m=|E(H)|$, $v=|V(H)|$ and
$$
   M(H)=\sum_{xy\in E(H)}
       \left(\frac13+\frac16\mathbf1_{\{d_x,d_y\ge4\}}\right).
                                                                    \tag{1}
$$
The indicator requires **both** endpoints to have degree at least four. The edge weights in this formula are independent of the numerical input tables.

### 1. An explicit contraction potential

The ordinary state sum on $H$ with arbitrary unary and binary tables can be computed with at most $\lfloor M(H)/2\rfloor$ successive label fixings on any branch, using the elimination procedure of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md). Its work is
$$
             O_H\!\left(n^{3+\lfloor M(H)/2\rfloor}\right)
      \quad\text{or}\quad
             O_{H,\eta}\!\left(n^{9/4+\eta+\lfloor M(H)/2\rfloor}\right)
                                                                    \tag{2}
$$
for every fixed $\eta>0$. The second bound uses the square product routine in [faster closed wick contractions](graph-bounds.md#faster-closed-wick-contractions). If the graph is a forest, direct work $O_H(n^2)$ suffices. The same bounds apply after any prior eliminations, with the current value of $M$.

Indeed deletion of a loop, pointwise merger of parallel edge tables, and removal of an isolate or leaf never increase (1). Suppressing a vertex of degree two removes two edges worth at least $2/3$ and inserts at most one edge worth at most $1/2$. Other endpoint degrees do not increase. Here the two neighbours are allowed to coincide, in which case one may temporarily insert a loop. A lone loop on the degree-two vertex costs $1/3$ to delete.

After these simplifications take a simple graph of minimum degree at least three. If there is a vertex $x$ of degree at least four, fix its label and remove $x$. Each incident edge to another high-degree vertex saves $1/2$ in (1). Each edge to a cubic vertex saves $1/3$ and makes that neighbour degree two. Suppress all these latter neighbours before merging parallel edges or removing loops elsewhere. This is possible even when the neighbours are adjacent, since each suppression preserving formal loops and parallel edges leaves all other degrees unchanged. A degree-two vertex that has become a lone loop is handled as just described. Each of the indicated neighbours now saves at least another $1/6$. Thus the total drop is at least $d_x/2\ge2$.

If every degree is three, fix any label. Each incident edge saves $1/3$, and each of the three resulting degree-two neighbours saves at least $1/3$, because inserted edges have endpoints of degree at most three. The drop again is at least two. Disconnected components may be computed separately or the same steps may proceed on their union. This proves the fixing bound and (2), since the other operations take quadratic work or one matrix product each, in finitely many stages per branch. The dyadic stability and uniform printing arguments there apply unchanged.

### 2. The fractional matching lower bound for the exponent

Suppose first that $H$ has minimum degree at least three. Mark some edges as ordinary and the rest as altered, requiring loops to be altered. Let $T$ be any subset of vertices incident only to ordinary edges. Put $c_x=2$ at $x\in T$ and $c_x=1$ elsewhere. Define
$$
   \mu=\max\left\{\sum_{a\ \rm ordinary}z_a:
       0\le z_a\le1,\quad
       \sum_{a\ \rm ordinary,\ a\ni x}z_a\le c_x\right\}.
$$
Then
$$
                      m-v-|T|+\mu\ \ge\ M(H).                      \tag{3}
$$
Indeed set $\alpha_x=c_x/d_x$ and use
$$
                    z_{xy}=\min(\alpha_x,\alpha_y)
                         \quad\text{on ordinary edges}.
$$
The choice is feasible by incidence counting. Distribute $v+|T|=\sum_x c_x$ over incidences. An ordinary edge contributes $1-\max(\alpha_x,\alpha_y)$ to the resulting lower bound. An altered edge contributes $1-1/d_x-1/d_y$ since its endpoints lie outside $T$. This includes loops counting both incidences. Either contribution is at least $1-2/\min(d_x,d_y)$, at least the corresponding summand of (1). This proves (3) directly, without solving the fractional matching linear program.

In particular if the available root-norm exponent for a term is
$$
               D=p+m-v-L,\qquad L=|T|-\mu,\qquad p\ge1,
$$
then either $D\ge k+1$ or $M(H)<k$. In the latter case $k\ge1$ and $\lfloor M(H)/2\rfloor\le\lfloor(k-1)/2\rfloor$, so (2) gives the usual $n^{2+\lceil k/2\rceil}$ work and the improved power with $3$ replaced by $9/4+\eta$. No rounding of the loss exponent or parity restriction on the fractional optimizer is needed. One spare power of $\epsilon=n^{-1/2}$ in $p$ is used in this implication.

### 3. Variants with unary factors

For compressed paths it is useful to allow arbitrary nonnegative integer **port counts** $a_x$. These count additional factors with ordinary $\ell^2$ norm bounded up to logarithms on their own vertex. This normalization corresponds to paying one $\epsilon$ for an ordinary bounded unary factor. Let $m$ count the nonloop edges of a remaining graph $H$; remove loops for this variant. Suppose each vertex either has $d_x+a_x\ge3$ or has $d_x+a_x=2$ with $a_x\ge1$. Thus every vertex of degree two has a port. Use capacities $c_x=(2-a_x)_+$ and let $\mu$ refer to all edges of $H$. Then
$$
                   m-\sum_x c_x+\mu\ \ge\ M(H_*)                   \tag{4}
$$
where $H_*$ deletes all edges incident to a degree-one vertex of $H$. This suffices because those original leaf edges can be removed by quadratic work.

For $d_x>0$ use the same $\alpha_x=c_x/d_x$ and the same feasible minimum assignment. Isolates have $c_x=0$. At degree one $\alpha_x\le1$, at degree two $\alpha_x\le1/2$, and elsewhere $\alpha_x\le2/d_x$. Each edge contributes $1-\max(\alpha_x,\alpha_y)\ge0$. Except on original leaf edges this is at least $1/3$ and at least $1/2$ if both degrees are at least four. The degrees after deleting leaf edges only decrease. This proves (4).

A loop whose unary contribution has bounded $\ell^1$ norm can be replaced by two ports, by factoring into two square roots of its magnitude and including its phase in one of them. A loop carrying a centered Gaussian observation with covariance operator norm at most $\widetilde O(\epsilon^2)$ can be treated differently in a norm proof. Its one $\epsilon$ and the activation of its label give up to two powers in the capacity accounting, capped by the available capacity. More explicitly, let $q_x$ be the count of these loops and $a_x$ the remaining port count, with $d_x$ now nonloop degree. Summing the Gaussian coefficient square norm gives baseline exponent
$$
      m+\sum_x q_x-\sum_x(2-a_x-\mathbf1_{\{q_x>0\}})_+
                            +\mu',
$$
with the displayed positive parts as capacities for ordinary nonloop edges, ignoring any other Gaussian edges for the moment. This is at least $m-\sum_x(2-a_x-2q_x)_++\mu$ with capacities $(2-a_x-2q_x)_+$ by monotonicity of the matching value and the trivial difference bound per vertex. One may therefore replace such loops by two ports each for this lower bound as well.

Finally a subset of nonloop edges may be assigned to centered Gaussian slots instead of deterministic kernels. Each such edge retains its $\epsilon$, and every newly activated endpoint gives one unit of capacity reduction if its capacity is positive. The matching variable on that edge is removed. These changes cannot decrease $m-\sum c+\mu$. To verify this for a whole subset at once, take a previously optimal matching. At an endpoint where the removed matching mass is $u$ and capacity is reduced by one, further incident matching mass of at most $(1-u)_+$ needs to be discarded. The initial removal costs $u/2$ per endpoint. With $0\le u\le2$ we have
$$
                         u/2+(1-u)_+\le1 .
$$
An endpoint of capacity zero has $u=0$ and needs no action. Jointly deleting the required further masses is possible by arbitrary greedy decreases of incident weights. Earlier decreases only help later vertices. This proves the asserted monotonicity. When loops and nonloop Gaussian slots overlap, start from the baseline where every loop has been replaced by two ports. Apply the last argument to nonloop Gaussian slots, giving zero capacity throughout at every vertex with $q_x>0$. In the actual estimate its capacity is $(2-a_x-1)_+$ regardless of any further activation by nonloop Gaussian edges. Increasing from zero to this capacity cannot decrease the matching value, and $q_x$ pays the entire capacity increase. This proves the simultaneous bound.

<a id="pathwidth-after-concentrated-observations"></a>

## Pathwidth after concentrated observations

We sharpen the work bound of [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) using a degree-sensitive pathwidth inequality and the same fractional graph bound. The additional trick is to use direct elimination for high degrees **before** applying that inequality.

For a simple graph with minimum degree at least three, let
$$
   M(H)=\sum_{xy\in E(H)}\left(\tfrac13+\tfrac16
                \mathbf1_{\{\deg x,\deg y\ge4\}}\right).
$$
Also use this formula on multigraphs as in [fractional cover and work](graph-bounds.md#fractional-cover-and-work). Let $w_j$ be the maximum of $2$ and the pathwidth of any simple graph of minimum degree at least three, maximum degree at most five and $M(H)<j$, where $j\ge1$ is an integer. The maximum over graphs can be omitted if there are none. Then
$$
                        w_j\le 0.36022\, j+o(j).                   \tag{1}
$$
Indeed by [Gaspers, *Path Decompositions of Sparse Graphs via Gaussian Sweeps and Faster Exponential Algorithms*, Theorem 9.2, sequence P, Table 4 and Corollary 9.5](https://arxiv.org/pdf/2611.05146), the width is at most
$$
               .1402 n_3+.2575 n_4+.3667 n_5+o(|V|),
$$
where $n_i$ counts vertices of degree $i$ and the remainder is uniform. Distribute each vertex coefficient equally among its incident edges. At an edge touching a cubic vertex the sum is at most $.1402/3+.3667/5=.36022/3$. Else it is at most $2(.3667/5)<.36022/2$. This proves (1), since $|V|\le 2M(H)<2j$ and the graphs of any bounded size contribute at most a constant independent of $j$. In particular the proof only needs the upper enclosures of the three coefficients. The maximum is over a finite family even without the degree-five restriction.

For $k\ge1$ set
$$
  \theta_k=\min\left\{
     \tfrac94+\left\lfloor\tfrac{k-1}2\right\rfloor,\
     \max_{0\le l\le\lfloor(k-1)/3\rfloor}
      \left(l+w_{k-3l}+\frac1{4(w_{k-3l}-1)}\right)
              \right\}.                                          \tag{2}
$$
In particular
$$
           \theta_k\le .36022\,k+o(k),\qquad
           \theta_1=\theta_2=\tfrac94 .
$$
For the first inequality, use (1) in (2) and $1<3(.36022)$, treating bounded final indices as in the proof of (1). The fixed small values follow from the first bound and $w\ge2$.

**Proposition.** In [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) with $h\ge1$, every prescribed $k\ge1$ and fixed $\delta>0$, the arithmetic and uniform circuit and printing bounds in (5) there can be taken to be $\widetilde O_{k,\delta}(n^{\theta_k+\delta})$. Its deterministic version [deterministic hidden shift](contractions.md#deterministic-hidden-shift) has the same bound.

**Proof.** Take exactly the approximation in §6 of the cited contraction theorem, including its modified ordinary words and its rule dropping $M(H_*)\ge k$. Compute every remaining modified word and pilot product by square multiplication with power $9/4+\delta$. This uses the upper bound over the rationals from [the rectangular exponent theorem](../../resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md), Theorem 1 and §4.1. Membership in that proof's arithmetic model is explained also in [Precision and cancellation details](contractions.md#precision-details).

After deleting the prescribed leaf edges by ordinary elimination, use the reductions in §1 of [fractional cover and work](graph-bounds.md#fractional-cover-and-work) to a simple graph of minimum degree three or the empty graph. These do not increase $M$. If a vertex has degree $d\ge6$, fix its label and eliminate that vertex. Each incident edge to a vertex of degree at least four pays $1/2$ in $M$. Each incident edge to a cubic vertex pays $1/3$ and the suppression of the degree-two neighbor frees at least another $1/6$. Suppress these neighbors first, leaving formal loops and parallel edges during the suppression. This keeps the degrees at the other neighbors unchanged until they too are suppressed. A vertex left with only a loop frees $1/3$ when it is removed. Thus the drop is at least $d/2\ge3$. Repeat. After $l$ such fixings the value is strictly below $k-3l$, so $l\le\lfloor(k-1)/3\rfloor$. The width of any final simple graph is at most $w_{k-3l}$.

Use the frontier order and rectangular products of [faster closed wick contractions](graph-bounds.md#faster-closed-wick-contractions) on that graph, without cubic expansion. To check the power, with a frontier bound $w$ a direct step with fewer than $w$ active labels costs $O(n^w)$. At a full frontier, if an old vertex leaves, sum its label against the one new edge table involving it, using one matrix product of exponent shape $(w-1,1,1)$. Then multiply in the other new factors, summing any further departing labels. If only the new vertex leaves, form the product of its unary and all new edge factors except one on the other $w-1$ labels and use the same shape against that edge. Missing factors may be one. This yields power $w+1/(4(w-1))+\delta$ including all table formation. The chosen ordering can be fixed by exhaustive search at the fixed graph size. The uniform and bit costs follow as in the two contraction proofs. In particular every multiplication can use exact rational arithmetic on the supplied dyadic inputs, clearing denominators at bounded bit cost per recursion level, and numerical stability is deduced from the original contraction with polynomially many terms. The alternative using only the original elimination gives the first power of (2), and the smaller can be chosen by the fixed schedule. $\square$

<a id="open-wick-interface"></a>

## An exact and filtered interface for partially contracted Gaussian diagrams

### Norm convention and permitted operations

Work at $N$ with independent real standard Gaussian tables, each with a name and a fixed arity (two in matrix applications). Distinct entries, including opposite orientations off the diagonal, are independent. Reuse the entry for a repeated name and identical ordered indices. A state has an ordered list of external labels in $[N]$ and is a tensor of polynomials in these entries. Use the norm
$$
       \|F\|^2=\mathbb E\sum_I |F_I|^2 .
$$
Normalized external counting measures can instead be absorbed in the scalar. All degrees, graph sizes and list lengths here are fixed as $N$ varies. We begin without site weights, so states are invariant under simultaneous relabelling of all sites. The norm bound for joins does not require this symmetry.

States can be linearly combined, multiplied, their specified external labels identified and any subset of labels summed out. Tables can be shared, renamed to independent copies, integrated out, or noise-attenuated. The choice of random variables that remain available is part of the interface. A context has one hole and a specified list of other tensors. It is linear in the hole. Nonlinear circuits with finitely many uses can be unfolded and telescoped.

### Exact states

A key is a finite set of vertices, a map of the ordered boundary positions to vertices and a multiset of directed named edges with their ordered endpoints. Every vertex occurs in the boundary or in some edge. Quotient keys by bijections preserving boundary and the full multiset. For each injective labelling of the vertices the boundary gives a tensor entry $I$ and the edges give a multiplicity array $\alpha$ of Gaussian variables. Include the term
$$
                 {\bf e}_I H_\alpha,\qquad
      H_\alpha=\prod_u {\rm He}_{\alpha_u}(G_u),
$$
once per **distinct** pair $(I,\alpha)$, with probabilists' Hermites. Denote their sum by $D_K$. Let $v_K$ count vertices, $a_K$ count vertex automorphisms, and $m_K!=\prod_u\alpha_u!$. Permutations of identical edges do not enter $a_K$. Write $(N)_v=N(N-1)\cdots(N-v+1)$.

**Local theorem 1 (orthogonal basis).** At width at least the largest vertex count, the keys of a given boundary and degree bound give an orthogonal basis of the relabelling-invariant states. For $F=\sum_K f_K D_K$,
$$
       \|F\|^2=\sum_K \frac{(N)_{v_K}\,m_K!}{a_K}|f_K|^2.       \tag{1}
$$
The permitted operations have combinatorial structure constants polynomial in $N$ over the rationals, with separate scalars for noise and normalization. For Laurent-polynomial $f_K(\varepsilon)$, $\varepsilon=N^{-1/2}$, the exact decay exponent of squared norm is
$$
       d(F)=\min_{K:f_K\ne0}\big(\operatorname{ord}_0 f_K-v_K\big).
                                                                    \tag{2}
$$
In particular $\|F\|^2=\Theta(N^{-d(F)})$ for nonzero $F$. Use $+\infty$ for zero. The same formula holds for asymptotic expansions with nonzero leading constants.

**Proof.** Product Hermites are orthogonal, with squared norms $\alpha!$, by the generating function $\exp(tG-t^2/2)$. Relabelling permutes the pairs $(I,\alpha)$. Their orbits are the keys, since every used site occurs in the pair and a bijection of used sites extends to a permutation. Each pair on a given orbit has $a_K$ representations by injections. This proves the basis claim and (1). The leading coefficient of every nonzero term of (1) is positive, proving (2).

Here are explicit rules for the second assertion. Unrestricted labels first split into exact equality patterns. An injective sum over all representations of a key is $a_K D_K$. To multiply two such sums, enumerate partial bijections between their vertex sets giving the exact cross coincidences and enforce the required equalities of boundary positions. All remaining vertices are distinct. On matched Gaussian entries use
$$
  {\rm He}_p(x){\rm He}_q(x)
     =\sum_{j=0}^{\min(p,q)}\binom pj\binom qj j!\,{\rm He}_{p+q-2j}(x).
$$
This follows by multiplying two generating functions. Equivalently, pair any matching of occurrences across the two Wick blocks of identical name and ordered ends. Removing a boundary position or a paired occurrence can leave a vertex unused. For $r$ surviving and $s$ unused vertices the extension count of any surviving injection is $(N-r)_s$. Divide by the input automorphism factors, multiply by the output factor, and collect identical keys. The same rules without one input handle traces and identification. Integration keeps exactly those terms with no occurrences of the integrated names. Noise multiplies by the correlation to the degree in the attenuated variables. Each rule is an identity of tensors, so any legal order gives the same result. $\square$

**Minimality for exact tests.** Suppose an interface predicts the integrated closed value against every other invariant polynomial tensor of the same boundary and degree bound, joining and summing all labels and sharing all random entries. These tests separate states by taking $D_K$ as context in (1). Hence every sufficient encoding distinguishes the entire orbit coefficient vector. A linear encoding over the field of rational functions in $\varepsilon$ has dimension at least the number of keys, since the diagonal Gram matrix is nonsingular. This assertion concerns exact tests with all the indicated contexts allowed. It suffices to test closed squared errors for sums and differences by polarization.

It is essential to collect coefficients of the same key before using (2). This includes cancellations between ordinary presentations or pairings. A closed diagram can have an empty edge set with a nonzero scalar.

### Safe truncation under continuation

**Local theorem 2 (joining states).** Join $A_{I,S,T}$ and $B_{J,S,T}$ by keeping $S$ and summing $T$, with different remaining labels $I,J$. For degrees at most $d_A,d_B$,
$$
  \left\|\left(\sum_T A_{I,S,T}B_{J,S,T}\right)_{I,J,S}\right\|
    \le C_{d_A,d_B}\|A\|\|B\|.                                      \tag{3}
$$
This includes shared and independent randomness. Identifying two positions of a single tensor and retaining one is contractive. Forgetting $j$ free labels by summation on a single tensor costs at most $N^{j/2}$. Conditional integration and Gaussian noise with correlations of modulus at most one are contractions. Thus for a hole with remaining tensors of squared-norm exponents at least $d_i$, scalar multipliers of total $\varepsilon$-order at least $h$, and at most $j$ forgotten labels outside the bilinear contractions in (3), an omitted state of exponent $d$ incurs final squared error
$$
                   O\big(N^{-d-\sum_i d_i-h+j}\big).                 \tag{4}
$$
Here the other tensors and scalar multipliers are counted with multiplicity in a fixed multilinear expression. Polylogarithms in the assumptions propagate through the bound. The exponent $d$ for one fully contracted context of norm at most one is sharp, even when that context must have an invariant diagram description. With Laurent coefficients and large widths, a fixed positive constant times $\varepsilon^{-d}F$ may be used as context for a real $F$, giving integrated scalar of order $N^{-d/2}$. A matching context can also use a single minimizing key.

**Proof.** For fixed Gaussian values apply Cauchy–Schwarz in $T$, sum over $I,J$ and use $\sum_S a_S b_S\le(\sum_S a_S)(\sum_S b_S)$ for the resulting nonnegative squared norms. In expectation apply Cauchy–Schwarz to the random squared norms. For scalar Gaussian polynomials of degree at most $d$, $\mathbb E p^4\le C_d(\mathbb E p^2)^2$ with no dimension factor. This follows from the four-block Wick formula since each fixed complete contraction without internal pairs is bounded by the product of the coefficient tensor norms. Contract all wires between each chosen pair of blocks before merging the two and use the Frobenius norm bound for matrix multiplication. Sum the bounded number of degrees and patterns. The same fourth moment estimate for a tensor norm follows by Cauchy–Schwarz on each pair of squared components. This proves (3). Diagonals restrict the sum of squares, single-tensor summation uses Cauchy–Schwarz and the other contractions follow from Jensen. Their iteration gives (4), using the triangle inequality for boundedly many branches. The context in the assertion gives the lower bound by (1)–(2). $\square$

A normalized interface therefore admits a local filtration, with a continuation budget if subsequent operations can amplify errors. Dropping terms solely because their Gaussian degree is large fails even for a unit-norm Hermite polynomial glued to itself. Same-degree cancellation can only be used after the corresponding pieces have been combined.

### With site data and computational work

For unrestricted or injective sums with deterministic unary weights the same joins use products of weights on identified sites. The resulting equality-pattern coefficients can be stored as finite lists of separable tensors on surviving labels. A weighted forgotten label is summed explicitly. For exact distinctness against other labels, use inclusion-exclusion on coincidences, making some sums unary factors of surviving labels. In the injective basis the coefficient of a pair $(I,\alpha)$ is the sum over its finitely many representations with their weights. Formula (1) then uses the sum of the squared **actual** coefficients times $\alpha!$ over these pairs. These norms can be computed without enumerating $N^v$ assignments by expanding the square and applying finite partition inclusion-exclusion to products of unary weights. With a bounded number of such terms and fixed keys this takes $O(N)$ arithmetic operations given the weight tables. This is an error test conditional on public data. It does not bound the time for obtaining those tables or evaluating the state on a specific Gaussian array.

For a closed graph with $e$ edges and no isolates, one unrestricted term
$$
 \varepsilon^{e+h}\sum_{\lambda:V\to[N]}\prod_{x\in V}w_x(\lambda(x))
    :\!\prod_{a\in E}G^{(m_a)}_{\lambda(s_a),\lambda(t_a)}\!:
$$
satisfies
$$
      \|\mathrm{term}\|^2\le e!\, N^{-e-h}\prod_x\sum_i|w_x(i)|^2.    \tag{5}
$$
Indeed for any of the at most $e!$ pairings between copies of the Wick block, a given labeling of the first determines every label of the second if compatible, and conversely. Apply Cauchy–Schwarz. With polylogarithmically bounded weights this gives loss $e-v+h$. Each weight whose squared sum is polylogarithmic in place of order $N$ can pay one more unit. This includes the marks in [Local reference directions](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md#local-reference-directions).

If $h\ge\max(1,\ell)$, where $\ell$ counts degree-one vertices, the excess incidence sum is
$$
 b=\sum_x(\deg x-2)_+=2(e-v)+\ell\le 2(e-v+h)-1 .
$$
When ordinary products are required, Wick inversion identifies paired ends and removes their incidences. At an elementary step two distinct degrees $a,b'$ become $a+b'-2$ or a single degree drops by two. Thus the excess cannot increase. For loss at most $k$ there is no positive degree at $k=0$. Otherwise each surviving component has cycle rank at most $k$. The leaf and degree-two eliminations and spanning-tree branching of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md) cost $O(N^{2+\lceil k/2\rceil})$ for $k\ge1$. Retain this unrestricted presentation for work. If presented injectively, first invert distinctness to unrestricted terms, including coarser partitions. A coarsening with $r$ identifications increases the loss in (5) with the bounded-weight convention by $r$ and cannot increase the leaf count. Hence one can discard it beyond the threshold with (5) and use the same contraction theorem on what remains. The resulting approximate inversion is justified also before a permitted continuation by (4). Work depends on the presentation and cancellations. Equation (2) alone cannot give this implication without the leaf and positivity conditions or another structural bound.

### Width powers

Let $\Phi_r$ on the Laurent coefficient ring fix the integers and send $\varepsilon$ to $\varepsilon^r$. It is a Frobenius lift for prime $r$. For a diagram presented with unrestricted sums, every equality, identification and Gaussian pairing on $[N^r]=[N]^r$ holds in **all coordinates for the same choice of the diagram and the pairing**. Every term with $c$ free labels and scalar $\varepsilon^j$ contributes $(\varepsilon^j N^c)^r$ at this width. For ordinary product tables the sums themselves factor coordinatewise. An iid Gaussian on the product set does not have the product law, already by the fourth moment $3$ versus $3^r$ for an entry. For a Wick product the sum of partial matchings from inversion uses the same pattern in every coordinate, with its combinatorial sign retained once. For arbitrary integer linear combinations, multiplicities and signs are retained once as well. The contraction rules above are polynomial, hence width substitution on all coefficients and all structure constants commutes with diagram composition. Distinctness costs special care. A label tuple unequal to another need only differ in one coordinate. Thus $(N^r)_v$ replaces $(N)_v$, not $(N)_v^r$.

For $Z=N^{-3}\operatorname{tr}((GG^\top)^2)$ the edges have entries $(i,a),(j,a),(j,b),(i,b)$. Pairing positions $12,34$ forces just $i=j$, pairing $14,23$ forces just $a=b$, and pairing $13,24$ forces both. Hence $\mathbb E Z=2+N^{-1}$. The single large-width answer is $2+N^{-r}$, whereas independent replicas give $(2+N^{-1})^r$. For $r>1$ there are $r2^{r-1}$ choices at order $N^{-1}$ in the latter, one crossing pairing and arbitrary choices of the two others at every remaining coordinate. The constant terms differ already. For prime $r$ the expressions agree modulo $r$ in the formal Laurent ring by the binomial identity. Neither this congruence nor identification of the degrees excludes the mixed choices at real precision.

The failure under independent replication occurs at summing alternatives and then replicating the sum. At a cut one must retain the matching of still-available Gaussian occurrences, with named entries and boundary identifications, or an equivalent linear combination of keys. Once the complete scalar polynomial is available, substitution suffices without retaining histories producing the same state. For a second moment form the join of two copies sharing the requested names and integrate, using precisely the same rule. The signs in a centered difference do not get independently raised to powers. An operation involving a real training coefficient, normalization by a data-dependent Gram matrix, a threshold, or a site-specific table needs its own rule for changing numerical data as the width changes. An integral lift on the abstract coefficients specifies none of those. Erasing all prime-indexed maps leaves (1)–(5), the composition and the cost proof intact.

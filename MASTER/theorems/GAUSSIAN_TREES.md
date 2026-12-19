# STATEMENT

**Lemma 62.** Take a finite regular rooted tree of height $h$ with one root at depth zero. The branching factor may depend on the depth. Fix $\epsilon>0$. There is a finite rectangular table of independent standard normal inputs, with $Q$ rows, and additional independent public random bits. For every leaf $a$, a deterministic algorithm given the public bits queries **one entry of each row**, in an order fixed by $a$, possibly different orders for different leaves. Column choices can depend on earlier answers. Write $I_a(r)$ for the column in row $r$ and $U_{a,r}$ for the observed normal variable. Choose signs $m_{d,r}$ common to all leaves as below. For $0\le d\le h$ define
$$
 H_{a,d}=Q^{-1/2}\sum_r m_{d,r}U_{a,r}.
$$

* There is a joint coupling with independent standard normals $(G_v)$ at the nodes of the tree such that $\mathbb E(H_{a,d}-G_{a|d})^2\le\epsilon$ for every $a,d$. Here $a|d$ is the depth-$d$ ancestor of $a$.
* For any fixed set $J$ of leaves not visiting $a|d$, one has
$$
 \mathbb E\left(
 Q^{-1/2}\sum_{r:\,I_a(r)\in\{I_z(r):z\in J\}}
 m_{d,r}U_{a,r}
 \right)^2\le\epsilon.
 \tag{1}
$$

The same conclusions hold with independent **fair signs** as the table entries, possibly increasing $Q$. Both versions allow a power of four $Q$, deterministic masks $m_{d,r}$ and finitely many public random bits. In the Gaussian version all address decisions are locally constant outside a set of Gaussian probability zero. The coupling does not require independence of $G_v$ from the table or public bits.

# PROOF

## Two orders with an almost common sum

First build two algorithms with $l$ rows whose unweighted normalized sums have arbitrarily small mean squared difference, and whose mean fraction of common probes is arbitrarily small. Work with Gaussian cells. Let $w,D$ be large powers of two and $L=wD$. At each time use an independent public uniform shift $u$ in $\{0,\ldots,w-1\}$. Partition the integers into intervals
$$
 [a,b)\cap\mathbb Z,\qquad a=u+jw,\quad b=a+w,
$$
using the same standard normal $X$ in intervals with $j$ equal modulo $D$. Rows are independent. Put $V$ equal to the nearest integer to $AX$ for an integer $A\ge1$.

The forward procedure starts at zero. An integer position $x$ in the interval moves to $F(x)=\operatorname{clip}_{[a,b-1]}(x+V)$. The backward procedure starts at the last row from a uniform half-integer residue modulo $L$, from the public bits. At a cut $y$ strictly between $a-1/2$ and $b-1/2$ use the same interval's cell and move to
$$
 F^*(y)=\operatorname{clip}_{[a-1/2,b-1/2]}(y-V).
$$
A cut on a boundary stays there and reads the cell to its left. These are always single queries. The maps satisfy $F(x)>y$ iff $x>F^*(y)$, including at boundaries, by checking the last integer sent to a value below $y$. They commute with translation by $L$. Hence the difference between the forward and backward lifted locations stays in one interval between consecutive multiples of $L$, by applying the equivalence also to every translate of $y$. The two total displacements, with reverse displacements negated, differ by less than $L$.

For either procedure the raw observations are independent standard normals by row independence. At every step the difference between the actual signed displacement divided by $A$ and the observed normal has conditional mean zero given preceding steps. The random shift makes relative position uniform. Reflection of that position and negation of $X$ reverse both increments, including on boundary cuts. Its mean square tends to zero by taking $A$ large and then $w$ large. Indeed the rounding error is at most $1/(2A)$, and for fixed $V$ the probability of clipping or staying at a boundary is at most $(2|V|+2)/w$, with the error in the scaled displacement bounded by $|V|/A$. Dominated convergence applies. Orthogonality of the step errors gives the same bound on the normalized sum error. The remaining displacement discrepancy is at most $L/(A\sqrt l)$, made small by taking $l$ large last.

At a row the two locations use disjoint other rows and independent starts. The backward location is uniform modulo $L$ by translation invariance of the random maps, including the initial uniform cut. Given the current shift and forward location, the backward procedure therefore reads the forward cell with probability $1/D$. Taking $D$ large gives the desired overlap. All tests use finitely many public bits and are locally constant at almost every Gaussian input.

## Many orders

For any fixed number $k$ we can likewise have $k$ procedures with arbitrary small pairwise disagreement of their unweighted normalized sums in mean square and arbitrary small mean fractions of pairwise overlap. Start with one procedure. To double a fixed collection, replace **each cell** of its table by an independent two-procedure device as above. Use the same lengths for every cell. The rows of the replacement table are pairs of old row and device row, with independent column banks for different old cells. The procedure indexed by an old index and a bit runs the old procedure with each requested value supplied by the chosen order in the corresponding device. It reads each replacement row exactly once. Its normalized sum equals the old procedure's sum on these supplied values.

For each bit the entire supplied table is exactly independent normal, since each device returns a normalized sum of independent standard normals. As the device discrepancy goes to zero the two tables differ by a quantity tending to zero in probability in every cell. For a fixed old procedure their reports then differ by a quantity tending to zero in probability, by almost sure continuity. The fourth moments are three, so the difference tends to zero in mean square as well. This proves the agreement claim by the triangle inequality and induction. For equal bits the overlap is at most the old overlap fraction. For opposite bits bound it by the sum of both-order intersection sizes over *all* old cells divided by the new row count. The old table is fixed when the devices are chosen, so this can be made arbitrarily small. Taking enough doublings and discarding indices gives any $k$.

## One common coordinate and private coordinates

For fixed $k$ construct $k$ procedures on $l$ rows with two reports per procedure.
$$
 C_i=l^{-1/2}\sum_s U_{i,s},\qquad
 P_i=l^{-1/2}\sum_s M_s U_{i,s}.
$$
Use independent fair signs $M_s$ shared across procedures, unused in their address choices. Jointly, the reports can be made arbitrarily close in mean square by coupling to
$$
 (C_i,P_i)_{i=1}^k\simeq (G,G_i)_{i=1}^k
$$
for $k+1$ independent standard normals. Also the part of any $P_i$ on rows that share a cell with any prescribed subset of the other procedures has arbitrarily small second moment.

Indeed use the many orders with discrepancy and overlap tending to zero. For each fixed device take independent replications in disjoint rows and combine by normalized summation. In one device all the reports have variance one. The $C_i$ have pairwise covariance tending to one. All mixed covariances between $C$ and $P$ vanish by the masks. The covariance between distinct $P_i,P_j$ is the expected fraction of shared probes. To see this, average the masks, then condition at each row on all other rows and public bits used for addressing. Both column choices are independent of that row's values, even when the two procedures read it at different times. The product has conditional expectation equal to the indicator of agreement of columns. The same calculation for a partial sum of $P_i$ gives a second moment bounded by the sum of the pairwise mean overlap fractions with the given other procedures.

The multivariate central limit theorem on independent replications gives the desired joint Gaussian limit, first for each fixed device's covariance and then as the covariances converge. Each marginal is standard normal, so convergence in law can be realized by couplings with mean squared discrepancy tending to zero. For instance partition a large bounded cube into small cubes whose boundaries have zero limiting mass, match probabilities within each cube, and bound the unmatched contribution by Cauchy–Schwarz using the bounded fourth moments. Replications preserve the partial sum bounds. This proves the claims, including those for every subset since $k$ is fixed.

## Tree induction

For the single root read one normal. For a taller tree, fix independent copies of the construction for each child subtree with common row count $q$ and common column count. First make the masks deterministic and common to all the child copies.

Run independent replications of a device as in the preceding section, using every one of its finitely many mask settings equally often, in a predetermined order. The joint central limit theorem applies to independent copies of the whole set of replications with a complete list of settings. Each fixed mask setting has centered reports, as a procedure sees independent normal values in a fixed row order. The covariance of a normalized sum over the complete list is the same as under the random masks. For the partial sums at a fixed mask setting the mean is also zero because at a given row all the address choices are independent of that row, so the summand has zero mean. Consequently the partial sum second moments for a complete list are again the averages for random masks. This gives deterministic masks, and we use this version throughout the induction. In particular the child copies have the same deterministic masks and independent tables and addressing coins.

For each old row $r$ make one independent common-coordinate device. Its indices $i$ are pairs of child and old column. All these devices use the same number $l$ of rows and the same deterministic mask $M_s$. Their private reports $P_{r,i}$ stand in for the old normal cells. For leaf $a$ run its child procedure using these reports, simulating each old row with the device procedure for the requested index $i$. The physical rows are $(r,s)$ and the order is fixed by $a$. The new root report uses the unweighted sum, equal to
$$
 q^{-1/2}\sum_r C_{r,i(r)}.
$$
A report at depth $d\ge1$ uses mask $m_{d-1,r}^{\rm old}M_s$ on row $(r,s)$, and is exactly the old signed sum on the private reports.

Couple all device reports to independent normals $G_r$ and $G_{r,i}$ as above. The root report approaches $q^{-1/2}\sum_r G_r$ in mean square since there are finitely many rows and indices. The child procedures on $P_{r,i}$ approach those on $G_{r,i}$, with probability of any change of address tending to zero. Indeed take the device errors to zero with all old procedures fixed. The old procedures are locally constant in their address decisions almost surely. All signed sums, including those restricted to specified intersections, have uniformly bounded fourth moments in this limit. At the old level one can bound by a fixed finite sum of absolute private reports, each marginally standard normal. This proves the convergence in mean square and gives the required coupling by using the child couplings on the independent ideal tables. The root Gaussian is independent of those tables and the old addressing bits.

For (1), the root case has an empty set $J$. At a lower level first take rows $r$ where some earlier leaf in $J$ selected exactly the same pair of child and column. Such a leaf used exactly the same procedure in the new device, so the shared contribution from this row is the whole private report with its old coefficient. The sum of these contributions approaches the old intersection sum for the leaves of $J$ in the same child tree. It is small by induction. On every other row, sharing with earlier leaves can involve only intersections between different procedures in the device. The private partial sum bound applies. Even for data-dependent indices and subsets one can sum the second moment bounds over the finitely many possibilities at each fixed old row. These errors tend to zero. Taking the old tolerance sufficiently small and then the new device tolerance sufficiently small proves (1). All operations retain local constancy of address choices almost surely, since the complete private table is made of independent rows and its marginal cell values need not be jointly absolutely continuous within a row. To detail this point, the decisions in the construction are made by rounding individual normal reports in the two-order devices, or by applying such tests to sums of earlier selected cells. Each fixed procedure sees an independent standard normal for each row it requests, including each supplied private value conditional on preceding rows. Thus every rounded scalar test has a continuous normal law and hits its boundary with probability zero. A finite union over the procedures suffices.

## Conversion to bits

Replace each final independent normal cell by a normalized sum of $n$ independent fair signs and read all $n$ whenever the cell is queried, with the old mask repeated in each of those rows. These are again single queries per physical row, in fixed order for each leaf. The whole finite table converges in law to the old one. Under a coupling giving convergence in probability the choices of cells agree with probability tending to one, and all the relevant sums converge in mean square by bounded fourth moments. Take all two-order row counts, repetition counts and the final $n$ to be powers of four, starting with at least four rows for a two-order device. The complete mask list then also has length a power of four. Take the old tolerance smaller than the desired one before this replacement. At this final fixed size all decisions on the finite domain can be written as finite Boolean functions.

# STATEMENT

**Lemma 63.** Fix a sufficiently large power of four $B$. With $L_d=B^{8d}$, $1\le d\le B$, the following construction converts estimates at many budgets into a reduction in variance. All constants are absolute unless indicated.

At fixed external parameter $w$ consider a dyadic signed observation $Y$ with $q$ private bits and
$$
 \mathbb EY=p,\qquad \operatorname{Var}Y=v,\qquad
 \mathbb E(Y-p)^4\le 10 v^2.
 \tag{1}
$$
The external input may include extra fixed data that do not affect $Y$. Work conditionally on all these data until the cost discussion. A dummy private bit may be added.

There is a finite table experiment depending on $B$ and a power of four $Q=Q(B)$. For any sufficiently large power of two $F$, it gives an auxiliary bit whose mean $g_*$ given its model lies in $[1/4,3/4]$. The model contains the external data and auxiliary uniform bits. At fixed external data each of the $2B-1$ steps of one sample uses at most $2Q$ evaluations of $Y$. Its circuit cost is given in (9).

For each $d$ take a nonempty finite list of estimators $A_{d,j}$ of $g_*$ with output in $[0,1]$, and let $b_{d,j}(w)$ be their mean squared errors at the fixed external data, averaging over all the auxiliary model randomness and their own coins. Clipping to $[0,1]$ is always allowed. Define
$$
 b(w)=\frac1B\sum_{d=1}^B\operatorname{avg}_j L_d b_{d,j}(w).
$$

There are absolute $\xi>0$, $\tau>0$ and $C_*<\infty$ with the following property. For an arbitrarily large common multiple $M$ as specified below one can form an observation $Y'$ with
$$
 \mathbb E Y'=p,\qquad
 \tfrac14 v\le M\operatorname{Var}Y'\le C_*v,\qquad
 \mathbb E(Y'-p)^4\le10(\operatorname{Var}Y')^2,
 \tag{2}
$$
and
$$
 b(w)\le\tau\quad\Longrightarrow\quad
 M\operatorname{Var}Y'\le (1-\xi)v.
 \tag{3}
$$
The construction divides $M$ evaluations of $Y$ equally among the depths and then equally among their list entries. For each $n_d=BQL_d$ evaluations assigned to an entry it calls that estimator twice. All remaining calls to $Y$ outside the estimators and those $M$ observations can be held fixed in number as $M$ increases with $B$ fixed. The pool size $F$ can be any sufficiently large power of two relative to $M$. When all list lengths are powers of two, $M$ can be a power of two.

# PROOF

## Prefix tables

Let $B$ be a sufficiently large power of four, $R=B^8=2^r$, $T=2B-1$. At each of $T$ times put independent fair signs $Z_{t,d,i}$ at words $i$ of length $d$, $1\le d\le B$, over the alphabet of $R$ states, each a string of $r$ bits. All the tables are independent of one another.

A trajectory has states $x_1,\ldots,x_B$, initially independent uniform. At time $t$ it looks up the signs at the $B$ prefixes of this word. Emit the depth-one sign $F_t$. Simultaneously, for each $2\le d\le B$, the old state $x_d$ drops its oldest bit, appends the bit of the sign just read at depth $d$, and moves to position $d-1$. Fill the new last position with an independent uniform state. Call a state followed through these updates a stream. It emits a vote when it reaches the first position. In the joint law of the trajectory and the tables, all the signs on one trajectory are independent and fair because each time uses fresh tables.

The answer bit has probability
$$
 h(F_B,\ldots,F_T)
 =\frac12+\frac14\operatorname{clip}_{[-1,1]}
 \left(\frac{\sum_{e=B}^T F_e}{4\sqrt B}\right)
$$
of being one. This uses only dyadic probabilities. Let $g(Z)$ denote the mean over trajectory and answer randomness. The noise is at least $3/16$. Let $\mathcal F_{<d}$ be all signs at depths strictly less than $d$.

For $B\le e\le T$, put $t=e-d+1$. Upon visiting a prefix $i$ of length $d$ at $t$, denote by $D_{e,i}$ half the difference of the two possible votes at $e$ when choosing sign $+1$ or $-1$ there and keeping all other table signs unchanged. This is determined by $i$ and $\mathcal F_{<d}$, since after the first step only prefixes of lengths less than $d$ are needed. At $d=1$ take $D_{e,i}=1$. For $L_d=R^d$ put
$$
 S_d=\sum_{e=B}^T\sum_{|i|=d}\mathbf1_{\{D_{e,i}=1\}} Z_{e-d+1,d,i}.
$$
Then for absolute constants $C,c>0$,
$$
 \mathbb E\operatorname{Var}(g\mid\mathcal F_{<d})\le C/L_d,
 \qquad
 \mathbb E[g S_d]\ge c\sqrt B.
 \tag{1}
$$
In particular $\mathbb E S_d^2\le BL_d$. Each coefficient in $S_d$ is selected using only shallower tables.

### Agreement of prefixes

For two trajectories on the same tables with independent starting and replacement states, let $c_{t,d}$ be the probability that the first $d$ states agree just before time $t$. Then
$$
 c_{t,d}\le 2R^{-d}.
 \tag{2}
$$
Call the read in a stream shared if the two trajectories read the same entry for that stream. Think of each pair of corresponding streams as having two independent sequences of fresh signs to use at every time. Whenever a read is shared, use the first sequence for both trajectories instead. This gives the correct law. Different streams never access the same table entry, since their depths differ at each common time.

If no stream now in the prefix has ever shared a read, the event of agreement is contained in agreement of $d$ independent pairs of uniform states obtained without sharing. This costs at most $R^{-d}$. Otherwise let $i$ be the largest present position in the prefix whose stream has shared a read, and take one such read $l\ge1$ steps ago. This requires prefix agreement at $(t-l,i+l)$. For all $d-i$ later streams the final states must agree using their independent sequences, which are independent of the earlier prefix event. A stream with a later vote time cannot affect a stream with an earlier vote time. Consequently
$$
 c_{t,d}\le R^{-d}+\sum_{i=1}^d
 \sum_{\substack{1\le l<t\\i+l\le B}}c_{t-l,i+l}R^{-(d-i)}.
$$
Induction on time gives $R^d c_{t,d}\le 1+2d/(R-1)\le2$. This proves (2).

### Conditional variance

Resample a single entry at $(t,a,i)$ with $a\ge d$. For the squared change of $g$ use two independent trajectories on the common tables, each with its own random state choices held fixed in its two versions. Both must hit the specified entry for the product of the changes to be nonzero. Write $e=t+a-1$. All emitted votes strictly before $e$ agree between versions of each trajectory because their streams never depend on the changed entry. If $e>T$ there is no change.

Condition on the trajectories of all streams with vote times at most $e$, in both versions. This fixes the two hits. The tables for streams with later vote times are independent of this conditioning, because the pair (time, depth) fixes the vote time of a stream. The two versions of one trajectory share the initial states of later streams. To avoid assuming independence between those versions, first expand into its four signed terms, each involving only one version of each trajectory. In each term the initial states in the two trajectories are independent for every later stream, and one may use fresh independent signs until the first shared read in a later stream. At a fixed read before any sharing, agreement of the two independent states in that stream is necessary, with probability $1/R$ in the experiment without sharing. Taking the union bound over at most $TB$ reads gives an error of at most $TB/R$ separately in each of the four conditional expectations.

After replacement, the four terms factor back into the product of two changes in conditional expectations over independent fair later votes. In each change only the one vote at $e$ can differ. Thus the absolute product is at most $1/(64B)$ by the slope of $h$. Including the coupling error gives at most $C_0/B$ conditional on both hits. Summed over $i$ the joint hit probability is $c_{t,a}$, so the sum of the expected squared changes at this time and depth is at most $2C_0/(BR^a)$. Conditional Efron–Stein on the independent entries of depths $a\ge d$, followed by summation over the $T$ times and the geometric series in $a$, proves the first half of (1).

### Covariance

In the expectation against a summand of $S_d$, the trajectory has to hit that entry. Otherwise the unused sign is independent and centered. Given the prefix hit, compare the two choices for this sign. Later votes than $e$ can be averaged as independent fair signs in either choice, because their tables are fresh even given the earlier streams and $D_{e,i}$. Earlier votes are identical in both choices. With $D_{e,i}=1$, the half-difference in the averaged answer probability is nonnegative. It equals $1/(16\sqrt B)$ before averaging the later votes whenever the sum of the other votes has absolute value at most $4\sqrt B-1$.

For $d\ge2$, the opposite signs in the two choices prevent agreement of the two states of this stream while the appended bit remains. Until a shared read in this stream, the subsequent signs can be coupled to independent ones. After the original bit has dropped out, at a fixed candidate for first sharing, agreement requires equality of the last $r$ independent bits, of probability $1/R$. A union bound gives sharing probability at most $B/R$, including the terminal read. When the two terminal reads are distinct, their signs are fresh independent fair signs. These arguments apply conditional on the earlier streams, since a shared prefix still requires a shared state. In particular at a hit, $\Pr(D_{e,i}=1)\ge(1-B/R)/4$ for $d\ge2$, while $D_{e,i}=1$ for $d=1$.

Now sum over prefixes at the given $e$. The selected hit is always unique. In the experiment with fair later votes the other $B-1$ votes are independent fair signs marginally. Their sum exceeds $4\sqrt B-1$ in absolute value with probability at most $1/9$ by the second moment bound. The union bound leaves probability at least $1/10$ for both the central event and $D_{e,i}=1$ for the visited prefix. This yields the second half of (1), for example with $c=1/160$.

## Gaussian trees

Take a finite regular rooted tree of height $h$ with one root at depth zero. The branching factor may depend on the depth. Fix $\epsilon>0$. There is a finite rectangular table of independent standard normal inputs, with $Q$ rows, and additional independent public random bits. For every leaf $a$, a deterministic algorithm given the public bits queries **one entry of each row**, in an order fixed by $a$, possibly different orders for different leaves. Column choices can depend on earlier answers. Write $I_a(r)$ for the column in row $r$ and $U_{a,r}$ for the observed normal variable. Choose signs $m_{d,r}$ common to all leaves as below. For $0\le d\le h$ define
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

### Two orders with an almost common sum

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

### Many orders

For any fixed number $k$ we can likewise have $k$ procedures with arbitrary small pairwise disagreement of their unweighted normalized sums in mean square and arbitrary small mean fractions of pairwise overlap. Start with one procedure. To double a fixed collection, replace **each cell** of its table by an independent two-procedure device as above. Use the same lengths for every cell. The rows of the replacement table are pairs of old row and device row, with independent column banks for different old cells. The procedure indexed by an old index and a bit runs the old procedure with each requested value supplied by the chosen order in the corresponding device. It reads each replacement row exactly once. Its normalized sum equals the old procedure's sum on these supplied values.

For each bit the entire supplied table is exactly independent normal, since each device returns a normalized sum of independent standard normals. As the device discrepancy goes to zero the two tables differ by a quantity tending to zero in probability in every cell. For a fixed old procedure their reports then differ by a quantity tending to zero in probability, by almost sure continuity. The fourth moments are three, so the difference tends to zero in mean square as well. This proves the agreement claim by the triangle inequality and induction. For equal bits the overlap is at most the old overlap fraction. For opposite bits bound it by the sum of both-order intersection sizes over *all* old cells divided by the new row count. The old table is fixed when the devices are chosen, so this can be made arbitrarily small. Taking enough doublings and discarding indices gives any $k$.

### One common coordinate and private coordinates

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

### Tree induction

For the single root read one normal. For a taller tree, fix independent copies of the construction for each child subtree with common row count $q$ and common column count. First make the masks deterministic and common to all the child copies.

Run independent replications of a device as in the preceding section, using every one of its finitely many mask settings equally often, in a predetermined order. The joint central limit theorem applies to independent copies of the whole set of replications with a complete list of settings. Each fixed mask setting has centered reports, as a procedure sees independent normal values in a fixed row order. The covariance of a normalized sum over the complete list is the same as under the random masks. For the partial sums at a fixed mask setting the mean is also zero because at a given row all the address choices are independent of that row, so the summand has zero mean. Consequently the partial sum second moments for a complete list are again the averages for random masks. This gives deterministic masks, and we use this version throughout the induction. In particular the child copies have the same deterministic masks and independent tables and addressing coins.

For each old row $r$ make one independent common-coordinate device. Its indices $i$ are pairs of child and old column. All these devices use the same number $l$ of rows and the same deterministic mask $M_s$. Their private reports $P_{r,i}$ stand in for the old normal cells. For leaf $a$ run its child procedure using these reports, simulating each old row with the device procedure for the requested index $i$. The physical rows are $(r,s)$ and the order is fixed by $a$. The new root report uses the unweighted sum, equal to
$$
 q^{-1/2}\sum_r C_{r,i(r)}.
$$
A report at depth $d\ge1$ uses mask $m_{d-1,r}^{\rm old}M_s$ on row $(r,s)$, and is exactly the old signed sum on the private reports.

Couple all device reports to independent normals $G_r$ and $G_{r,i}$ as above. The root report approaches $q^{-1/2}\sum_r G_r$ in mean square since there are finitely many rows and indices. The child procedures on $P_{r,i}$ approach those on $G_{r,i}$, with probability of any change of address tending to zero. Indeed take the device errors to zero with all old procedures fixed. The old procedures are locally constant in their address decisions almost surely. All signed sums, including those restricted to specified intersections, have uniformly bounded fourth moments in this limit. At the old level one can bound by a fixed finite sum of absolute private reports, each marginally standard normal. This proves the convergence in mean square and gives the required coupling by using the child couplings on the independent ideal tables. The root Gaussian is independent of those tables and the old addressing bits.

For (1), the root case has an empty set $J$. At a lower level first take rows $r$ where some earlier leaf in $J$ selected exactly the same pair of child and column. Such a leaf used exactly the same procedure in the new device, so the shared contribution from this row is the whole private report with its old coefficient. The sum of these contributions approaches the old intersection sum for the leaves of $J$ in the same child tree. It is small by induction. On every other row, sharing with earlier leaves can involve only intersections between different procedures in the device. The private partial sum bound applies. Even for data-dependent indices and subsets one can sum the second moment bounds over the finitely many possibilities at each fixed old row. These errors tend to zero. Taking the old tolerance sufficiently small and then the new device tolerance sufficiently small proves (1). All operations retain local constancy of address choices almost surely, since the complete private table is made of independent rows and its marginal cell values need not be jointly absolutely continuous within a row. To detail this point, the decisions in the construction are made by rounding individual normal reports in the two-order devices, or by applying such tests to sums of earlier selected cells. Each fixed procedure sees an independent standard normal for each row it requests, including each supplied private value conditional on preceding rows. Thus every rounded scalar test has a continuous normal law and hits its boundary with probability zero. A finite union over the procedures suffices.

### Conversion to bits

Replace each final independent normal cell by a normalized sum of $n$ independent fair signs and read all $n$ whenever the cell is queried, with the old mask repeated in each of those rows. These are again single queries per physical row, in fixed order for each leaf. The whole finite table converges in law to the old one. Under a coupling giving convergence in probability the choices of cells agree with probability tending to one, and all the relevant sums converge in mean square by bounded fourth moments. Take all two-order row counts, repetition counts and the final $n$ to be powers of four, starting with at least four rows for a two-order device. The complete mask list then also has length a power of four. Take the old tolerance smaller than the desired one before this replacement. At this final fixed size all decisions on the finite domain can be written as finite Boolean functions.

## Combining the experiments

### Statistical tables

Write $T=2B-1$. There is a finite experiment on independent fair signs $X$ with independent public fair bits. Each of the $T$ steps of a sample probes $Q$ signs, where $Q$ is a power of four depending on $B$. Its answer bit has conditional mean $g_*$ in $[1/4,3/4]$ given the signs and public bits. For each depth $d$ there is an additional two-stage procedure.

1. Make a finite number of preliminary probes, giving a transcript $\mathcal H_d$ together with the public bits. There is a function $a_d$ of this transcript with
$$
 \mathbb E(g_*-a_d)^2\le C/L_d.
 \tag{4}
$$
2. Make further probes. Repeated probes and probes made in the preliminary step are omitted by using stored answers. The number of new probes is at most $n_d=BQL_d$. With each **physical cell** $j$ is associated a sign $m_{d,j}$ fixed before any probes, depending on $d$ alone. For the set $J_d$ of new probes let
$$
 U_d=n_d^{-1/2}\sum_{j\in J_d}m_{d,j} X_j.
$$
Then
$$
 \mathbb E[g_* U_d]\ge c/\sqrt{L_d}.
 \tag{5}
$$
In particular $\mathbb E U_d^2\le1$ by the fresh, centered increments.

**Construction.** Use [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Prefix tables|Prefix tables]] with each time's prefix tree implemented by an independent copy of [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Gaussian trees|Gaussian trees]] in its fair-bit version. Include a dummy root and one extra dummy child at every node, with the tree completed to constant branching. Fix as representative of a node its own path extended by dummy symbols. Take logical signs to be signs of the normalized reports, with ties positive. Each of the $T$ steps uses only its one leaf procedure. Its sample probability is exactly the dyadic function $h$ of [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Prefix tables|Prefix tables]]. In the preliminary stage obtain the signs at all genuine nodes above depth $d$ from their representatives. In the second stage query the representative of each node $(e-d+1,d,i)$ selected by $D_{e,i}=1$ calculated from these shallower signs, in fixed order among the selected nodes. Use the depth-$d$ row coefficients of [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Gaussian trees|Gaussian trees]].

At fixed $B$, couple the reports to the independent node normals $G_v$ of that lemma, taking the tolerance to zero. The probability of any sign discrepancy tends to zero by continuity of the normal distribution and a union bound over the fixed tree. Thus $g_*$ approaches in mean square the ideal mean $g$ from [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Prefix tables|Prefix tables]] with labels $\operatorname{sgn}G_v$. For (4) take the ideal conditional expectation given the shallower labels, evaluated on the reported shallower signs. For (5), $U_d$ approaches in mean square
$$
 (B L_d)^{-1/2}\sum_{e,i}\mathbf1_{\{D_{e,i}=1\}} G_{e-d+1,d,i}.
$$
Indeed no earlier representative visits the target node, by the dummy extensions. The omitted part of each signed sum is small by (1) of [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Gaussian trees|Gaussian trees]], summed over all possible earlier subsets at fixed $B$. Selection discrepancies cost $o(1)$ in mean square by the Gaussian fourth moment. Conditioning the ideal normals on their signs multiplies the sign sum by $\sqrt{2/\pi}$. Now both inequalities follow from (1) of [[VARIANCE_REDUCTION_ACROSS_BUDGETS#Prefix tables|Prefix tables]], with a fixed relaxation of the constants.

“Gaussian trees” permits deterministic masks and power-of-four $Q$. The construction is effective even without a convergence rate. Search through finite truth tables of the sample and the two stages subject to their probe rules, and dyadic $a_d$, checking (4) and (5) by enumeration, with relaxed fixed rational constants. The finite search terminates by the strict slack above.

### A pool with short description

For any powers of two $F=2^f$ and any $q\ge1$, a seed of $O(q+f)$ independent bits defines $F$ four-wise independent uniform $q$-bit strings. A circuit of $O(q+f)$ edges returns the string at a given $f$-bit index. The constants are absolute and printing takes $O_f(q+1)$ steps.

For $l$ a power of four there is a binary linear encoder $E$ from $l$ bits to $2l$ bits with $O(l)$ XOR gates and minimum nonzero weight at least $\rho l$, where $\rho=2^{-20}$. To see this, construct a sparse $l/4$ by $l$ matrix $P$ for $l\ge4$ by placing eight ones independently with replacement in each column and adding modulo two. For a nonzero vector of weight $w$, the probability of zero image is at most $(32w/l)^{4w}$, by pairing equal positions among the $8w$ draws. By the union bound over $w\le\rho l$ the probability of any such kernel vector is at most
$$
 \sum_{1\le w\le\rho l}\big(e\,32^4(w/l)^3\big)^w<1.
$$
Fix a good $P$. Encode $Px$ recursively as a string of length $l/2$. Expand this string to $l$ bits by a matrix $Q$ whose rows each XOR a constant number $D$ of independent samples, each sample a zero with probability $1/2$ and otherwise a uniform coordinate. On a nonzero recursive codeword a row is one with probability at least $(1-(1-\rho/2)^D)/2\ge 0.4$ for a fixed $D$. The probability of weight below $\rho l$ is at most $2^{h_2(\rho)l}0.6^{(1-\rho)l}<2^{-l/4}$, using the binary entropy bound on the number of such strings. There are fewer than $2^{l/4}$ nonzero recursive codewords. Fix a $Q$ good on all of them. Return $x$ followed by $Q E_{l/4}(Px)$. If $x$ has small positive weight, its syndrome is nonzero and the second half supplies the weight. Otherwise the first half suffices. At $l=1$ repeat the bit. The gate recurrence is $T(l)\le T(l/4)+O(l)$.

Take $l$ the first power of four at least $\max(1,f)$. Pad the index by zeros. At each position of the length-$2l$ word choose a fixed number $J$ of masks, each a product of three literals of the encoded index. The following choices exist. For any up to four distinct indices, any distinguished one of them and any nonzero $v\in\{0,1\}^l$, at some position in the support of $Ev$ one mask is one at the distinguished index and zero at all the others. Indeed take independent uniform literals with independent signs. Assign a literal to distinguish each other index and require the leftover literals to be true on the distinguished one. The success probability is at least $(\rho/4)^3$. A union bound over at most $4\cdot 2^{5l+2}$ tests works for an absolute $J$, increasing it to cover small $l$.

Multiply each mask by its own independent seed bit, sum in $\mathbb F_2$ at each position, and apply $E^\top$. This takes $O(l)$ gates by reversing the linear circuit, adding contributions from each fan-out by XOR. A nonzero linear functional on the concatenation of the requested outputs has a nonzero coefficient on an independent seed bit by the mask property, proving joint uniformity. Independent blocks and truncation give $q$ bits. The finite choices for this $l$ can be found by search.

### The auxiliary experiment

Use a pool of $F$ private strings as above and write $p_0,v_0$ for the empirical mean and variance of the $F$ observations. No need arises to compute those two statistics. At every physical cell use two independent uniform indices into the same pool. Let $X$ be the sign of the first observed value minus the second, breaking ties by a fair bit. All the indices and tie bits are independent between cells. Given the pool, the signs are exactly independent and fair. The auxiliary circuit has as **model inputs** the external data, pool seed, indices, tie bits, and public bits of the statistical table. Inference performs one sample of $g_*$. Thus the target is exactly $g_*$. Its variance over private inference randomness at any fixed model is at least $3/16$.

### One pair of calls

Fix $d$. Before using the preliminary procedure, sample all public bits, tie bits and, at every cell, the index of the **second** observation if $m_{d,j}=+1$, of the **first** if it is $-1$. Here $j$ denotes a physical cell, distinct from the estimator list index. Compute all these background observations. During the preliminary procedure also generate and compute the other observation when its index is needed. Keep this whole background and preliminary transcript, including the indices. Denote it by $H$.

In a trial, simulate the new probes using one fresh index for the other observation at each new cell. Pad to $n=n_d$ fresh indices with additional independent observations. Call the sum of the $n$ values minus $n p_0$ by the name $S$. Conditional on the pool and $H$, these values are independent draws from the empirical law even with adaptive probes. In particular $\mathbb E S=0$ in this conditioning. Fill all unused indices in the table independently. Make a second table sharing the pool and $H$, with all nonpreliminary, nonbackground indices drawn afresh, independently of the trial. This table requires **no explicit evaluations** before the estimator call. In both tables the marginal law is the original law, by deferred independent choices at previously unseen cells. Conditional on the pool and $H$ the tables are independent and identically distributed.

Let $g_1,g_2$ be their auxiliary means and put $L=L_d$, $D=\sqrt L(g_1-g_2)$. Then
$$
 \mathbb E[D^2\mid\text{pool}]\le4C,\qquad
 \mathbb E[S D\mid\text{pool}]\ge c\sqrt n\,\alpha_0,
 \qquad
 \alpha_0=\tfrac12\mathbb E_0|Y_1-Y_2|.
 \tag{6}
$$
Here $\mathbb E_0$ uses independent draws from the empirical law. The first bound uses (4) with the same $a_d$ in both tables. The second table contributes zero by conditioning on $H$. In the first table, condition on all the signs and the public bits, with the pool fixed, averaging over $H$ as well. For a new cell of sign $X_j$ the mean of the observation made there minus $p_0$ is $\alpha_0 m_{d,j}X_j$. Indeed the sign is fair, and symmetry under interchanging two observations and negating the tie coin gives this covariance. The queried set depends only on the signs and public bits. The padding observations have mean $p_0$. This proves (6) by (5). The direction of the mask is achieved by the choice of which observation is in the background. Every trial observation contributes to $S$ with positive weight.

Take $D'$ to be the analogous difference of the two estimator outputs, scaled by $\sqrt L$ and clipped symmetrically at a fixed power of two $K$. Use independent private coins in the two calls. Then $\mathbb E[D'\mid H,\text{pool}]=0$ by exchangeability. If outputs are first truncated to $l$ fractional bits this is still exact, with an additional error at most $2^{-l}$ per output. For a constant $C_1$ we obtain
$$
 \mathbb E[S D']\ge
 c\sqrt n\,\mathbb E\alpha_0-
 C_1\sqrt{nv}\left(K^{-1/2}+\sqrt{L b_{d,j}(w)}+\sqrt L\,2^{-l}\right).
 \tag{7}
$$
Indeed $\mathbb E S^2\le nv$ and $\mathbb E S^4\le C_2 n^2v^2$ by the fourth moment formula conditional on the pool and the empirical central fourth moment bound in expectation. The latter is at most $16\cdot10v^2$ by Jensen and (1). On $|D|>K$, Cauchy–Schwarz, (6), and $\Pr(|D|>K)\le4C/K^2$ give $\mathbb E|S D|\mathbf1_{|D|>K}\le C_3\sqrt{nv/K}$. Comparing the two clipped differences uses the Lipschitz bound and Cauchy–Schwarz. No conditioning on the preliminary transcript is needed for the error guarantee.

### Summing trials

Let $Z=|Y_1-Y_2|/2$ from two independent original observations, independent of everything else. For $v>0$,
$$
 c_0\sqrt v\le\mathbb E Z\le\sqrt v,\qquad
 \mathbb E Z^2=v/2,\qquad \mathbb E Z^4\le10v^2,
 \qquad \mathbb E\alpha_0=(1-1/F)\mathbb E Z.
$$
The lower bound follows by $\mathbb E Z^2\le(\mathbb E Z)^{2/3}(\mathbb E Z^4)^{1/3}$, and the last equality by pairwise independence. At $v=0$ both $Z$ and the centered observations vanish.

Choose $K$ large, then $l$ large depending on $B$, then $\tau$ small. For each depth and each estimator in its list repeat trials so the total number $M_0$ of new observations is equally divided between depths, and at each depth equally divided between list entries. This means a multiple of $B\cdot (\text{list length at }d)\cdot n_d$ for every $d$. Use one pool and one independent $Z$ for the whole block, and share a background and preliminary transcript across repetitions at that depth. Generate these backgrounds independently between depths given the pool. All trials are independent conditional on the pool, $Z$ and the backgrounds and transcripts, and both $S$ and $D'$ are centered in this conditioning. The corrected observation in a block is
$$
 Y^*=p_0+\frac1{M_0}\sum_{\text{trials}}(S-\theta\sqrt n\,Z D')
 \tag{8}
$$
with a fixed small positive dyadic $\theta$. The $p_0$ terms cancel out of the implementation. This is unbiased for $p$. Cauchy–Schwarz across the lists in (7) gives for $b(w)\le\tau$ and $F\ge2$,
$$
 \sum_{\text{trials}}\sqrt n\,\mathbb E[S Z D']\ge c_1 M_0 v
$$
for an absolute $c_1>0$. On the other hand the second moment of the sum of all $\sqrt n\,Z D'$ terms is bounded by $K^2 M_0 v$. Without the correction, the variance in (8) is exactly
$$
 v/F+(1-1/F)v/M_0
$$
by pairwise independence of pool entries and conditional independence of draws. Taking $\theta$ small and $F$ a sufficiently large constant multiple of $M_0$ gives $M_0\operatorname{Var}Y^*\le(1-\xi)v$ in the good case. For all $w$, the $L^2$ triangle and reverse triangle inequalities give $v/4\le M_0\operatorname{Var}Y^*\le C_*v$ after decreasing $\theta$ if necessary.

The fourth moment is at most $C_4 v^2/M_0^2$ for an absolute $C_4$. Indeed the pool mean has fourth centered moment $O(v^2/F^2)$ by four-wise independence. Each corrected summand has fourth moment at most $C_5 n^2v^2$ by (7)'s moment bound, clipping and the bound on $Z$. For the sum use conditional independence and centering. Each product of two conditional second moments contributes in expectation at most the geometric mean of the corresponding fourth moments, by Cauchy–Schwarz and Jensen. This gives the asserted bound since $\sum n=M_0$. Average a sufficiently large fixed power of two $J$ of independent whole blocks to get $Y'$, with $M=JM_0$. Its standardized fourth moment is at most $3+16C_4/J\le10$ using the variance lower bound. This proves (2)–(3). For power-of-two list lengths all the required divisibilities hold for every sufficiently large power of two $M_0$.

### Circuits and the budget intervals

Write $s$ for the edge count of the observation circuit including its private bits, and $w_0$ for its signed output length. Put $P=s+C_6 q$ with a sufficiently large fixed constant $C_6$. For fixed $B,M,F$ the auxiliary inference uses
$$
 O(BQP)+O_{B,M,F}(1+w_0)
 \tag{9}
$$
edges, in addition to any cost of producing the external data. Indeed each addressed index can be multiplexed from the index table at cost depending only on the fixed parameters. The pool lookup then takes $O(q+\log F)$ edges, followed by one observation. Compare two signed words in linear cost. The trajectory and address rules are finite. They can be printed from finite tables, padding to pay for their preparation when parameters vary. For fixed parameters all $q$-dependent work of the selector is linear in $q$ with absolute coefficient by storing its finite structure. Constants in (9) on $BQP$ are absolute.

In (8), generating indices sequentially and placing them in the auxiliary model after the probes just uses finite circuits in the fixed parameters and comparisons of signed observations. All arithmetic in (8) costs $O_{B,M,F}(1+w_0)$ in total since the multipliers of $Z$ are clipped words of fixed length. Only the first $l$ output bits of an estimator are needed, with zero padding and clipping. All original observations can be obtained with the cost $P+O_{B,M,F}(1)$ per occurrence using the pool selector. Preliminary and background computations use $O_B(1)$ occurrences per depth and are shared across all repetitions. Thus for any fixed $\eta>0$ we may choose $M$ sufficiently large, then $F$ sufficiently large, so that outside the estimator calls the new cost, including $C_6$ times the new private coin count, is at most
$$
 (1+\eta)MP+O_{B,M,F,\eta}(1+w_0).
 \tag{10}
$$
Indeed the only new private bits with nonconstant cost are for the $O(1)$ pool seeds and independent observations defining the multipliers $Z$, totaling $O(q+\log F)$ for the fixed number of blocks. The word length grows by an additive constant depending on the fixed parameters.

For a small fixed dyadic $\lambda$ take lists of all budgets $\lambda L_d\le m<2\lambda L_d$. For large $B$ these are disjoint, with lengths powers of two. If the auxiliary inference size is at most $C_7 BQP$, and each estimator costs at most $\kappa m$ times that size, the two calls per trial add at most $C_8\kappa C_7\lambda MP$ including the coin charge, by [[SIZES|Theorem 2]]. In particular this term can be made at most $\eta MP$. Finally if a common pair on these auxiliary problems has sublogarithmic sums with constants $K_0,\delta>0$ under the specified law of the external data, then
$$
 \mathbb E_w b(w)\le
 \frac{K_0(1+\ln(2L_B))^{1-\delta}}{\lambda B}
 =o(1)
 \tag{11}
$$
as $B$ grows at fixed $\lambda$. Thus the exceptional probability in (3) can be made arbitrarily small. Applying (11) requires common constants before choosing the table. We achieve this by encoding all parameters in one architecture.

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

## Statistical tables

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

**Construction.** Use [[PREFIX_TABLES|Lemma 61]] with each time's prefix tree implemented by an independent copy of [[GAUSSIAN_TREES|Lemma 62]] in its fair-bit version. Include a dummy root and one extra dummy child at every node, with the tree completed to constant branching. Fix as representative of a node its own path extended by dummy symbols. Take logical signs to be signs of the normalized reports, with ties positive. Each of the $T$ steps uses only its one leaf procedure. Its sample probability is exactly the dyadic function $h$ of [[PREFIX_TABLES|Lemma 61]]. In the preliminary stage obtain the signs at all genuine nodes above depth $d$ from their representatives. In the second stage query the representative of each node $(e-d+1,d,i)$ selected by $D_{e,i}=1$ calculated from these shallower signs, in fixed order among the selected nodes. Use the depth-$d$ row coefficients of [[GAUSSIAN_TREES|Lemma 62]].

At fixed $B$, couple the reports to the independent node normals $G_v$ of that lemma, taking the tolerance to zero. The probability of any sign discrepancy tends to zero by continuity of the normal distribution and a union bound over the fixed tree. Thus $g_*$ approaches in mean square the ideal mean $g$ from [[PREFIX_TABLES|Lemma 61]] with labels $\operatorname{sgn}G_v$. For (4) take the ideal conditional expectation given the shallower labels, evaluated on the reported shallower signs. For (5), $U_d$ approaches in mean square
$$
 (B L_d)^{-1/2}\sum_{e,i}\mathbf1_{\{D_{e,i}=1\}} G_{e-d+1,d,i}.
$$
Indeed no earlier representative visits the target node, by the dummy extensions. The omitted part of each signed sum is small by (1) of [[GAUSSIAN_TREES|Lemma 62]], summed over all possible earlier subsets at fixed $B$. Selection discrepancies cost $o(1)$ in mean square by the Gaussian fourth moment. Conditioning the ideal normals on their signs multiplies the sign sum by $\sqrt{2/\pi}$. Now both inequalities follow from (1) of [[PREFIX_TABLES|Lemma 61]], with a fixed relaxation of the constants.

Lemma 62 permits deterministic masks and power-of-four $Q$. The construction is effective even without a convergence rate. Search through finite truth tables of the sample and the two stages subject to their probe rules, and dyadic $a_d$, checking (4) and (5) by enumeration, with relaxed fixed rational constants. The finite search terminates by the strict slack above.

## A pool with short description

For any powers of two $F=2^f$ and any $q\ge1$, a seed of $O(q+f)$ independent bits defines $F$ four-wise independent uniform $q$-bit strings. A circuit of $O(q+f)$ edges returns the string at a given $f$-bit index. The constants are absolute and printing takes $O_f(q+1)$ steps.

For $l$ a power of four there is a binary linear encoder $E$ from $l$ bits to $2l$ bits with $O(l)$ XOR gates and minimum nonzero weight at least $\rho l$, where $\rho=2^{-20}$. To see this, construct a sparse $l/4$ by $l$ matrix $P$ for $l\ge4$ by placing eight ones independently with replacement in each column and adding modulo two. For a nonzero vector of weight $w$, the probability of zero image is at most $(32w/l)^{4w}$, by pairing equal positions among the $8w$ draws. By the union bound over $w\le\rho l$ the probability of any such kernel vector is at most
$$
 \sum_{1\le w\le\rho l}\big(e\,32^4(w/l)^3\big)^w<1.
$$
Fix a good $P$. Encode $Px$ recursively as a string of length $l/2$. Expand this string to $l$ bits by a matrix $Q$ whose rows each XOR a constant number $D$ of independent samples, each sample a zero with probability $1/2$ and otherwise a uniform coordinate. On a nonzero recursive codeword a row is one with probability at least $(1-(1-\rho/2)^D)/2\ge 0.4$ for a fixed $D$. The probability of weight below $\rho l$ is at most $2^{h_2(\rho)l}0.6^{(1-\rho)l}<2^{-l/4}$, using the binary entropy bound on the number of such strings. There are fewer than $2^{l/4}$ nonzero recursive codewords. Fix a $Q$ good on all of them. Return $x$ followed by $Q E_{l/4}(Px)$. If $x$ has small positive weight, its syndrome is nonzero and the second half supplies the weight. Otherwise the first half suffices. At $l=1$ repeat the bit. The gate recurrence is $T(l)\le T(l/4)+O(l)$.

Take $l$ the first power of four at least $\max(1,f)$. Pad the index by zeros. At each position of the length-$2l$ word choose a fixed number $J$ of masks, each a product of three literals of the encoded index. The following choices exist. For any up to four distinct indices, any distinguished one of them and any nonzero $v\in\{0,1\}^l$, at some position in the support of $Ev$ one mask is one at the distinguished index and zero at all the others. Indeed take independent uniform literals with independent signs. Assign a literal to distinguish each other index and require the leftover literals to be true on the distinguished one. The success probability is at least $(\rho/4)^3$. A union bound over at most $4\cdot 2^{5l+2}$ tests works for an absolute $J$, increasing it to cover small $l$.

Multiply each mask by its own independent seed bit, sum in $\mathbb F_2$ at each position, and apply $E^\top$. This takes $O(l)$ gates by reversing the linear circuit, adding contributions from each fan-out by XOR. A nonzero linear functional on the concatenation of the requested outputs has a nonzero coefficient on an independent seed bit by the mask property, proving joint uniformity. Independent blocks and truncation give $q$ bits. The finite choices for this $l$ can be found by search.

## The auxiliary experiment

Use a pool of $F$ private strings as above and write $p_0,v_0$ for the empirical mean and variance of the $F$ observations. No need arises to compute those two statistics. At every physical cell use two independent uniform indices into the same pool. Let $X$ be the sign of the first observed value minus the second, breaking ties by a fair bit. All the indices and tie bits are independent between cells. Given the pool, the signs are exactly independent and fair. The auxiliary circuit has as **model inputs** the external data, pool seed, indices, tie bits, and public bits of the statistical table. Inference performs one sample of $g_*$. Thus the target is exactly $g_*$. Its variance over private inference randomness at any fixed model is at least $3/16$.

## One pair of calls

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

## Summing trials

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

## Circuits and the budget intervals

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

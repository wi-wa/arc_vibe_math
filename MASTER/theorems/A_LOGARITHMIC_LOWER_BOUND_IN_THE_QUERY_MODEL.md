# STATEMENT

**Theorem 21.** There is an absolute $c>0$ such that for arbitrarily large $M$ some [[QUERY_PROCESS|query process]] satisfies

$$
\sum_{m=1}^M R_m\ge c\ln M.
$$

The same holds with every budget enlarged by a fixed factor, with $c$ depending on that factor. Independent sampling gives $R_m\le1/(4m)$.

# PROOF

## Logical tables

Choose a large power of two $B$ and set

$$
A=2^{60},\quad P=B+1,\quad R=16B=2^r,\quad
G_j=B^3 A^{B-j},\quad N_j=RG_j,\quad 1\le j\le B.
$$

Layer $j$ has $G_j$ groups, each consecutive $A$ sharing a parent in the next layer. Each group has a table of independent fair signs indexed by $r$-bit states. Start with a uniform group in layer one and independent uniform state. Read the current entry, drop the oldest state bit, append the sign bit and move to the parent. Return the last sign. Write $u$ for its conditional expectation given the tables.

Fix layer $j$ and $N=N_j$. Given the other layers let $w_i$ denote visit probability at $i=(g,x)$ and $d_i\in\{-1,0,1\}$ half the final-sign difference between positive and negative choices there. For a constant $a$ depending on other layers,

$$
u=a+\sum_{i=1}^N w_i d_i Z_i.
$$

We need $k=N/16$ entries with nearly equal weights and the same nonzero $d_i$.

For incoming state distribution $v$ in a uniform group, $\mathbb Ev$ is uniform by induction. Distinct states collide after the shift only if suffixes agree, then with probability $1/2$. Thus the expected squared norm after shifting is

$$
\sum_x v_x^2+\sum_{z\in\{0,1\}^{r-1}}v_{0z}v_{1z}\le(3/2)\|v\|_2^2.
$$

The parent averages $A$ independent subtrees. Consequently $D=R\mathbb E\|v\|_2^2-1$ starts at zero and $D_{\rm next}\le(1+3D)/(2A)$, giving $D\le1/A$. Since $w_{g,x}=v_x/G_j$, $\mathbb E\sum_i(w_i-1/N)^2\le1/(AN)$. With $\eta=10^{-6}$ the probability more than $N/100$ entries violate $|Nw_i-1|\le\eta$ is at most $100/(A\eta^2)<0.001$.

Opposite appended bits prevent two paths meeting until those bits leave the state. Up to first meeting couple their fresh bits to independent streams. At each possible first meeting their last $r$ bits must agree, with probability $1/R$. The chance of meeting before the final read is at most $B/R$. If distinct their final signs disagree with probability $1/2$, and at the last layer they disagree surely. Thus $\Pr(d_i\ne0)\ge15/32$. The fraction with nonzero $d_i$ lies in $[0,1]$ with mean at least $15/32$, so exceeds or equals $1/4$ with probability at least $7/24$. Discard bad weights and use the more frequent nonzero sign. The desired set exists with probability greater than $1/4$.

## Encoding a batch with independent fair bits

A tuple requests one entry from every layer. Fix $B$ and take auxiliary integer $b$ arbitrarily large, unrelated to arithmetic precision. Set $\ell=\lceil\log_2(4B)\rceil$ and $W=\lfloor(\ln2)2^b\rfloor$. In each of $W$ independent rows allocate each tuple a private block of $\ell$ bits. For each entry concatenate the blocks of all tuples containing it, padding with private independent bits to length $b$. Choose $b$ so at least half the pattern is padding. A sign is positive if any of its patterns is all ones.

For a tuple test its shared block in each row until the first zero. Only after success test remaining bits of each requested pattern, also stopping at first zero. Expected probes per row are at most $2+2B2^{-\ell}\le5/2$. Independent row costs are bounded by $(B+1)b$. Cap each batch at $8W$ probes with a fixed answer on timeout. Chebyshev gives timeout probability $O(B^2b^2/W)$ for one tuple. The finite union over tuples vanishes, covering adaptive requests.

Each sign is positive with probability $p_b=1-(1-2^{-b})^W\to1/2$. Two distinct patterns share at most $b/2$ bits and succeed jointly with probability at most $2^{-3b/2}$. For any fixed $v$ entries the all-negative probability is

$$
(1-v2^{-b}+O(v^22^{-3b/2}))^W\longrightarrow2^{-v}.
$$

Inclusion–exclusion gives total variation convergence to independent fair signs.

Expose all bits outside the patterns of layer $j$. Mark rows where another layer’s entry has all private padding equal to one. Expose remaining bits in marked rows. This determines all other signs. Unmarked layer-$j$ patterns remain independent fair strings because each tuple uses exactly one entry in $j$ and marks are independent of its patterns. With $D_*=\sum_j N_j$, the expected marked fraction is at most $D_*2^{-b/2}$ and the probability of any layer-$j$ success in marked rows at most $N_jWD_*2^{-3b/2}$. Both vanish.

## Recovering a majority

Start $P$ independent paths one step apart. Active paths occupy distinct layers. Fill idle layers with arbitrary requests. There are $P+B-1=2B$ batches, hence $q=16BW$ probes suffice. Return one for a majority of positive final signs. Without timeouts the conditional mean is $g(u)=\Pr\{\operatorname{Bin}(P,(1+u)/2)>P/2\}$. For $P=2v+1$ differentiation telescopes to

$$
g'(u)=\frac P2\binom{2v}v4^{-v}(1-u^2)^v\ge\frac{\sqrt P}{8}\quad (|u|\le1/\sqrt P),
$$

using $\binom{2v}v4^{-v}\ge1/(2\sqrt v)$ by induction and $(1-1/P)^v\ge1-v/P$. Given the first $B-1$ layers of fair logical signs, $u$ averages $G_B$ independent centred variables bounded by one. The central interval fails with probability at most $P/G_B=o(1)$.

Suppose an estimate $Y$ of the actual mean has squared error at most $10^{-18}P/N$. We will predict the sign of $S=\sum_{i=1}^k T_i$, ties positive, with success at least $0.95$. Each independent $T_i$ is positive precisely when some row of its own $W\times b$ fair-bit array is all ones.

Take $\zeta=10^{-6}/N_1$. Call an exposure good when less than a fraction $\zeta$ of rows is marked, no layer-$j$ pattern succeeds there and $k$ suitable entries exist. Choose the first such set in fixed order. These tests use only exposed bits. Take $B$ large, then $b$ large. Simultaneously for every layer good probability is at least $1/5$, central failure at most $10^{-4}$ and any timeout probability at most $10^{-18}P/N_1$.

Draw an exposure conditional on goodness. Fill unmarked rows of selected entries from corresponding challenge rows, and other unexposed bits independently. This is the required conditional law. With failure at most $k\zeta W2^{-b}\le10^{-6}$ no omitted challenge row succeeds, so selected signs equal $T_i$.

Clip $Y$ to the image of the central interval under $g$ and invert to obtain $\hat u$. Before conditioning $\mathbb E(Y-g(u))^2\le4\cdot10^{-18}P/N$ by the timeout bound. The slope bound and Markov give

$$
\Pr(|\hat u-u|>10^{-3}/\sqrt N\mid\text{good})
\le5(10^{-4}+64\cdot4\cdot10^{-12})<0.001.
$$

Let $\sigma$ be the shared nonzero $d_i$ and $a'$ the constant and all unselected contributions. Predict positive when $\sigma(\hat u-a')\ge0$. Outside the two failure events,

$$
|\sigma N(\hat u-a')-S|\le0.004\sqrt k+\left|\sum_{i=1}^k(Nw_i-1)T_i\right|.
$$

The challenge signs are independent of exposure. Choose $b$ so $|2p_b-1|\le1/\sqrt k$. The sum on the right has second moment at most $2\eta^2k$ and exceeds $0.002\sqrt k$ in magnitude with probability below $10^{-6}$. Take the sign law within $10^{-6}$ of fair signs in total variation. Their largest sum atom is at most $1/\sqrt k$ by the central binomial bound and values are spaced by two. Thus $\Pr(|S|\le0.01\sqrt k)\le0.01+1/\sqrt k+10^{-6}$. Total failure is below $0.05$ for large $B$. Each bit probe requires at most one complete challenge row.

## Probe bound and summation

Allow entire row probes and include private randomness in the history. Let $M_t$ be the conditional expectation of $S$ after $t$ probes. A new row succeeds with probability $2^{-b}$ and changes only one conditional sign expectation, with possible values differing by at most two. Increment variance is at most $4\cdot2^{-b}$ and repeats give zero. Orthogonality gives for $t\le10^{-3}kW$ and large $b$,

$$
\mathbb EM_t^2\le k^2(2p_b-1)^2+4t2^{-b}\le0.005k.
$$

For even $k$ and fair signs, telescoping the binomial sum gives $\mathbb E|S|=k\binom{k}{k/2}2^{-k}\ge\sqrt{k/2}$. At fixed $k$ take $b$ large enough that $\mathbb E|S|\ge0.69\sqrt k$ and $\mathbb ES^2\le1.01k$. A vote $V\in\{-1,1\}$ with success at least $0.95$ would satisfy

$$
\mathbb E[VS]\ge\mathbb E|S|-2\sqrt{0.05\,\mathbb ES^2}>0.23\sqrt k,\qquad
\mathbb E[VS]=\mathbb E[VM_t]\le\sqrt{0.005k},
$$

a contradiction. Pad early stopping by repeated probes.

Set $\alpha=10^{-6}$. For $\alpha N_j/P\le m<2\alpha N_j/P$, $mq\le10^{-3}kW$, hence $R_m\ge10^{-18}P/N_j$. These disjoint intervals each contain at least $\alpha N_j/(2P)$ integers for large $B$. Taking $M=\lceil2\alpha N_1/P\rceil$ gives $\sum_{m=1}^M R_m\ge10^{-18}\alpha B/2$ and $\ln M=\Theta(B)$. Reduce $\alpha$ for any fixed budget multiplier. Averaging $m$ independent calls uses at most $mq$ probes and gives variance $\mu(1-\mu)/m\le1/(4m)$.

# RELATION TO MOTIVATION

The construction uses [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.pdf|ARC’s nested groups and shared blocks]]. Different layers contribute on different budget intervals. The lower bound holds even with unlimited computation between reads. [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]] asks for the circuit counterpart.

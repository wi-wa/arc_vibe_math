# STATEMENT

**Lemma 68.** Fix $r\ge1$, $C>0$ and $0<\delta<1$. There is $K=K(r,C,\delta)$ such that for $S\le N^{1-\delta}$, $T\le N^C$ and side lengths $A_i\ge N^K$ the following computation costs $\widetilde O(NV)$ bit operations, circuit edges and printing steps. Here $V=\prod_{i=1}^r A_i$, $x$ ranges over the box of these side lengths, $x_{-i}$ omits coordinate $i$, and entries are dyadics with polylogarithmic bit lengths and fractional places in $2NV$. Given the arrays $H,P$, compute
$$
 Y_j(x)=\sum_{s=1}^S H_s(x)\sum_{t=1}^T\prod_{i=1}^r P_{jst,i}(x_{-i}),
 \qquad j\in[N].
$$

# PROOF

We use [[UNEQUAL_RECTANGULAR_PRODUCTS|Lemma 6]] in two forms. First a product with shorter outer side $m\le N^{C+4}$, inner dimension $l\le m N^{-\delta/4}$ and long side at least $N^D$ has cost within polylogarithmic factors of its output size for large enough fixed $D$. Apply Lemma 6 with base parameter $m$, outer exponents $1,B$ and inner exponent $1-\delta/(4(C+4))$ (or a slightly larger rational below one). Take $B$ large enough for the strict inequality and split the long side into blocks of $\lceil m^B\rceil$, choosing $D>(C+4)B$. Second, for two outer sides of at least $N^D$ and inner dimension at most $N^C$, split both sides into blocks of $\lceil N^D\rceil$ and use Lemma 6 with $D>2C$. If bit lengths exceed the bound in that lemma at the smaller scale, clear dyadic denominators and multiply pairs of binary digits separately. Recombining by shifts and additions costs only polylogarithmic factors in $2NV$.

## Two axes

For two axes the desired array is
$$
Y_j(a,b)=\sum_{s=1}^S H_s(a,b)\sum_{t=1}^T P_{jst}(a)Q_{jst}(b),
\qquad j\in[N],\quad (a,b)\in[A]\times[B],
\tag{1}
$$
where $a\in[A]$ and $b\in[B]$. The point is that $T$ may exceed $N$ by an arbitrary fixed power. $H$ is supplied as an arbitrary full table. This uses the hashing idea from [Bringmann and Gorbachev, *Rectangular k-Wise Matrix Multiplication, Triangle Listing, and Unified Fine-Grained Refutations*, Lemma A.2](https://arxiv.org/pdf/2612.27091) with a hierarchy of digit groups for subtracting off-diagonal terms.

## Parameters

Pad $A,B$ to powers of two, at a factor less than four in volume. Take $N$ large. Use constants with strict power slack throughout, rounding them to rationals if necessary. Choose a power of two
$$
 ST N^{\delta/4}\le R<2ST N^{\delta/4}.
$$
Factor $R$ as a product of $h$ powers of two, all between $2$ and $N^{\delta/8}$, with $h$ bounded in terms of $C,\delta$ only. This can be done by taking consecutive groups of at most $\lfloor(\delta/8)\log_2 N\rfloor$ bits. Write $d\in[R]$ as the resulting word of $h$ digits.

All uses of the long-side bound below, with the shorter outer side $m$ and inner dimension $l$, satisfy $l\le m^{1-\epsilon}$ for a common fixed $\epsilon>0$. Indeed $m\le N^{C+4}$ and $m/l\ge N^{\delta/4}$ at all such uses. Fix $D$ so large that an outer side of size $N^D$ suffices for the long side for these dimensions, and also for either outer side of an ordinary thin product with inner dimension $T$.

For each digit position $v$ choose a separate bit set $I_v$ of length $O_{D,\delta}(\log N)$. For each possible digit $u$ in that position assign a subset $L_{vu}\subset I_v$ of size $w=\lceil D\log_2 N\rceil$ such that
$$
 2^{|L_{vu}\cap L_{vu'}|}\le N^{\delta/8}\quad (u\ne u').
\tag{2}
$$
This can be done deterministically in $N^{O_{D,\delta}(1)}$ time. Take $|I_v|=M w$ for a sufficiently large fixed integer $M$. A uniform $w$-subset intersects any prescribed $w$-subset in at least $p=1+\lfloor(\delta/8)\log_2 N\rfloor$ places with probability at most $2^w M^{-p}$ by a union bound. Make this less than $N^{-2}$ and greedily enumerate all subsets for each digit.

Use the disjoint union $I=\bigsqcup_v I_v$, and put $D_d=\bigcup_v L_{v,d_v}$. Write $c$ for a bit string on $I$, $F=2^{|I|}$, $W=2^{hw}$. Thus $F,W$ are bounded by fixed powers of $N$ and $2^{|D_d|}=W$ for all $d$. Use the following one-to-one labeling of the output pairs by $(a_0,b_0,c,d)$.
$$
 a_d=(a_0,c|_{D_d}),\qquad b_d=(b_0,d,c|_{I\setminus D_d}).
$$
The lengths of the additional indices are $A_0=A/W$ and $B_0=BW/(RF)$. They are integers at least $N^D$ for $K$ sufficiently large. In particular
$$
 A_0 B_0 F R=AB .
\tag{3}
$$
All restrictions of bit strings are in a fixed order. The names $a_e,b_e$ will always refer to the same $a_0,b_0,c$ and the indicated digit word $e$.

## Summing the buckets

First form
$$
 U_{jst}(a_0,b_0,c)=\sum_{e\in[R]} P_{jst}(a_e)H_s(a_e,b_e).
$$
For fixed $a_0,c,s$, this is a matrix product with outer dimensions $NT,B_0$ and inner dimension $R$. The availability of the extra index $b_0$ here avoids any upper bound on the size of $D_e$. The ratio $NT/R$ is at least $N^{3\delta/4}/2$. Thus the long-side bound gives a cost of $\widetilde O(NT B_0)$ for each such product and the total is $\widetilde O(NA_0 B_0 F ST)\le\widetilde O(NAB)$.

Next form
$$
 Z_j(a_0,b_0,c,d)=\sum_{s,t} U_{jst}(a_0,b_0,c) Q_{jst}(b_d).
$$
For fixed $b_0,c,j$ this is a product with outer dimensions $A_0,R$ and inner dimension $ST$. The ratio $R/(ST)$ is at least $N^{\delta/4}$. Use the same long-side bound. This step also costs $\widetilde O(NAB)$ by (3). At $e=d$ the expansion of $Z$ gives (1). We must subtract
$$
 \sum_{e\ne d}\sum_s H_s(a_e,b_e)K_{jsde}(a_0,b_0,c),
 \qquad
 K_{jsde}=\sum_t P_{jst}(a_e)Q_{jst}(b_d).
\tag{4}
$$

## Subtracting the other terms

At each digit position $v$, partition the words into nodes by their prefix of length $v-1$. Each node consists of $m$ words and has $q\le N^{\delta/8}$ equally sized children. For each child take $d$ in that child and $e$ in the rest of the node. These choices over all children, nodes and levels partition the ordered pairs $d\ne e$.

For this child fix $c$ outside $L=L_{v,d_v}$, which is common to all $d$ of the child. The argument $b_d$ is independent of the bits $c|_L$. For every permitted $e$, the argument $a_e$ depends on those bits only through the restriction to $L\cap D_e$, a word with at most $N^{\delta/8}$ settings by (2). Call such a setting $z$.

For each $j,s,d,e,z$ compute the corresponding array $K_{jsde,z}(a_0,b_0)$ in (4) by a thin product on $A_0,B_0$ with inner dimension $T$. For fixed $a_0,b_0$, form a matrix with rows $(j,d)$ and columns $(s,e,z)$ containing these values. Multiply it by the matrix with rows $(s,e,z)$, columns $c|_L$, and entries
$$
 \mathbf1[c|_{L\cap D_e}=z] H_s(a_e,b_e).
$$
For the actual $c|_L$ the sum uses exactly its setting $z$ for each $e$. Thus the result is precisely the part of (4) assigned to this child.

The outer dimensions are $Nm/q$ and $2^w$ and the inner dimension is at most $SmN^{\delta/8}$. Their short-side ratio is at least $N^{3\delta/4}$. The product costs $\widetilde O((Nm/q)2^w)$ by the long-side bound. The cost of the thin products making its left arrays, aggregated over $a_0,b_0$, is at most $\widetilde O(A_0 B_0(Nm/q)SmN^{\delta/8})$, which fits since $SmN^{\delta/8}\le 2^w$. The right arrays fit by the same dimensional bounds. Summing over fixed restrictions outside $L$, then children and nodes, costs $\widetilde O(NA_0 B_0 F R)$ per level. There are only boundedly many levels. This proves the cost for (4) and hence (1).

Every schedule uses dimension data only. Repeated references, masks and array entries can be printed within these bounds by direct index calculations. The initial choice of subsets is absorbed by increasing $K$. There are a bounded number of product stages and sums of polynomial length, so exact dyadic lengths remain polylogarithmic. Cover bounded $N$ by the direct sum in (1).

## Arbitrarily many axes

We prove the general form
$$
 Y_j(x)=\sum_{s=1}^S H_s(x)\sum_{t=1}^T\prod_{i=1}^r P_{jst,i}(x_{-i})
 \tag{5}
$$
in $\widetilde O(NV)$, for sufficiently large $K=K(r,C,\delta)$. Here $x_{-i}$ omits $x_i$.

For $r=1$, sum the constant coefficients over $t$ and apply the long-side bound. For $r=2$ use (1). We prove the general step by induction. Write $x=(a,b,y)$ with the previous two axes and the remaining axes $y$. Denote the coefficients by $P_{jst}(a,y)$, $Q_{jst}(b,y)$ and $G_{jst,i}(a,b,y_{-i})$ for the remaining axes $i$. Use the previous choices of $R,h$ and digit sizes. Fix
$$
 \epsilon=\delta/(8(C+4)).
$$
In every application of the induction hypothesis the new number of outputs per cell $M$ is in $[N,N^{C+4}]$, and the new number of arbitrary tables is at most $M N^{-\delta/4}\le M^{1-\epsilon}$. The new inner length is at most $T\le M^C$. Take $D$ large enough for the previous requirements and also $D\ge(C+4)K(r-1,C,\epsilon)$. Increase $K$ to pay for this choice and to ensure $A_0,B_0$ and all remaining axes have length at least $N^D$.

In the first step form
$$
 U_{jst}(a_0,b_0,c,y)=\sum_e H_s(a_e,b_e,y)P_{jst}(a_e,y)
 \prod_i G_{jst,i}(a_e,b_e,y_{-i}).
$$
For fixed $a_0,c,s$ this is (5) on $r-1$ axes $(b_0,y)$, with output labels $(j,t)$, arbitrary tables indexed by $e$, and inner length one. The factor $P$ misses $b_0$ and each $G_i$ misses its respective coordinate of $y$. Since $R\le NT N^{-\delta/4}$ for large $N$, the induction hypothesis gives the required bound. Form $Z$ by the same long-side products for each $y$.

For the correction use the same subdivision by the first unequal digit. For each child now fix $a_0,b_0$ and $c$ outside $L$. The remaining axes are $(c|_L,y)$, again $r-1$ in total. Use (5) with output labels $(j,d)$, arbitrary tables indexed by $(s,e,z)$, and inner length $T$. These arbitrary tables are
$$
 H_s(a_e,b_e,y)\mathbf1[c|_{L\cap D_e}=z].
$$
The factor missing $c|_L$ is $P_{jst}(a_e,y) Q_{jst}(b_d,y)$ with $a_e$ evaluated at setting $z$. Each other factor is $G_{jst,i}(a_e,b_e,y_{-i})$ using the actual bits of $c$, which still misses coordinate $i$ of $y$. Thus its output is exactly the sum of the unwanted terms for the given child. The ratio of output labels to arbitrary tables is at least $N^{3\delta/4}$ as before. Applying the induction hypothesis and summing costs over the partition gives $\widetilde O(NV)$.

The input arrays for these inductive calls are obtained by copying and products of a bounded number of entries, at a cost linear in their sizes up to logarithms. Their sizes fit because in each call every coefficient array omits an axis of length at least $N^D$, and the number of arbitrary tables times $T$ is bounded by $N^{2C+5}$, taking $D\ge 2C+5$ throughout. This proves (5).

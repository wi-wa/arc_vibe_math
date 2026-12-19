# STATEMENT

**Lemma 65.** Let $S$ be a finite set of distinct nonzero vectors in a finite binary vector space $E$. Write $\chi_s(x)=(-1)^{s\cdot x}$ for the corresponding characters on its dual, with $x$ uniform. All ranks and subspaces below use the binary field. Absolute constants denoted by $c,C>0$ may change between displays.

For a positive integer $t$ consider the following property. For every subspace $W\subseteq E$ the number of elements lost on projecting $S$ into $E/W$, discarding zero and merging duplicates, is at most
$$
 t\dim W. \tag{1}
$$
From any initial set of $s$ vectors one can reach (1) by quotienting a single subspace of dimension at most $s/t$. Indeed repeatedly quotient by a subspace violating (1). The successive dimensions add, and the losses telescope. Property (1) passes to subsets.

There is an absolute $\gamma\in(0,1/100)$ with the following property for all sufficiently large $N$. Put
$$
 t=\lceil N^\gamma\rceil,\qquad a=\lceil N^{2-\gamma}\rceil.
$$
Suppose $|S|\le N^{2+\gamma}$ and (1) holds. If at least $a$ of the real coefficients in $P(x)=\sum_{s\in S} c_s\chi_s(x)$ have modulus at least $w>0$, then
$$
 \sup_{b\in\mathbb R}\mathbb P\{|P(x)-b|\le w\}\le C N^{-\gamma}. \tag{2}
$$

# PROOF

## Binary differences

Identify the dual of $E$ with a binary cube and choose $d$ independent uniform shifts $h_1,\ldots,h_d$ there. For a complex function $G$ on the input, one has
$$
 |\mathbb E G|^{2^d}\le
 \mathbb E_{h_1,\ldots,h_d}\mathbb E_x
 \prod_{\omega\in\{0,1\}^d}\mathcal C^{|\omega|}G\left(x+\sum_j\omega_j h_j\right), \tag{D}
$$
where $\mathcal C$ denotes conjugation. This follows by iteration from $|\mathbb E G|^2=\mathbb E_{h}\mathbb E_x G(x)\overline{G(x+h)}$ and Jensen's inequality.

## Independent groups and concentration

A finite list of nonzero binary vectors in which each sublist of size $u$ has rank at least $u/t$ can be partitioned into $t$ linearly independent groups. For a direct proof replace vector $v_i$ by the subspace $U_i$ spanned by its $t$ separate placements in a direct sum of $t$ copies of the ambient space. Every sum of a subfamily of these spaces has dimension at least the number of spaces in that subfamily. Under this condition independent representatives $u_i\in U_i$ exist. Induct on the number of spaces. If a nonempty proper subfamily gives equality, first solve within it, then solve for the remaining spaces in the quotient by its sum. The dimension condition in the quotient follows from that on the original family with the equality subfamily adjoined. Otherwise choose a nonzero representative for the last space and pass to the quotient by its line, where all conditions still hold by strict inequality. The single-space case is immediate. Now expand a nonzero minor of the chosen representatives multilinearly. Some term consisting of separate placements is nonzero, giving the asserted partition.

Condition (1) implies this partition property for $S$ by taking $W$ to be the span of a sublist. It also implies it for any list of differences
$$
 a_i+b_i,\qquad a_i\in A,\quad b_i\in B,\quad
 A,B\subseteq S,\quad A\cap B=\varnothing,
$$
provided the $a_i$ are distinct. Indeed, quotienting by the span of any sublist identifies every corresponding $a_i$ with an element of $B$, losing at least the size of the sublist.

We will use the following consequence of independence within groups. Let $I_i$ have common Bernoulli marginal $p$ and admit a partition into $t$ groups of mutually independent variables within each group. For weights $w_i\in[0,A]$, $A>0$, let $Y=\sum_i w_i I_i$ and $\mu=\mathbb E Y$. For every real $u$,
$$
 \mathbb E e^{uY}\le \exp\left(\frac{\mu}{tA}(e^{utA}-1)\right).
$$
This follows by Hölder across groups, independence within each group, $1+x\le e^x$ and convexity of $e^{utw}$ in $w\in[0,A]$. Consequently
$$
 \mathbb P\{Y<\mu/2\}\le e^{-c\mu/(tA)},\qquad
 \mathbb P\{Y>(1+\delta)\mu+v\}\le e^{-c_\delta v/(tA)}
 \quad(\delta>0,\ v\ge0) . \tag{3}
$$
Use $utA=-1$ and a sufficiently small positive $utA$ in the two cases. These estimates apply to the tests $I_s=1_{h(s)=1}$ for a uniform random linear functional $h$ on $E$. They also apply when a fixed number of independent such functionals must all give one.

## Rank supplied by a second independent set

For a random linear functional $h$, use $T^+=\{s\in T:h(s)=1\}$ for any subset $T\subseteq S$.

**Rank gain.** Let $A,B\subseteq S$ be disjoint, with each set linearly independent, and write $u=|A|$. Then
$$
 \operatorname{rank}(B^+\cup A^+)\ge |B^+|+c u \tag{4}
$$
except with probability at most $C\exp(-cu/t)$.

First consider the rank of $A$ modulo $\operatorname{span} B$. If it is at least $u/10$, at least $u/10$ columns can be chosen independent modulo this span. Their tests are independent, so (3) proves (4). Otherwise transfer such a basis modulo the span from $A$ to $B$. This costs less than $u/10$ elements of $A$ and can only increase the right side's first term while leaving the union unchanged. It therefore suffices, with adjusted constants, to prove (4) when $A\subseteq\operatorname{span} B$.

Use $B$ as coordinate basis on its span and write $M$ for the matrix of columns $a\in A$. We claim that there exist a set of columns $J$ of size at least $c u$ and two disjoint row sets $R,C$ such that
* $M_{R,J}$ is square invertible, and
* the columns of $M_{C,J}$ can be partitioned into $t$ independent groups.

Indeed let $k$ be maximal such that the same $k$ columns $J_0$ admit two disjoint row sets $R_0,C_0$ on which the two square submatrices are invertible. If $k\ge u/20$ the claim follows directly. Otherwise let $W$ be spanned by the $k$ columns and the basis vectors in rows $R_0\cup C_0$, of dimension at most $3k$. For each $a\in A\setminus W$ subtract a linear combination of $J_0$ to clear $R_0$, and separately do the same to clear $C_0$. Both residual columns have nonempty support outside $R_0\cup C_0$ since $a\notin W$. If one could choose distinct rows outside the union at which the respective residuals are nonzero, adjoining the column $a$ and one new row to each submatrix would increase $k$. Thus both outside supports are the same singleton $i(a)$. In particular
$$
 a=e_{i(a)}+w_a,\qquad 0\ne w_a\in W .
$$
Nonvanishing follows from disjointness of $A,B$. There are at least $u-\dim W$ distinct indices $i(a)$ because all of $A$ lies in the span of $W$ and these basis vectors.

Take a pivot set $C$ of $\dim W$ rows giving an injective projection of $W$. Choose one column for each distinct $i(a)$ outside $C$, giving at least $u-2\dim W$ columns. Restricted to rows outside $C$ they have rank at least $u-3\dim W$, since replacing them by the respective distinct basis vectors changes the matrix by rank at most $\dim W$. Choose that many independent columns $J$ and pivot rows $R$ outside $C$. Their projections to $C$ are the images of $w_a=a+e_{i(a)}$ under an injective map on $W$. The difference property following (1) gives the required partition. This proves the claim.

To finish (4), the random functional on $B$ is given by independent bits. At least $|J|/4$ rows of $R$ have bit zero except with probability $e^{-c|J|}$ by (3). Condition on the bits outside $C$. The columns of $M_{R,J}$ restricted to these zero rows have rank equal to the number of such rows, so select an independent set of that size there. The tests on the selected columns have independent fair marginals within each of $t$ groups by the condition on $M_{C,J}$, even with the fixed contributions from outside $C$. By (3), at least $|J|/16$ of those independent columns pass except with probability at most $e^{-c|J|/t}$. On the zero rows all columns of $B^+$ vanish. Hence the passing columns supply the extra rank in (4).

## A potential for successive cuts

Suppose we have a distribution on linearly independent subsets of $S$ with inclusion probabilities $p_s\ge1/t$. Such a distribution exists by choosing a uniform one of the $t$ groups above, with empty groups allowed. Define
$$
 F=\sum_{s\in S}(p_s^{-1}-1).
$$
Always $|S|-\operatorname{rank} S\le\sum_s(1-p_s)\le F$, since the expected size of the random independent set is at most the rank.

**Potential decay.** For any $v\ge1$, except with probability at most $C(1+|S|)^2 e^{-cv/t^3}$ over $h$, there is a distribution on independent subsets of $S^+$ with all its marginals at least $1/t$ and potential satisfying
$$
 F^+\le (1/2-c) F+C v. \tag{5}
$$

Sample $B,B'$ independently from the given distribution and put $A=B'\setminus B$. Starting from $B^+$ greedily add columns of $A^+$ in decreasing order of $w_s=p_s^{-2}$ whenever they increase rank. Denote the added set by $J_h$. For these fixed $B,B'$, use (4) on every prefix of $A$ in that order with length at least $u_0=\lceil v/t^2\rceil$. The number greedily added on each prefix equals its rank gain. Except with probability at most $C |S| e^{-cu_0/t}$, every such gain is at least a fixed positive fraction of the prefix length. On this event
$$
 \sum_{s\in J_h} w_s\ge c\sum_{s\in A}w_s-Cv. \tag{6}
$$
Indeed integrate the prefix bounds over the level sets of $w_s\in[0,t^2]$. The discarded prefix lengths are strictly less than $u_0$, hence less than or equal to $v/t^2$.

For fixed $h$ average over $B,B'$ and write $q_s(h)=\mathbb P_{B,B'}\{s\in J_h\}$. If $v\ge |S| t^2$, (6) with a large enough error constant holds unconditionally. Otherwise by Markov's inequality, except on a set of $h$ of probability at most $C |S|^2 t^2 v^{-1}e^{-cu_0/t}$ the exceptional probability over $B,B'$ is at most $v/(|S|t^2)$. If $v\ge t^2$ this is bounded in $h$ by $C |S|^2 e^{-cv/t^3}$. For $v<t^2$ the exceptional probability bound for (5) is at least one by choosing $C$ large, so only $v\ge t^2$ needs consideration. Since the total weight is at most $|S| t^2$, averaging (6) now gives
$$
 \sum_{s\in S^+} q_s(h) p_s^{-2}\ge
 c\sum_{s\in S}p_s(1-p_s)p_s^{-2}-Cv=cF-Cv. \tag{7}
$$

The new distribution is that of $B^+\cup J_h$ for fixed $h$. Its marginals on $S^+$ are $p_s+q_s(h)$ with $0\le q_s(h)\le p_s$ since $J_h\subseteq B'$. Therefore
$$
 F^+\le\sum_{s\in S^+}(p_s^{-1}-1)
       -\tfrac12\sum_{s\in S^+}q_s(h)p_s^{-2}.
$$
The first sum has expectation $F/2$ and weights at most $t$. By (3) it is at most $(1/2+c')F+v$ except with probability at most $e^{-c''v/t^2}$, for any fixed $c'>0$ and suitable $c''>0$. Take $c'$ small enough relative to (7), proving (5).

For $d$ successive independent tests let $L=2^d$ and let $S_*$ denote the elements passing all of them. Property (1) still holds at each step. Iterating (5), using initially $F\le t|S|$, gives absolute constants $\rho,c,C>0$ such that
$$
 |S_*|-\operatorname{rank} S_*\le t |S| L^{-1-\rho}+Cv \tag{8}
$$
except with probability at most $C d (1+|S|)^2 e^{-cv/t^3}$. Here $2^{-1-\rho}=1/2-c$ with the constant in (5) decreased if necessary.

## Small intervals

Choose $0<\gamma<\min(1/100,\rho/64)$ and the parameters of the statement. Use $d=\lfloor(\log_2 N)/8\rfloor$, $L=2^d$ and $v=N^{1/2}$. Then the right side of (8) is $o(a/L)$ since $t|S|L^{-\rho}/a=O(N^{3\gamma-\rho/8})$ and $Lv/a=o(1)$. The failure probability in (8) is $e^{-\Omega(N^{0.4})}$.

For a fixed real $u$ define
$$
 A_u=\{s\in S: |c_s|\ge w,\quad
        \operatorname{dist}(L u c_s,(\pi/2)\mathbb Z)\ge N^{-\gamma}\}.
$$
For uniform $u\in[-1/w,1/w]$, the probability of omitting a given label with $|c_s|\ge w$ is at most $C N^{-\gamma}$ by counting the short intervals in an interval of length at least $2L$. Thus except on a set of relative measure $O(N^{-\gamma})$, at least $a/2$ labels belong to $A_u$, by applying Markov's inequality to any $a$ of the large coefficients.

Fix such a $u$. Applying (D) to the characteristic function gives
$$
 |\mathbb E e^{iuP}|^L\le
 \mathbb E_{h_1,\ldots,h_d}
 \left|\mathbb E_x \exp\left(iLu\sum_{s\in S_*} c_s\chi_s(x)\right)\right| . \tag{9}
$$
Indeed each alternating character sum is $L\chi_s(x)$ if all tests give one, and zero otherwise. In addition to (8), by (3) we have $|A_u\cap S_*|\ge a/(4L)$ except with probability $\exp(-ca/(Lt))$. On these two events choose a basis of $S_*$ from its labels. All but $o(a/L)$ labels of $S_*$ belong to that basis. Its character values are independent uniform signs. The exponential of the remaining terms is a function of modulus one of at most $o(a/L)$ parities of the basis signs.

For clarity, if $b_j$ are independent signs and $g$ has modulus at most one and is a function of $r'$ parities of them, there is a coordinate set $J$ of size at most $r'$ with
$$
 \left|\mathbb E g(b)e^{i\sum_j \theta_j b_j}\right|\le
 \prod_{j\notin J}\max(|\cos\theta_j|,|\sin\theta_j|).
$$
Take $J$ to be pivot coordinates of the parity span in the Fourier basis. By Cauchy–Schwarz and Parseval the square of the left side is at most the sum over that span of products of $\cos^2\theta_j$ or $\sin^2\theta_j$ according to each frequency bit. Bound the factors outside $J$ by their maxima and sum over all distinct bit patterns on $J$ using $\cos^2+\sin^2=1$.

Applying this bound inside (9), at least $a/(8L)$ basis signs outside the pivot set satisfy the separation defining $A_u$. Each of their factors is at most $\exp(-c N^{-2\gamma})$. Thus
$$
 |\mathbb E e^{iuP}|^L\le
 e^{-cN^{-2\gamma}a/L}+e^{-cN^{0.4}}+e^{-ca/(Lt)} .
$$
Taking the $L$-th root gives $o(N^{-\gamma})$. Integrating over $u$ including the earlier exceptional set proves (2), since
$$
 \mathbb P\{|P-b|\le w\}\le C w\int_{-1/w}^{1/w}|\mathbb E e^{iuP}|\,du .
$$
For the last inequality use the nonnegative function $[\sin((P-b)/(2w))/((P-b)/(2w))]^2$, bounded below by a positive constant on this event. It is the characteristic function at $P-b$ of the difference of two independent uniforms on $[-1/(2w),1/(2w)]$, whose density is at most $w$ and supported on the displayed interval.

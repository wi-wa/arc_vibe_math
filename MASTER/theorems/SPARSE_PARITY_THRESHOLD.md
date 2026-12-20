# STATEMENT

**Theorem 39.** Let $U=(N\sqrt q)^{-1}\sum_{i,j,h} B_{ij}X_{jh}Z_{ih}$ for the independent uniform signs of [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]], where $\sqrt N\le q\le N$.

There is an absolute $\epsilon>0$ such that for any set $S$ of at most $N^{2+\epsilon}$ parity characters of these signs and any real coefficients,
$$
 \boxed{\quad
 \left|\mathbb E U\operatorname{sgn}\left(c_0+\sum_{s\in S}c_s\chi_s\right)\right|
 =O(N^{-\epsilon}).\quad} \tag{1}
$$
Either fixed convention at zero is allowed. In particular the precision, magnitude and separation of the coefficients are unrestricted. The threshold and the choice of parities need no uniform description.

The conclusion extends to the product of any fixed number of such thresholds, with the same exponent. It therefore applies to any bounded function of a fixed number of such thresholds by Fourier expansion. This is a restricted circuit result toward [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]]. The general circuit case remains open.

# PROOF

## Anticoncentration

Let $S$ be a finite set of distinct nonzero vectors in a finite binary vector space $E$. Write $\chi_s(x)=(-1)^{s\cdot x}$ for the corresponding characters on its dual, with $x$ uniform. All ranks and subspaces below use the binary field. Absolute constants denoted by $c,C>0$ may change between displays.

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

### Binary differences

Identify the dual of $E$ with a binary cube and choose $d$ independent uniform shifts $h_1,\ldots,h_d$ there. For a complex function $G$ on the input, one has
$$
 |\mathbb E G|^{2^d}\le
 \mathbb E_{h_1,\ldots,h_d}\mathbb E_x
 \prod_{\omega\in\{0,1\}^d}\mathcal C^{|\omega|}G\left(x+\sum_j\omega_j h_j\right), \tag{D}
$$
where $\mathcal C$ denotes conjugation. This follows by iteration from $|\mathbb E G|^2=\mathbb E_{h}\mathbb E_x G(x)\overline{G(x+h)}$ and Jensen's inequality.

### Independent groups and concentration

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

### Rank supplied by a second independent set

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

### A potential for successive cuts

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

### Small intervals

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

## Adaptive phases

Use $D=N^2$, $M=Dq$, $\sqrt N\le q\le N$, and independent uniform signs $B_{ij},X_{jh},Z_{ih}$. Choose any fixed set $F\subseteq[N]^2$ and define
$$
 U_F=\frac1{\sqrt M}\sum_{ij\in F,\ h\le q} B_{ij}X_{jh}Z_{ih}.
$$
Use the inputs $B_F=(B_{ij}:ij\in F)$, $X,Z$ and an arbitrary additional independent uniform bit vector $w$. Write $Y=(X,Z,w)$.

Fix $0<\gamma<1/100$. Suppose
$$
 f=\exp\left(i\sum_{s\in S} c_s\chi_s\right),\qquad |S|\le N^{2+\gamma/16},
$$
with real coefficients and fixed parity characters on all these inputs. Suppose $|g|\le1$ and, for every value $y$ of $Y$, $g(\cdot,y)$ is a function of at most $C_0 N^{2-\gamma}$ parities of $B_F$. Here $C_0>0$ is fixed. Both the list and the function on its answers may depend arbitrarily on $y$.

For every fixed even positive integer $p$, for sufficiently large $N$ one has
$$
 \left\|\mathbb E_{B_F}[g f U_F\mid Y]\right\|_{L^p(Y)}
 \le 2 N^{-\gamma/64}. \tag{1}
$$
In particular a polynomial list of such conditional expectations, uniformly over all choices for its members, has expected maximum modulus $O(N^{-\gamma/128})$. Indeed for a list of size at most $N^C$ take an even $p\ge128C/\gamma$ and bound the maximum by the $\ell^p$ norm.

The formulation allows conditioning on fixed parity observations of the full $B$ matrix. For their binary span choose pivot coordinates $[N]^2\setminus F$ of size equal to the rank. The independent values of a basis of the observations can be taken as $w$. The other bits $B_F$ remain independent uniform, and the omitted bits are linear functions of $w$ and the free bits in binary coordinates. Any original parity is still a parity on the new inputs. Removing the omitted terms of the triangle sum costs $\sqrt{1-|F|/D}$ in $L^2$ by orthogonality.

### Replication and differences

Use $p$ independent copies $B_F^{(\ell)}$ sharing $Y$. Let $U_\ell$ denote their respective $U_F$ and put $H=\prod_{\ell\le p} H_\ell$, where $H_\ell=g f$ on its copy for $\ell\le p/2$ and its complex conjugate on the others. Then
$$
 \left\|\mathbb E_{B_F}[g f U_F\mid Y]\right\|_{L^p(Y)}^p
 = \mathbb E H\prod_{\ell=1}^p U_\ell . \tag{2}
$$
Use
$$
 d=\lceil (\gamma/4)\log_2 N\rceil,\quad L=2^d,\quad
 \eta=N^{-\gamma/8},\quad R=N^{\gamma/64}.
$$
We prove
$$
 \left|e^{-\frac{|F|}{2D}\sum_\ell z_\ell^2}
 \mathbb E H\exp\left(\sum_\ell z_\ell U_\ell\right)\right|\le 1+o(1)
 \quad (|z_\ell|\le R). \tag{3}
$$
The coefficient of $z_1\cdots z_p$ in the entire function inside the modulus equals (2) because the normalizing factor has no term of degree one in any variable. Cauchy's estimate on these circles bounds (2) by $(1+o(1))R^{-p}$, proving (1).

Let $z_\ell=y_\ell+i x_\ell$ with $y_\ell,x_\ell$ real. Apply (D) of [[SPARSE_PARITY_THRESHOLD#Anticoncentration|Anticoncentration]] with $d$ uniform independent binary shifts on the entire replicated input, including $Y$. Write $\Phi$ for the random linear map of frequency labels to their $d$ shift bits, and $0,1$ for the all-zero and all-one words. For
$$
 s_{ijh\ell}=e_{B^{(\ell)}_{ij}}+e_{X_{jh}}+e_{Z_{ih}}
$$
put
$$
 K_{ij\ell}^a=\sum_{h:\Phi(s_{ijh\ell})=a}X_{jh}Z_{ih},\qquad
 n_{ij\ell}^a=\#\{h:\Phi(s_{ijh\ell})=a\},\qquad a=0,1.
$$
The ordinary sum of a character on the cube survives at hash zero, and its alternating sum at hash one. Thus
$$
 \left|\mathbb E H e^{\sum z_\ell U_\ell}\right|^L\le
 \mathbb E_{\Phi,Y}\left|\mathbb E_{B_F^{(1)},\ldots,B_F^{(p)}}
 G\exp\left(\sum_{ij\in F,\ell}u_{ij\ell}B_{ij}^{(\ell)}\right)\right|,
 \qquad u_{ij\ell}=\frac L{\sqrt M}(y_\ell K_{ij\ell}^0+i x_\ell K_{ij\ell}^1). \tag{4}
$$
Here $G$ is the product of the shifted $H$ values with the alternating conjugations. Given $\Phi,Y$, $G$ has modulus at most one and is a function of the following parities of the replicated free bits.

1. From the phases only the projections of the at most $p|S|$ original phase labels with hash one are needed.
2. In each copy at each vertex, the list for $g$ is chosen by the shifted value of $Y$, already fixed. Hence these factors need at most $C_0pL N^{2-\gamma}$ further parities altogether.

Call $\Phi$ good if the first set has rank at most $\eta D$ and
$$
 (1-\eta)q/L\le n_{ij\ell}^a\le(1+\eta)q/L
$$
for all the counts. The probability of failure is $\exp(-\Omega(N^{0.4}))$. Indeed the counts are individually $\operatorname{Bin}(q,1/L)$ by conditioning on the free-bit hash. Use the Chernoff bound and a union bound over at most $2pD$ counts. If the first rank bound fails there are $b=\lceil\eta D\rceil$ linearly independent original labels all having hash one. Their hashes are independent and uniform. The failure probability for this bound is at most
$$
 \binom{p|S|}{b} L^{-b}\le
 (e p |S|/(bL))^b\le (e p N^{-\gamma/16})^b.
$$
For good $\Phi$ the total rank needed for $G$ is thus at most $2\eta D$ for large $N$.

### The adaptive pivot set

For each $\Phi,Y$ pick pivot coordinates $P$ of the above parity span on the free bits. Write $j'$ for the triple $ij\ell$. Cauchy–Schwarz and Parseval on the span give for the square of the inner absolute value in (4) the upper bound
$$
 \prod_{j'\notin P}|\cosh u_{j'}|^2
 \prod_{j'\in P}\cosh(2\operatorname{Re} u_{j'}).
$$
Indeed the Fourier coefficients of $\exp(uB)$ for a single sign are $\cosh u,\sinh u$. Outside $P$ use $|\cosh u|\ge|\sinh u|$ and on $P$ sum over distinct binary patterns using $|\cosh u|^2+|\sinh u|^2=\cosh(2\operatorname{Re}u)$. The bound $|u_{j'}|\le 2LR q/\sqrt M=O(N^{-0.49})$ ensures the inequality outside $P$. By Taylor expansion the inner absolute value in (4) is bounded by $e^{T_0+T_1}$, where
$$
 \begin{aligned}
 T_0&=\frac{L^2}{2M}\sum_{ij\in F,\ell}
 \Big[y_\ell^2(1+C N^{-0.98})(K_{ij\ell}^0)^2
  +x_\ell^2(-1+C N^{-0.98})(K_{ij\ell}^1)^2\Big],\\
 T_1&=\frac{L^2 R^2}{2M}\sum_{j'\in P,\ a=0,1}(K_{j'}^a)^2 .
 \end{aligned} \tag{5}
$$
The pivot set may depend on every $X,Z$ value, so its contribution needs a uniform bound. For good $\Phi$, put $A=C_1(q/L)\ln N$ with a sufficiently large absolute $C_1$. Then
$$
 T_1\le C L R^2\eta\ln N+T_2,\qquad
 T_2=\frac{L^2 R^2}{2M}\sum_{j',a}
   (K_{j'}^a)^2 1_{(K_{j'}^a)^2>A}. \tag{6}
$$
This uses only $|P|\le2\eta D$ and the pointwise inequality $u\le A+u1_{u>A}$ for $u\ge0$.

### Exponential moments

Condition on $\Phi,X$. Each $K_{j'}^a$ is a sum of $n_{j'}^a$ independent signs with fixed sign multipliers. Thus $\mathbb E_Z(K_{j'}^a)^2=n_{j'}^a$ and $\|(K_{j'}^a)^2\|_{L^r(Z)}\le C r q$ for $r\ge1$ by the subgaussian sign tail. For good directions the same tail with $n_{j'}^a\le 2q/L$ gives
$$
 \mathbb E_Z (K_{j'}^a)^2 1_{(K_{j'}^a)^2>A}\le (q/L) N^{-10}
$$
by integrating the tail and choosing $C_1$ sufficiently large. Therefore
$$
 \mathbb E_Z(T_0+T_2)\le
 \frac{L |F|}{2D}\sum_\ell (y_\ell^2-x_\ell^2)
 +O_p(LR^2\eta)
$$
for good directions.

The rows in $i$ of $T_0+T_2$ are independent given $\Phi,X$ because they use disjoint rows of $Z$, including across copies with shared $Z$. For any one centered row $T_i$, the triangle inequality gives
$$
 \|T_i\|_{L^r(Z)}\le C_p r L^2 R^2/N .
$$
Expanding its exponential and using $r!\ge(r/e)^r$ bounds its exponential moment by $\exp(O_p(L^4 R^4/N^2))$ since $L^2 R^2/N=o(1)$. Multiplying over the rows and using (6) gives
$$
 \mathbb E_Z e^{T_0+T_1}\le
 \exp\left(\frac{L|F|}{2D}\sum_\ell\operatorname{Re} z_\ell^2+
 O_p(LR^2\eta\ln N+L^4 R^4/N)\right)
$$
uniformly in $w$ and good $\Phi,X$. For bad directions use in (5) the crude upper bound on $T_0+T_1$ given by $C L^2 R^2 M^{-1}\sum_{j',a}(K_{j'}^a)^2$. The same moment argument gives an exponential moment at most $\exp(O_p(L^2 R^2))$. Its contribution after multiplying by the bad-direction probability is $\exp(-\Omega(N^{0.4}))$, negligible even at the most negative exponent $-O_p(LR^2)$ for the good-direction bound. Apply (4) and take the $L$-th root. Since $R^2\eta\ln N+L^3 R^4/N=o(1)$, (3) follows.

## Thresholds on sparse parity sums

### Integer representation

For a single threshold first make the inequalities strict by a tiny shift of the constant, using the specified convention at zero. Include the constant character in the support and merge repetitions. Write $s$ for the resulting cardinality and $Y(x)$ for the length-$s$ sign vector of character values on input $x$. The specified sign $f$ admits an integer coefficient vector $c$ such that
$$
 P(x)=\langle c,Y(x)\rangle,\qquad
 f(x) P(x)\ge1,\qquad \max_i |c_i|\le s^{s/2}. \tag{2}
$$
Indeed the inequalities $f(x)\langle c,Y(x)\rangle\ge1$ are feasible by scaling. Their normal vectors span $\mathbb R^s$ by orthogonality of the distinct characters. One can make $s$ independent inequalities tight. If the tight normals fail to span, move along a nonzero direction perpendicular to them, choosing a sign which decreases at least one of the other left sides, until a further independent inequality is tight. At the end solve the independent system by Cramer's rule and multiply the solution by the modulus of the nonzero integer determinant. The determinant bound for matrices with sign entries gives (2).

### Conditioning and the choice of scale

Use the absolute $\gamma\in(0,1/100)$ of [[SPARSE_PARITY_THRESHOLD#Anticoncentration|Anticoncentration]] and take $\epsilon=\gamma/256$. In the frequency space of all the input signs choose a subspace $V$ with
$$
 \dim V\le s/\lceil N^\gamma\rceil
$$
so that after projecting the labels of $P$ to the quotient by $V$, merging repetitions and discarding zero, property (1) of “Anticoncentration” holds for $t=\lceil N^\gamma\rceil$. The greedy quotient construction there gives such a $V$.

Condition on all parity values in $V$, denoting their joint value by $v$. This leaves the uniform law on an affine space whose dual labels are the quotient frequencies. Choose an original representative $r$ for each distinct nonzero quotient label. The polynomial $P$ on that coset has the form
$$
 P=b(v)+\sum_r d_r(v)\chi_r .
$$
The coefficients are integer signed sums of the coefficients in (2), hence have modulus at most $s^{1+s/2}$. Identifying the affine space with a binary vector space changes only fixed signs in this expression.

Let $a=\lceil N^{2-\gamma}\rceil$. If fewer than $a$ nonconstant coefficients are nonzero, $f$ is already determined by $v$ and fewer than $a$ additional parities chosen using $v$. In the other case choose a positive dyadic integer $w=w(v)$ such that the $a$-th largest $|d_r(v)|$ is in $[w,2w)$. There are at most $O(s\log(2s))$ possible scales by (2). By (2) of [[SPARSE_PARITY_THRESHOLD#Anticoncentration|Anticoncentration]],
$$
 \mathbb P\{|P|\le w\mid v\}\le C N^{-\gamma}. \tag{3}
$$
The support bound required there holds since $s\le N^{2+\epsilon}+1$.

For this choice of $w$, write
$$
 H=b(v)+\sum_{r:\ |d_r(v)|\ge 2w} d_r(v)\chi_r,\qquad T=P-H .
$$
The sum in $H$ uses fewer than $a$ parities. Also $|T|\le2s w$. Let $H'$ be $H$ clipped to $[-4s w,4s w]$. Then $P'=T+H'$ has the same sign as $P$, $|P'|\le6s w$, and $|P'|>w$ whenever $|P|>w$.

### Fourier approximation with a polynomial list of scales

On the circle $\mathbb R/\mathbb Z$ use the function $l(u)=\operatorname{sgn}(\sin(2\pi u))$, with arbitrary values of modulus at most one at its discontinuities. Let $l_J$ be its convolution with the Fejér kernel of order $J=\lceil N^{10}\rceil$,
$$
 F_J(u)=\frac1J\left|\sum_{j=0}^{J-1}e^{2\pi i j u}\right|^2.
$$
This kernel is nonnegative of integral one and at distance $z>0$ from the nearest integer is bounded by $C/(J z^2)$. Thus $|l_J|\le1$, and the error at distance at least $\delta$ from the discontinuities is at most $C/(J\delta)$. The polynomial $l_J=\sum_{|k|<J}b_k e^{2\pi iku}$ satisfies
$$
 \sum_k |b_k|\le C\ln(2J)
$$
by integrating the two constant pieces of $l$ to bound its nonzero Fourier coefficients by $C/|k|$ and using the kernel's coefficients of modulus at most one.

Define $f'$ to be the original $f$ when fewer than $a$ coefficients are nonzero, and otherwise
$$
 f'=l_J(P'/(16s w)).
$$
Here $|P'|/(16s w)\le3/8$, and the distance from any discontinuity is at least $1/(16s)$ if $|P|>w$. Thus $|f'|\le1$ and (3) gives
$$
 \|f'-f\|_2\le O(N^{-\gamma/2}+s/J). \tag{4}
$$
There is a special symbol $*$ for the branch with fewer than $a$ nonzero coefficients. In the other branches the expansion is
$$
 f'=\sum_{|k|<J} b_k\,
 \exp\left(\frac{2\pi i k P}{16s w}\right)
 \exp\left(\frac{2\pi i k(H'-H)}{16s w}\right). \tag{5}
$$
For each fixed $w,k$ the first phase is a sparse parity phase on the original fixed support. The second factor is an arbitrary bounded function of $v$ and fewer than $a$ further parities selected by $v$. The special branch has the latter form with first phase one. Formula (5) only uses the list for the scale selected on the current coset.

### Applying the conditional moment bound

Let $V_B$ be the projection of $V$ to the frequency space of $B$. Choose a pivot set for $V_B$ and let $F$ be the complementary coordinates of $B$. As in [[SPARSE_PARITY_THRESHOLD#Adaptive phases|Adaptive phases]], take as independent data $Y_0$ all of $X,Z$ and the values of a basis of the $B$ parities in $V_B$. These data determine $v$ and the choice of scale. The free bits $B_F$ are uniform independently of $Y_0$. We have
$$
 \|U-U_F\|_2=\sqrt{1-|F|/N^2}\le \sqrt{(\dim V)/N^2}
 =O(N^{-(\gamma-\epsilon)/2}).
$$

For every $w,k$ define $G_{w,k}(Y_0)$ to be the conditional expectation given $Y_0$ of $U_F$ times the two exponential factors in (5). Set the second factor to zero on data for which this scale is not chosen. The definition of $G_*$ uses $U_F$ times $f$ on the special branch and zero otherwise. The list of these functions has polynomial size. The fixed support of each first phase has cardinality at most $N^{2+\gamma/16}$ for large $N$, and all its labels remain parities after substitution for pivot coordinates. For fixed $Y_0$ the second factor depends on at most $a\le2N^{2-\gamma}$ parities of the free bits, with analogous dependence in the special branch. By (1) of [[SPARSE_PARITY_THRESHOLD#Adaptive phases|Adaptive phases]] and its polynomial-list consequence,
$$
 \mathbb E_{Y_0} \max_{w,k,*} |G_{w,k}(Y_0)|=O(N^{-\gamma/128}).
$$
At each value of $Y_0$ only one scale is used. Hence the sum of absolute Fourier coefficients for that scale gives
$$
 |\mathbb E U_F f'|\le O(\ln(2J) N^{-\gamma/128}).
$$
Combining with (4), $\|U\|_2=1$ and the omitted-coordinate error proves (1).

### Products of a fixed number of thresholds

For $m_0$ thresholds with $m_0$ fixed, take the union of their supports, still of size at most $m_0(N^{2+\epsilon}+1)$. Choose $V$ for this union, and perform the scale selection and approximation separately on each polynomial using this common quotient. Property (1) of [[SPARSE_PARITY_THRESHOLD#Anticoncentration|Anticoncentration]] passes to subsets. In this version choose the heavy count $a=\lceil N^{2-\gamma}\rceil$ in each polynomial as before. The combined masks need at most $m_0a$ free-bit parities. “Adaptive phases” permits this with $C_0=2m_0$. The product of the fixed phases is a single phase on the union of supports. The joint list of scales and frequencies still has polynomial size. The new Fourier cost is $O_{m_0}((\ln N)^{m_0})$ and the approximation error is at most the sum of the individual errors by telescoping the bounded factors. The same proof gives (1) with an implied constant depending on $m_0$.

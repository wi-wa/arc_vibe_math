# STATEMENT

**Theorem 36.** Assume a positive answer to [[IS_ADVICE_ENOUGH|Question 8]] for inputs-only training. There exists a fixed rational $\theta>0$ such that, with
$$
 q(N)=\lceil N^{1/2+\theta}\rceil,
$$
one can estimate the normalized **signed** triangle sum $U$ in [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]] to arbitrarily small fixed mean squared error with $O(N^2)$ edges and printing time. Furthermore, at this same $q$, for every fixed $F>0$ there is an algorithm of cost $N^2(1+\ln N)^{O_F(1)}$ for the [[GAUSSIAN_TRACE_PROBLEM|Gaussian trace problem]] with mean squared error $O_F((1+\ln N)^{-F})$.

In particular [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] implies a negative answer to Question 8, even for inputs-only training. By [[RELATIONS|Theorem 17(c)]] this also gives
$$
 \text{Conjecture 5}\ \Longrightarrow\
 \text{negative answer to Question 8}\ \Longrightarrow\
 \text{Conjectures 6 and 7}.
$$

# PROOF

## Indexed batches

Assume every inputs-only admissible architecture has a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|sublogarithmic error sum]] for some estimator. There is a finite $A\ge 1$ with the following property. Let $N$ index a uniformly printed family of Boolean sign circuits
$$
 H_N(c,w,x),\quad 0\le c<K,\qquad
 K\text{ a power of four},\qquad \log_2 K\le u .
$$
Let $s\ge N$ bound the circuit size, preparation time, the length $u\ge 1$ of $x$ and the length of $w$. One may use bounds up to fixed factors. The program provides the lengths with its gate list. Take independent uniform $w,x_0,\ldots,x_{K-1}$ and independent uniform signs $b_c$ also independent of all these strings. Given all these data, estimate
$$
 T=K^{-1/2}\sum_{c=0}^{K-1} b_c H_N(c,w,x_c).
$$
For every $\epsilon>0$, at all parameters with
$$
 K\ge C(s/u)^A
 \tag{1}
$$
one can attain mean squared error at most $\epsilon$ by randomized circuits using $O(Ku)$ gates, edges and printing time. The constant $C$ and the cost multipliers may depend on the family and on $\epsilon$. A useful feature is that the size of the common argument can exceed $u$.

One may use a bounded number of digits with fixed dyadic weights in place of each sign, allowing any fixed choice of negative weights and a constant term. Apply the result separately to the signs in the expansion and use the triangle inequality. It is enough that the same digit expansions work for all addresses at a given length. In particular the exponent in (1) is independent of the number of digits and the family.

By [[POLYNOMIAL_ERROR_FOR_INPUTS_ONLY_TRAINING|Theorem 35]] there is a common exponent $\gamma>0$. Fix a rational $0<\delta<1/4$ with $(1-\delta)(1+\gamma)\ge1+\delta$. This choice precedes the family and accuracy. We can use the measured printing work and size enlarged to include the lengths and $N$ for $s$. Any fixed factor is absorbed into $C$.

### Blocks and auxiliary processes

Put $d=\log_2 K$, $u_1=\max(1,\lceil\log_4(s/u)\rceil)$ and
$$
 u_{i+1}=\lceil(1-\delta/2)u_i\rceil,\qquad
 k_i=4^{u_i},\qquad K_0=1,\qquad K_i=k_i K_{i-1}.
$$
We use only strictly decreasing prefixes with $K_i\le K$.

A level $i$ block consists of all indices with a fixed high prefix $p$ of length $d-\log_2 K_i$. In the observation $Y_i$, include $p$ as an input. Initially $Y_0=bH_N(p,w,x)$ for the given sign circuit $H_N$ with the whole address $p$. In the auxiliary process at stage $i$, the model includes the **uniform** high prefix, the common $w$, and the $K_i$ independent records with their masks. Inference draws the next $\log_2 k_i$ bits to choose a child and appends them to $p$ to give the child's address. It multiplexes that child's records, passes the common $w$ unchanged and uses a single $Y_{i-1}$ with fresh coins. Use $L_i=2^{\lceil\log_2 u_i\rceil}$ and the inference bit of probability
$$
 \tfrac12+\frac1{4 L_i}\operatorname{clip}_{[-L_i,L_i]}(Y_{i-1}).
$$
Compare against fresh bits to implement this dyadic probability exactly, ensuring positive noise. All extra uniform inputs are part of the inputs-only training, except for the fresh inference bits.

Use one inputs-only architecture for this family. Its scale encodes $(N,i;e,J)$, with $e$ a candidate estimator and $J$ a positive integer clock multiplier. Use self-delimiting low digits for $i,e,J$ as in Theorem 35, so the scale is $O_{e,J}(N(i+1)^2)$. Invalid cases give an identity-padded fair bit. At stage $i$ construct the auxiliary process just described, padding it for its own scale and cumulative preparation work. Prepare earlier stages in order, with exactly the padding and scale they have on their own. At each earlier stage $j$ run $e$ with empty advice and budget
$$
 m_j=2^{\lceil 2(1-\delta)u_j\rceil}.
$$
Clock this simulation and check its output within $Jm_j$ times that stage's padded inference size, substituting a constant on failure. Clip the estimate to $[0,1]$, keep $4u_j$ fractional places, subtract $1/2$ and multiply by $4L_j\sqrt{k_j}$. Define $Y_j$ as half the difference of this result and an independent call on the same records with all masks negated. Retain unused model bits by dummy dependencies.

Each prefix is finite and admissibility holds for every candidate by the padding construction of Theorem 35. Apply that theorem to this architecture, then take $e$ to be its estimator and $J$ sufficiently large for all simulations. All the calls therefore have squared error at most $C_0 m_j^{-1-\gamma}$ for their auxiliary means. The accuracy cutoff below is absent from the architecture.

### Error

Write $T_i$ for the true signed sum in the addressed block normalized by $\sqrt{K_i}$. The error $Y_i-T_i$ has symmetric law conditional on the common argument and the high prefix. Errors of different children are independent conditional on these data, since only disjoint private records, masks and fresh coins are used and the child prefixes are fixed. In particular, in the norm
$$
 e_i=\|Y_i-T_i\|_2
$$
averaged also over the uniform prefix, the normalized sum of the child errors has norm exactly $e_{i-1}$. Indeed its squared norm is the average of the individual squared norms, and the concatenation of the uniform prefix and a uniform child index is uniform on the preceding prefixes. The same centering applies after odd clipping. Replacing the truncated estimate in either call by the exact conditional bit mean costs at most
$$
 4L_i\sqrt{k_i}\left(\sqrt{C_0}m_i^{-(1+\gamma)/2}+2^{-4u_i}\right)
$$
in this norm. After replacement the rescaled word is the normalized sum of the conditional means of the clipped children. Conditional expectation contracts the norm, and clipping both the child estimate and target is nonexpansive. Given the common argument, prefix and private strings, the child target is a normalized sum of independent fair signs. Its tail probability above $x$ in absolute value is at most $2e^{-x^2/2}$, so clipping it at $L_i$ costs $O(\exp(-c u_i^2))$ in the norm. Mask reversal preserves the law and negates the target, so taking half the difference preserves the bound. Thus
$$
 e_i\le e_{i-1}+C_1 u_i4^{-\delta u_i/2}
                 +C_2\exp(-c u_i^2),\qquad e_0=0 .
$$
Stop before the first $u_i<U$ for any sufficiently large $U>8/\delta$, giving $t$ stages. The error is at most $\sqrt\epsilon$ for $U$ large enough. The errors added over the distinct integers $u_i\ge U$ have a summable tail. Since $u_{i+1}\le (1-\delta/4)u_i$ at every used stage,
$$
 K_t\le (4s/u)^{4/\delta}.
$$
We require $K\ge(4s/u)^{4/\delta}$ so all the prefixes are allowed. This condition does not depend on $\epsilon$.

### Cost

Let $D_i$ bound the edge count and cumulative preparation work through $Y_i$. Then
$$
 D_0=O(s),\qquad D_i\le C_3 k_i^{1-\delta}(D_{i-1}+s+uK_i).
$$
Indeed one copy of the child plus $O(s+uK_i)$ work suffices to select the records and pass the prefix and common argument. The scale also fits since $k_1u\ge s$ and $K_i\ge k_1 4^{i-1}$. Word arithmetic for the clipped observations costs a fixed polynomial in $u_1+i$, absorbed by $K_i$. Padding for earlier work and the two clocked calls give the recurrence.

Write $R_i=D_i/(uK_i)$. Then $R_0=O(k_1)$ and
$$
 R_i\le C_4 k_i^{1-\delta}(1+R_{i-1}/k_i).
$$
Choose $C_5$ large enough for the first step and at least $2C_4$. Increase $U$ until $C_5 4^{-U\delta/2}\le1$. Since $k_i\ge k_{i-1}^{1-\delta/2}$, induction gives $R_i\le C_5 k_i^{1-\delta}$. At the last stage $u_t<U/(1-\delta/2)$, so $D_t=O_\epsilon(uK_t)$. With no stage $s/u$ is already bounded in terms of $U$.

Use disjoint blocks of size $K_t$ for all high prefixes, hardwiring their addresses. Conditional centering gives squared error $e_t^2$ for their normalized sum, since each prefix occurs equally often. Final block words have bounded length at fixed accuracy. The address constants cost $O(u)$ per block, and balanced addition and the final binary shift fit $O_\epsilon(Ku)$ including printing. Taking $A=\lceil4/\delta\rceil$ and $C$ large enough ensures $K\ge(4s/u)^{4/\delta}$ as required.

## Estimating the thin trace

The idea is to divide the large matrix into blocks without dividing the thin dimension. Each block then has an exact circuit costing slightly more than its number of entries. The logarithm of the overhead is **quadratic** in the distance beyond the dual exponent, while the logarithm of the number of blocks is **linear** in the partition exponent. This is enough to use [[THIN_TRACE#Indexed batches|Indexed batches]] however large its fixed exponent may be.

### Dimensions and exact computations in the blocks

Take $A$ from [[THIN_TRACE#Indexed batches|Indexed batches]]. Choose rational
$$
 0<\theta<\min(1/16,1/(8A)),\qquad
 a=1-\theta,\qquad c=1/2+\theta.
$$
Let $n$ be the next power of two at least $N$. Partition each long dimension into $p=2^{\lfloor\theta\log_2 n\rfloor}$ blocks of width $r=n/p$. Thus the number of blocks of $B$ is $K=p^2$, a power of four. Set $u=r^2$. All entries added past $N$ will be ignored, equivalently zero. Use $X,Z$, each padded to $n\times q$, as common arguments, with independent extra fair bits in the unused locations. Their total length is $2nq=O(u)$, since $1+c<2a$.

For an address $h=(h_1,h_2)$ and an $r\times r$ uniform sign array $D$ as private argument form
$$
 H(h,X,Z,D)=\frac1{r\sqrt q}
    \sum_{i,j=1}^r\sum_{v=1}^q
       D_{ij}X_{h_2r+j,v}Z_{h_1r+i,v}.
 \tag{1}
$$
Addresses use zero-based block indices and only terms inside the original dimensions are retained. Two multiplexer banks select the requested rows of $X,Z$ in $O(nq)$ work, including the masks for entries past $N$.

The *integer numerator* can be computed at cost
$$
 s=O(n^{2a+6\theta^2})
 \tag{2}
$$
in both edges and printing steps. Indeed compute the $r\times r$ product of the two selected rectangular matrices with the right transposition, then take its inner product with $D$. By Theorem 1 and Section 4.1 of [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|The exponents for rectangular matrix multiplication are also tight]], the formal arithmetic exponent over the rationals for this product is
$$
 2a+\frac{(c-a/2)^2}{c}
 =2a+\frac{9\theta^2}{4c}
 \le 2a+\tfrac92\theta^2 .
$$
Only the upper bound is needed.

For clarity, use a **fixed** rational bilinear decomposition for a sufficiently large base of this shape, with slack $\theta^2/2$ in the exponent. The constants can be included literally in the printer. Such a decomposition follows from the tensor-power upper bound there, or by bilinearizing arithmetic circuits at a sufficiently large size. Choose the base a fixed power of two with its exponents integral, and pad the dimensions to a common power of the base, a constant-factor increase. Tensor powering the three linear maps of the decomposition takes $O((1+\log n)n^{2a+5\theta^2})$ operations. Indeed each stage applies a fixed matrix along one digit of the tensors, and every intermediate dimension is bounded by the corresponding power of the base rank, since rank dominates the flattening dimensions. Clear fixed denominators on all three maps in the base decomposition, dividing by the known total factor after the last stage. Intermediates use $O_\theta(1+\log n)$ bits since each linear stage increases absolute bounds by a fixed factor, the pointwise products double the bit length once, and the final inner product needs only logarithmically many extra bits. Elementary bit arithmetic and printing use polylogarithmic overhead, absorbed in (2). This implementation needs no search for a new decomposition as $N$ grows.

### Bounded scores and their signed sum

The second moment of (1) is at most one, and its fourth moment is at most $27$. In fact condition on all variables but one of the three independent arrays of signs. The fourth norm squared of a sum with those signs is at most $\sqrt 3$ times the sum of the squared fourth norms of its coefficients by the fourth moment expansion and the triangle inequality in $L^2$. Use this three times and sum squared scalar coefficients. This also works for partial blocks. For every fixed $\eta>0$ we can thus clip (1) at a fixed power of two and truncate to a fixed binary mesh to give $H'$ with
$$
 \sup_h\|H'-H\|_2\le\eta .
$$
Use a sufficiently large clipping level $L$ since the squared tail loss is at most $27/L^2$. Comparisons with constant dyadic thresholds after normalization in (1) are exact by sign tests and squaring against $r^2 q$ times the threshold squared. Hence $H'$ is a fixed bounded linear combination of signs computable within (2).

Generate fresh independent signs $b_h$. Give each block independent uniform $D_h$ by multiplying the corresponding input block of $B$ by $b_h$, also padding the unused part of $B$ by independent signs. The $D_h$ are independent of all the masks and common data since this operation is invertible on every block for fixed masks. Thus there is the identity
$$
 U=\frac{n}{N}\ K^{-1/2}\sum_h b_h H(h,X,Z,D_h).
 \tag{3}
$$
Replacing $H$ by $H'$ in the normalized sum costs at most $\eta$ in $L^2$ by independent masks, even with all the sharing of the thin arrays.

For each sign of the digit expansion use [[THIN_TRACE#Indexed batches|Indexed batches]]. Its condition holds for all sufficiently large $N$ since
$$
 (s/u)^A=O(n^{6A\theta^2})=o(n^{2\theta})=o(K).
$$
Hence in $O(Ku)=O(N^2)$ total size and printing time we can estimate the sum with $H'$ to root mean squared error $\eta$. Multiplication by $n/N\le2$ and an arbitrarily accurate fixed final rounding give root mean squared error at most $5\eta$ in (3). The indexed lemma uses bounded-precision final block scores summed over at most $K$ blocks, so the output word needs $O_\eta(1+\log N)$ bits. This proves the signed assertion.

### Gaussian entries

With error less than $1/16$ in $L^2$, an estimate $Y$ has $\mathbb E[Y U]\ge15/16$ since $\mathbb E U^2=1$. Clip it at a large fixed power of two $L_0$. The $L^2$ distance to $U$ is at most $1/16+\sqrt{27}/L_0$ by the same fourth moment bound. A randomized sign with mean the clipped word divided by $L_0$ has a fixed positive correlation with $U$. This is statement (ii) of [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]] for all sufficiently large lengths. Its proof of (ii) to (iii) works at every such length and gives the asserted Gaussian algorithms. Since $q(N)\ge N^{1/2+\theta}$, this contradicts the conclusion of Conjecture 5 for that fixed exponent. The implication for [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] and [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]] follows from Theorem 17(c).

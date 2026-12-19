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

The idea is to divide the large matrix into blocks without dividing the thin dimension. Each block then has an exact circuit costing slightly more than its number of entries. The logarithm of the overhead is **quadratic** in the distance beyond the dual exponent, while the logarithm of the number of blocks is **linear** in the partition exponent. This is enough to use [[INDEXED_BATCH|Lemma 64]] however large its fixed exponent may be.

## Dimensions and exact computations in the blocks

Take $A$ from [[INDEXED_BATCH|Lemma 64]]. Choose rational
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

## Bounded scores and their signed sum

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

For each sign of the digit expansion use [[INDEXED_BATCH|Lemma 64]]. Its condition holds for all sufficiently large $N$ since
$$
 (s/u)^A=O(n^{6A\theta^2})=o(n^{2\theta})=o(K).
$$
Hence in $O(Ku)=O(N^2)$ total size and printing time we can estimate the sum with $H'$ to root mean squared error $\eta$. Multiplication by $n/N\le2$ and an arbitrarily accurate fixed final rounding give root mean squared error at most $5\eta$ in (3). The indexed lemma uses bounded-precision final block scores summed over at most $K$ blocks, so the output word needs $O_\eta(1+\log N)$ bits. This proves the signed assertion.

## Gaussian entries

With error less than $1/16$ in $L^2$, an estimate $Y$ has $\mathbb E[Y U]\ge15/16$ since $\mathbb E U^2=1$. Clip it at a large fixed power of two $L_0$. The $L^2$ distance to $U$ is at most $1/16+\sqrt{27}/L_0$ by the same fourth moment bound. A randomized sign with mean the clipped word divided by $L_0$ has a fixed positive correlation with $U$. This is statement (ii) of [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]] for all sufficiently large lengths. Its proof of (ii) to (iii) works at every such length and gives the asserted Gaussian algorithms. Since $q(N)\ge N^{1/2+\theta}$, this contradicts the conclusion of Conjecture 5 for that fixed exponent. The implication for [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] and [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]] follows from Theorem 17(c).

# STATEMENT

**Theorem 37.** Let $A$ lie in $\mathcal A_{\rm gd}$. Consider all the inference instructions needed to compute operands of live square products as defined in [[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]], including fresh matrix operands. Suppose that every maximum among these instructions has the following property. At each entry the two arguments together depend syntactically on at most $d_A$ individual fresh random numbers, for a constant $d_A$ independent of $N$. Dependence on the trained model is unrestricted. Then $A$ satisfies [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] without advice.

A maximum between a freshly drawn vector and a trained vector uses one fresh number at each site. Any maximum depending only on training is allowed. After the final square products all operations of [[WIDE_ARCHITECTURE|Definition 16]] are allowed. The theorem includes weight reuse, transpose queries, scalar operands, arbitrary fixed training length and any fixed number of dense layers with polynomial activations between them.

# PROOF

## A coarse surrogate

If there is no live square product, use Theorem 26. Otherwise $t_I\ge c_A N^2$ by [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Identify the model words and complete unused bits as in that theorem. Work at large $N$ throughout. Constants in the surrogate depend only on $A$.

Let $S$ be the actual clamped sample and $K_A$ the lower-noise exponent of [[REGULAR|Definition 18]]. Couple all the fresh $\gamma_b$ draws to $\gamma_c$ draws using the same first $4c$ bits, where $c=C\lceil\log_2(N+1)\rceil\le b$ and $C$ is a sufficiently large integer. For the surrogate $F$ use the trained model as given, the coarse draws, and dyadic approximations of coefficients, normalisations and the two clamping endpoints to $b$ fractional bits. All operations including sums and products on these dyadics are exact, with no further rounding until the final conversion to output bits. Use the same output endpoints as for $S$.

The proof of [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] bounds all magnitudes on the common boxes, all Lipschitz constants for the finitely many instructions, and all propagated arithmetic errors by fixed polynomial factors. This applies to the model after training, without any continuity assertion about training. Each original coarse or fine draw differs from the common normal by $O(2^{-c})$ off the two uniform tails of length $2^{-c}$ by the quantile estimate in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. The complement of the common good event has probability $O_A(N^2 2^{-c})$. Thus for some $B_A$,
$$
\mathbb E(S-F)^2\le N^{B_A}2^{-2c}+O_A(N^2 2^{-c})\le V_N/N
$$
for a large enough $C$, using $V_N\ge(N+1)^{-K_A}$. All exact dyadic computations have polylogarithmic bit lengths since there are boundedly many multiplication levels and all individual sums have polynomial length. The same assertion holds for all intermediate expanded expressions below, by adding logarithmically many bits per polynomial-length sum.

## Pairwise independence

Put $n=2^{\lceil (k+1)\log_2(N)/2\rceil}$, so $N^{k+1}\le n^2\le4N^{k+1}$. Use the grid $[n]\times[n]$. For every fresh scalar entry $h$, including those of fresh matrices, draw two independent lists $U_h(a),V_h(b')$ of independent uniform $4c$-bit words. Lists for distinct $h$ are independent. At the grid point $(a,b')$ the coarse input word for $h$ is
$$
U_h(a)\mathbin{\mathrm{XOR}} V_h(b').
$$
Any two distinct grid points have independent complete inputs. For example, at equal first index condition on the common list entry and use the independent second entries. The two conditional distributions are uniform and independent of the common entry. This also proves the assertion for equal second index. Consequently
$$
\widehat F=n^{-2}\sum_{a,b'}F(a,b'),\qquad
\mathbb E(\widehat F-\mathbb E[F\mid W])^2
= n^{-2}\mathbb E\operatorname{Var}(F\mid W)
\le 4 V_N/n^2
$$
by the variance bound for $S$ and the coupling above.

## Computation

For each quantity in the upstream instructions, keep each entry as an expression
$$
\sum_{s=1}^{r} p_s(a)q_s(b')
$$
with $r\le N^{C_A'}$ for a constant depending on $A$ alone. Only the two lists of coefficients are stored. In particular these coefficients may depend on $W$. The following rules give an explicit fixed schedule and a bound uniform in $k$ on the exponents contributed by $N$ apart from the list length $n$.

* Constants and model data have length one. A function of at most $d$ coarse words has such an expansion of length at most $2^{4cd}$. Sum over their first-list settings $u$, taking the first factor to be the indicator of $U(a)=u$ and the second to be the function evaluated on $u\mathbin{\mathrm{XOR}}V(b')$. This handles the Gaussian draws with $d=1$ and the allowed maxima by evaluating their operand subprograms with those words fixed. Even recomputing the entire fixed subprogram for each setting and each second index has cost $n N^{O_A(1)}$ up to logarithms. One may set irrelevant fresh words to zero.
* Addition concatenates lists and multiplication takes all pairs, multiplying the respective factors on each side. Means and matrix products are sums of at most $N$ terms. In particular a fresh matrix costs only the indicated polynomial in $N$ per list element here, even with repeated or transpose calls. Fixed program length bounds all list lengths and preprocessing by a common $N^{O_A(1)}$ and $n N^{O_A(1)}$ respectively.

Include the square products themselves in this procedure. Materialise only the scalars and vectors needed downstream, at most $O_A(N)$ entries. No square matrix is needed downstream since only square products may read one. An entry of list length $r$ is one $n\times r$ by $r\times n$ product. Choose $k_A$ large enough that, for $k\ge k_A$, $r\le N^{(k+1)/5}$ for every such list and that $n N^{O_A(1)}$ preprocessing is bounded by $Nn^2$ up to logarithms. This is possible since $C$, all list exponents, and the preprocessing exponent are independent of $k$. Apply [[UNEQUAL_RECTANGULAR_PRODUCTS|Lemma 6]] with $a=c=(k+1)/2$ and $d=(k+1)/5<(k+1)/4$, splitting the two outer dimensions into at most two pieces each. Downstream operations now cost $\widetilde O(N)$ at each grid point. Cost and printing time total $\widetilde O(Nn^2)=\widetilde O(N^{k+2})$.

## Exact correction

Independently form $N^k$ ordinary coupled pairs $(S_j,F_j)$. Return the clipped and rounded version of
$$
\widehat F+N^{-k}\sum_{j=1}^{N^k}(S_j-F_j).
$$
Before clipping this is conditionally unbiased, with squared error at most $4 V_N/n^2+V_N/N^{k+1}$. Rounding after clipping is negligible by regularity. Accumulate the dyadic numerator exactly and divide by $N^k$ only at final rounding. Each pair costs $\widetilde O(N^2)$ and the remaining circuit and printer details follow [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]], with [[SAMPLING_THEN_ENUMERATION|Theorem 5]] below threshold. This proves the theorem.

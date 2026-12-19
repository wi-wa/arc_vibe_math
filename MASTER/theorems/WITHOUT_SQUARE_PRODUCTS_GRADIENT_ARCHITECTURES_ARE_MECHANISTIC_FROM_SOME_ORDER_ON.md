# STATEMENT

**Theorem 26.** Let $A\in\mathcal A_{\rm gd}$. In $I_A$ give each assignment its own name, and call an instruction live if a chain of reads leads from its result to the output. A **live square product** is a live instruction $v\gets N^{-1/2}Mu$ or $v\gets N^{-1/2}M^\top u$ of type 2 in [[WIDE_ARCHITECTURE|Definition 16]] with $M$ of shape $N\times N$.

Suppose $A$ has no live square product. Let $\lambda_A$ be the number of live instructions of $I_A$ and $K_A$ an integer witness for [[REGULAR|Definition 18]]. Let $E_A\ge1$ be an integer such that for all large $N$ every entry of the trained model, and every live value computed by $I_A$ in real arithmetic from fresh inputs of magnitude at most $4\sqrt b$, has magnitude at most $N^{E_A}$. Put

$$
C_A=2\lambda_A(E_A+1)+K_A+3,\qquad P_A=4(C_A+1)(\lambda_A+1).
$$

Then for every integer $k\ge P_A$, $A$ has an advice-free estimator [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]].

# PROOF

Such $E_A$ exists: the fixed number of gradient steps and the fixed inference program keep all values polynomially bounded, as in the reduction of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] and in [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]]. Write $\nu$ for an error bounded by $O_s(N^{-s})$ for every $s$, $\widetilde O$ for factors polynomial in $b$, and $c=\lceil C_A\log_2N\rceil$, computed from the bit length of $N^{C_A}-1$. Assume $N$ large and enlarge constants to cover the remaining widths.

## Local structure

Only instructions of type 2 read matrices, and none of the live ones reads a square matrix. So every live matrix is a $1\times N$ row of the model or a fresh row. Live inference consists of fresh scalars, fresh vectors and rows, entrywise operations, transposed rows times scalars, and reductions: vector means and row products $N^{-1/2}wu$. All but the reductions act coordinatewise.

Let $s,l,r$ count the live fresh scalars, the live fresh vectors and rows, and the live reductions, so $s+l+r\le\lambda_A$. Let $y_j$ list the fresh scalars, the model scalars and the reductions before reduction $j$, and $z_i\in\mathbb R^l$ the fresh entries at coordinate $i$. As in Theorem 8, reduction $j$ equals

$$
\gamma_j\sum_{i=1}^N\phi_{ij}(y_j,z_i),\qquad\gamma_j\in\{N^{-1},N^{-1/2}\},
$$

where $\phi_{ij}$ uses the model only through its entries at coordinate $i$. The output is a function of the scalars.

## A coarse proxy

Each fresh entry is the nearest $b$-bit number to $\Phi^{-1}$ at the midpoint of the mesh-$2^{-4b}$ interval containing a uniform $U\in[0,1)$. Its coarse version is the nearest $c$-bit number to $\Phi^{-1}$ at the midpoint of the mesh-$2^{-4c}$ interval containing $U$. This is a $\gamma_c$ draw read from the leading $4c$ bits, of magnitude at most $3\sqrt c\le4\sqrt b$. Let $F$ be the output of the live instructions in $c$-bit arithmetic, on the coarse draws and on model entries rounded to $c$ bits. Each reduction adds its $c$-bit summands exactly, then rounds the exactly scaled value $\gamma_j$ times this total. For $\gamma_j=N^{-1/2}$ compare squares to round by integer bisection. Write $S$ for the clamped output of the printed inference circuit and clamp $F$ to $[0,2]$. The printed upper endpoint $2-2^{-b}$ differs by only $2^{-b}$.

On operands of magnitude at most $2N^{E_A}$, every live instruction is $N^{E_A+1}$-Lipschitz in the maximum norm. This covers sums, products and maxima with fixed coefficients, means, and row products, whose $N$ terms with factor $N^{-1/2}$ give constant $4N^{E_A+1/2}$. Including the rounding of results and summands, an instruction maps operand error $\varepsilon\ge2^{-c}$ to at most $2N^{E_A+1}\varepsilon$. Compare $F$ with real inference on the actual model from fresh inputs of magnitude at most $4\sqrt b$ within $2^{1-c}$ of the coarse draws. Induction over the $\lambda_A$ live instructions puts every live value of $F$ within

$$
(2N^{E_A+1})^{\lambda_A}2^{1-c}\le1
$$

of the corresponding real value, which has magnitude at most $N^{E_A}$. This justifies the operand bound. Taking the coarse draws themselves as the real inputs shows that every live value of $F$ has magnitude at most $2N^{E_A}$.

Put $Z=\Phi^{-1}(U)$ entrywise and let $f_w(Z)$ be real inference on the actual model $w$ with clamping. Theorem 8 gives $\mathbb E(S-f_w(Z))^2=\nu$. Consider the event that every live $U$ lies at least $2^{-c}$ from $0$ and $1$. Its complement has probability at most $2\lambda_AN2^{-c}$. On it, $Z$ has entries of magnitude at most $4\sqrt b$ within $2^{1-c}$ of the coarse draws, since the quantile derivative is $O(2^c)$ there. Hence

$$
\mathbb E(F-f_w(Z))^2\le4^{\lambda_A+1}N^{2\lambda_A(E_A+1)}2^{-2c}+8\lambda_AN2^{-c}\le N^{-K_A-3},
$$

and with $V_N\ge(N+1)^{-K_A}$,

$$
\mathbb E(S-F)^2\le V_N/N.
$$

## The exact conditional mean of the proxy

A coarse value is a $c$-bit number of magnitude at most $4\sqrt b$, so there are at most $N^{C_A+1}$ values. The probability of each is its count of mesh points times $2^{-4c}$, found by binary search on the monotone sampler. Each summand of a reduction is a live value of $F$ or the rounded product of one with a row entry, so it has magnitude at most $4N^{2E_A}$. Hence each reduction total lies in $2^{-c}\mathbb Z\cap[-4N^{2E_A+1},4N^{2E_A+1}]$, a set of at most $N^{2C_A+1}$ values since $C_A\ge2E_A+5$.

Fix a setting $\sigma$ of the fresh scalars and a guess $\tau=(\tau_1,\ldots,\tau_r)$ of the reduction totals. The scalars available to reduction $j$ then follow from $\sigma,\tau_1,\ldots,\tau_{j-1}$. So the contributions of coordinate $i$ to all totals are determined by its coarse fresh entries. Discard any local setting whose contribution exceeds $4N^{2E_A}$ in magnitude, and any partial total outside the stated range. No consistent setting can be lost, since its individual summands satisfy that bound. Tabulate for each coordinate the probability of each contribution vector, convolve the $N$ tables, and read off the probability $\Omega(\sigma,\tau)$ of the totals $\tau$.

Each setting of all coarse fresh values is counted at exactly one $\tau$, its actual totals. At the first wrong guess the actual total, computed from correct earlier scalars, differs from the guess. Writing $F(\sigma,\tau)$ for the output computed from $\sigma$ and $\tau$,

$$
\mathbb E[F\mid W]=\sum_{\sigma,\tau}\Pr(\sigma)\,\Omega(\sigma,\tau)\,F(\sigma,\tau),
$$

exactly as a rational number. There are at most $N^{(C_A+1)s+(2C_A+1)r}$ pairs $(\sigma,\tau)$. For each, $N$ convolution steps combine a table of at most $N^{(2C_A+1)r}$ entries with at most $N^{(C_A+1)l}$ local settings. They multiply integers of $O(\lambda_ANc)$ bits by integers of $O(\lambda_Ac)$ bits. The total cost is at most

$$
N^{(4C_A+2)\lambda_A+3}\le N^{P_A-1}.
$$

## The estimator

Return the clipped and rounded value of

$$
\mathbb E[F\mid W]+N^{-k}\sum_{j=1}^{N^k}(S_j-F_j),
$$

where the pairs $(S_j,F_j)$ use independent fresh uniforms, each pair sharing its uniforms. Before clipping and rounding the conditional mean is $\mu_N(W)$ and the error is at most $\mathbb E(S-F)^2/N^k\le V_N/N^{k+1}$. Clipping cannot increase the error. After rounding it is at most $2V_N/N^{k+1}+2\cdot2^{-2b}$, which regularity absorbs. Each pair costs $\widetilde O(t_I)$, and $k\ge P_A$ makes the exact mean cost at most $N^{k-1}\le N^kt_I$. So for $m\ge K(1+\ln N)^KN^k$ the circuit fits the budget $\kappa mt_I$. All loops have bounds fixed by $N$, so the circuit prints uniformly with masks and sorting networks as in Theorem 8. Below the threshold use [[SAMPLING_THEN_ENUMERATION|Theorem 5]]. No advice is used.

# RELATION TO MOTIVATION

This is a known case of [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] with $k_A\le P_A$, without advice, and it supports a yes to [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]]. Scalar operands, tuned rates and every fixed number of steps are allowed. The candidate obstructions, order zero for the selection of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] and $A_{{\rm win},d}$ with $d\ge2$ from [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] (for $d=2$ only at order one, by [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]]), pass a selected signal through a dense product. Without live square products, inference is a fixed number of reductions of coordinatewise terms. Its coarse proxy takes polynomially many values per coordinate and per total, so exact enumeration pays for itself once the order-$k$ budget exceeds its fixed polynomial cost.

The exponent $P_A$ is large. It grows with the precision needed to keep the proxy within $V_N/N$, hence with the regularity constant. [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] treats live square products.

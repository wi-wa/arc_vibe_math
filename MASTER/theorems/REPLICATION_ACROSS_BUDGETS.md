# STATEMENT

**Theorem 41.** Fix an [[ADMISSIBLE|architecture]], a pair and $0\le\beta<1$. Suppress $N$. Write $H=(W,\pi)$, $Y_m$ for the estimate, $\mu=\mu_N(W)$ and $a_m=\mathbb E(Y_m-\mu)^2$. Use the **same realised advice** throughout. Say the family is terminally exact if at each width it returns $\mu$ almost surely at all sufficiently large budgets.

At each $m$ couple two conditionally independent copies $Y_m^1,Y_m^2$ given $H$ to a child $Y_{2m+r}$, with its correct conditional law, for each $r\in\{0,1\}$. The couplings on different edges need not agree. Write
$$
 P_m=(Y_m^1+Y_m^2)/2,\qquad i(m)=\lfloor\log_2 m\rfloor,\qquad
 d_m=\sum_{r=0}^1\mathbb E\min\{1,(1+i(m))^2|Y_{2m+r}-P_m|^2\}.
$$

**(a)** For any terminally exact family,
$$
 \sum_{m\le M}d_m=O((1+\log M)^\beta)
 \quad\Longrightarrow\quad
 \sum_{m\le M}a_m=O((1+\log M)^\beta).
$$
Constants are uniform in $N,M$. Given couplings printable and executable in $O(mt_I)$, a single output bit at that cost has success probability between $d_m/8$ and $d_m/2$. The circuit never reads $\mu$.

**(b)** Among conditionally unbiased pairs, existence of the error bound is equivalent to existence of a terminally exact pair with that test bound and such couplings. The conversion preserves the explainer. Both directions also hold with $V_N$ multiplying both bounds. The conversion works for biased pairs if the input bound counts squared conditional bias with an additional weight $m^\delta$ for some fixed $\delta>0$.

**(c)** Across all inputs-only architectures, a positive answer to [[IS_ADVICE_ENOUGH|Question 8]] on that class is equivalent to existence for each architecture of a terminally exact estimator with a bounded sum of test probabilities. This last assertion uses absolute sums and allows bias.

# PROOF

## The test

Choose the edge by a fair bit. Multiply the absolute discrepancy by $2^{\lfloor\log_2(1+i)\rfloor}$ and accept if it exceeds two independent uniforms on the dyadic grid at its own fractional precision. For a shifted value $x$, acceptance has probability $\min(1,x^2)$. Both edge circuits, the shift, subtraction, comparisons and fresh bits cost $O(mt_I)$ by the [[CIRCUIT|edge convention]]. The multiplier lies between $(1+i)/2$ and $1+i$.

## Why clipping the test works

Write $h_t(x)=tx^2/(1+tx^2)$. For $D=X-X'$ from two iid real observations and independent copies $D_1,D_2$, put $U=(D_1+D_2)/2$. We first show
$$
 2\mathbb E h_t(U)\ge\mathbb E h_t(D)+c\,\mathbb E[h_t(D)^2],\qquad c=1/400.
$$
Set $u=\sqrt{t}\,D_1$, $v=\sqrt{t}\,D_2$ and $f=h_1$. By symmetry the difference of the first two terms is the expectation of
$$
 f((u+v)/2)+f((u-v)/2)-(f(u)+f(v))/2
 =\frac{(u^2-v^2)^2(2u^2v^2+3u^2+3v^2+12)}
 {2(1+u^2)(1+v^2)(4+(u-v)^2)(4+(u+v)^2)} .
$$
Each factor $4+(u\pm v)^2$ is at most $4(1+\max(u^2,v^2))$, while the last factor in the numerator is at least $2(1+u^2)(1+v^2)$. Thus the expression is at least $(u^2-v^2)^2/[16(1+\max(u^2,v^2))^2]$. Of the three distances among three real numbers at most two lie in $[3d/4,5d/4]$ for $d>0$, since the largest is the sum of the other two. Apply this to three iid draws. Given $u\ne0$, with probability at least $1/3$ we have $|u^2-v^2|\ge(9/25)\max(u^2,v^2)$, proving the bound. For $t\le t'\le(1+c/2)t$, applying it at $t'$ and using
$$
 h_t(x)/t-h_{t'}(x)/t'\le (1/t-1/t')h_{t'}(x)^2
$$
gives $2\mathbb E h_{t'}(U)/t'\ge(\mathbb E h_t(D)+c'\mathbb E[h_t(D)^2])/t$ for some absolute $c'>0$.

## Summation over levels

Let $I_i=[2^i,2^{i+1})\cap\mathbb N$, $t_i=i+1000$ and $L_i=\sum_{m\in I_i}d_m$. For differences $D_m$ of iid calls conditional on $H$ put
$$
 Q_i=\sum_{m\in I_i}\mathbb E h_{t_i}(D_m)/t_i,\qquad
 T_i=\sum_{m\in I_i}\mathbb E[h_{t_i}(D_m)^2].
$$
Take two independent copies of each coupled triple conditional on $H$. For each edge the two copies of its child differ by $U+z$ where $U$ is the difference of the parent averages and $z$ is the difference of the two discrepancies. Over the edges at level $i$, $\sum\mathbb E\min(1,(1+i)^2 z^2)\le4L_i$. Apply the preceding inequality to the two edges per parent. Replacing $U$ by $U+z$ on $(1+i)|z|\ge1$ costs at most $4L_i/t_{i+1}$. On the complement use that $\sqrt{h_t}$ is $\sqrt t$-Lipschitz and $\sum\mathbb E h_{t_{i+1}}(U)/t_{i+1}\le4Q_i$ by monotonicity in $|U|$ and $|U|\le\max(|D_1|,|D_2|)$. Cauchy–Schwarz gives
$$
 t_i Q_i+c'T_i\le t_i Q_{i+1}+C\sqrt{Q_i L_i}+C L_i. \tag{1}
$$

Suppose $\sum_{i\le J}L_i\le K(1+J)^\beta$. Completing the square in (1) and iterating backwards from eventual exactness gives
$$
 \sqrt{Q_i}\le C\sum_{j\ge i}\frac{\sqrt{L_j}}{t_j}
       +C\left(\sum_{j\ge i} L_j/t_j\right)^{1/2}.
$$
Here $\sqrt{(x+y)^2+u}\le x+\sqrt{y^2+u}$ for nonnegative arguments keeps the second sum inside one square root. On $R\le j+1<2R$ each contribution is $O(\sqrt K R^{(\beta-1)/2})$ by Cauchy–Schwarz. Summing geometrically gives $t_J Q_{J+1}=O_\beta(K(1+J)^\beta)$. Now sum (1) itself. Since $t_i-t_{i-1}=1$, the left after telescoping dominates $\sum_{i\le J}(Q_i+c'T_i)$ up to this boundary. Absorb $C\sqrt{Q_iL_i}\le Q_i/2+C^2L_i/2$. This also handles $\beta=0$ without a logarithmic loss.

For $|x|\le2$ and $t\ge1$, $x^2\le16(h_t(x)/t+h_t(x)^2)$ by splitting at $tx^2=1$. Since $\mathbb E D_m^2=2\mathbb E\operatorname{Var}(Y_m\mid H)$, this controls the variances. For $b_m=\mathbb E[Y_m\mid H]-\mu$ put $B_i^2=\sum_{m\in I_i}\mathbb E b_m^2$. Jensen and the output bound give $\sqrt2 B_i\le B_{i+1}+2\sqrt{L_i}$. Iterating and taking the Euclidean norm over $0\le i\le J$ costs at most $C\sqrt K\sum_{l\ge0}2^{-l/2}(1+J+l)^{\beta/2}$. Squaring proves (a) on complete levels, hence on all prefixes.

## Building compatible calls

Write $v_m=\operatorname{Var}(Y_m\mid H)$ and $C_\delta(M)=\sum_{m\le M}\mathbb E[v_m+m^\delta b_m^2]$. First switch the source calls to exact enumeration when affordable by [[SAMPLING_THEN_ENUMERATION|Theorem 5]]. Fix a power of two $R\ge8$ with $4/(R-4)\le\delta$. Split each level interval $[2^k,2^{k+1})$, $2^k\ge R$, into $R$ equal consecutive blocks. Number the resulting blocks $J_a=[s_a,s_{a+1})$ from $a=0$ and write $\ell_a=|J_a|$.

A budget at level $j$ has a leading one and $j$ more bits. For each $a\ge2$ and $j\ge s_a$, choose $i\in J_{a-2}$ by the first $\log_2\ell_{a-2}$ bits **after** position $s_{a-1}$ among these $j$ bits. Take as source $S_a$ the budget with just the leading one and the first $i$ bits. These choices depend only on the prefix available at the start of the block. Put $S_1=1$. Let $Q_{a,j}^*$ average $2^{j-i}$ private copies at source $S_a$ of level $i$, with the same $H$. Use independent tapes for distinct sources. Below $s_2$ use $Q_{1,j}^*$ alone. In $J_a$, $a\ge2$, return
$$
 Z_m=(1-\theta_j)Q_{a-1,j}^*+\theta_j Q_{a,j}^*,\qquad
 \theta_j=(j-s_a)/\ell_a .
$$
Concatenate the two parent lists of samples for each component to produce a child. The prefix selects the same sources. At the next block boundary the entering component has coefficient zero. Thus the child minus the average of two independent parents equals the difference of the two concatenated averages divided by $\ell_a$. Before $s_2$ it vanishes.

On a full level the bits selecting $i$ and the shorter source prefix range independently by counting. The sum of the risks of $Q_{a,j}^*$ over this level is exactly
$$
 \ell_{a-2}^{-1}\sum_{i\in J_{a-2}}\sum_{m\in I_i}
             \mathbb E[v_m+2^{j-i}b_m^2].
$$
The same count covers the concatenations at the right endpoint. For both active sources in $J_a$, $a\ge3$, we have $j-i\le4\ell_a$, $i\ge(R-4)\ell_a$ and each contributing block has length at least $\ell_a/8$. Thus $2^{j-i}\le m^\delta$. Convexity controls the output risk and $(1+j)^2/\ell_a^2\le4R^2$ controls the weighted discrepancies. Each source block is charged in only two transitions. The initial finitely many levels cost a constant depending on $R$. Completing a partial final level uses only earlier source budgets. This proves a bound $O_\delta(C_\delta(M))$ for both sums through $M$.

Each average costs $O(2^{j-i}2^it_I)$ including balanced addition. The dyadic interpolation costs $O((2^i t_I+j+1)(1+\log(1+j)))$, which fits because $j-i\gtrsim_R j$ outside the fixed initial segment. Selecting prefixes and printing the coupling also fit $O(mt_I)$. Source levels tend to infinity, so the family becomes exact. Linearity preserves conditional unbiasedness. All bounds scale linearly with $K$, proving the relative version. For (c), [[POLYNOMIAL_ERROR_FOR_INPUTS_ONLY_TRAINING|Theorem 35]] gives $a_m=O(m^{-1-\gamma})$ on the inputs-only class. Take $0<\delta<\gamma$. The reverse follows from (a).

# RELATION TO MOTIVATION

The comparison uses both children. Testing only $m\mapsto2m$ leaves unrelated odd budgets. A terminal condition is also essential since a constant wrong answer reproduces itself exactly. The factor $2^{j-i}$ on the bias explains why the converse for unrestricted trained pairs is still open.

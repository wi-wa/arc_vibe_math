# STATEMENT

**Theorem 19.** Let $z_N$ count the training inputs of $A[N]$ with a training child. For every admissible $A$ there is an admissible $\widehat A$ whose training part consists only of inputs. If $\widehat A$ has a pair with a bounded error sum then $A$ has an explainer and estimator with a bounded error sum satisfying [[ESTIMATOR|Definition 7]] and [[EXPLAINER|Definition 8]] except that advice may have up to

$$
z_N+O\left(\log(2+\min(t_T/t_I,2^{t_I}))\right)
$$

bits. Consequently these statements are equivalent.

1. Some admissible architecture with inputs-only training has no pair with a bounded error sum.
2. Some admissible architecture with $z_N=O_A(t_I)$ has no such pair.
3. Some admissible architecture has no explainer and estimator with a bounded error sum even after dropping the advice length limit.

# PROOF

Let $T=t_T$, $s_*=t_I$. We have $z_N\le T$ and every remaining training input is a model node. Use [[ONE_OUTPUT_BIT|Theorem 3]] retaining the original circuit. The new inference cost $s$ lies between $s_*$ and $Cs_*$ and training inputs are unchanged. Write $p=\mu_N(W)/2$ for the new bit mean and $q$ for the inference coin count. Take the largest power of four $R\le\max(1,T/s)$ and $d=\sqrt R$. Thus $T+s=\Theta(Rs)$.

## Amplified mean

The new model contains all original training inputs $Z$ and $Rq$ fresh independent bits. In inference recompute training from $Z$. Use the extra model bits in $R$ copies of inference to count successes $J$. Count $L$ in another $R$ copies using fresh inference bits. Given $Z$, both counts are independent $\operatorname{Bin}(R,p)$. Put

$$
\varphi(v)=1/2+\frac{v}{4(1+|v|)},\quad
B=\lceil\log_2(128R^2)\rceil,\quad
a_J(k)=2^{-B}\lfloor2^B\varphi((k-J)/d)\rfloor.
$$

Compare a uniform $B$-bit integer with $2^B a_J(L)$. The success probability is strictly between zero and one, with conditional mean

$$
F_J(p)=\sum_{k=0}^R\binom Rk p^k(1-p)^{R-k}a_J(k).
$$

Balanced adders count in $O(R)$ edges and division costs $\operatorname{poly}(\log(2R))=O(R)$. Printing and size cost $O_A(Rs)$. Pad by identities to at least $T+s$ for admissibility.

The unrounded increment for $0\le k<R$ lies between $1/(4d(2+|k-J|/d)^2)$ and $1/(4d)$. Rounding changes it by at most $1/(128R^2)$, at most half the lower bound. Differentiate the binomial polynomial to obtain $F_J'(x)=R\mathbb E[a_J(U+1)-a_J(U)]$ with $U\sim\operatorname{Bin}(R-1,x)$. Since $\mathbb E|U-J|/d\le3/2+|dx-J/d|$, Jensen gives, including endpoints by continuity,

$$
\frac{cd}{(1+|dx-J/d|)^2}\le F_J'(x)\le Cd.
$$

## Inverting an inaccurate estimate

For $m\ge R$ put $\ell=\lfloor m/R\rfloor$ and write $b_{N,\ell}$ for the proposed estimator’s squared error on $\widehat A$. Keep $Z$ fixed and draw the extra model bits and estimator coins independently three times. Compute the preliminary counts $J_i$ and estimates $Y_i$. Independently average the largest power of two $m_0\le m$ original samples to obtain $P$. Set $I=[P-1/d,P+1/d]\cap[0,1]$ and $H=\{|P-p|\le1/d\}$. Find $x_i\in I$ satisfying

$$
|F_{J_i}(x_i)-Y_i|\le\inf_{x\in I}|F_{J_i}(x)-Y_i|+C/\ell.
$$

Return the median $x$. On $H$, $p\in I$ and each point is within $2/d$ of $p$. Put $U_i=|J_i-Rp|/d$ and $D_i=|Y_i-F_{J_i}(p)|$. The slope bound and triangle inequality give $d|x_i-p|\le C(1+U_i)^2(D_i+1/\ell)=Q_i$. The median’s distance is bounded by the second largest distance, so $R(x-p)^2\le\sum_{i<j}Q_iQ_j$. Given $Z$ the $Q_i$ are independent. The tail $\Pr(U_i>t\mid Z)\le2e^{-2t^2}$ bounds fourth moments of $1+U_i$. Cauchy–Schwarz gives $\mathbb E[Q_iQ_j\mid Z]\le C(\mathbb E[D_i^2\mid Z]+\ell^{-2})$.

On $H^c$ let $V=d|P-p|$. Then $d|x-p|\le V+1$ and $\Pr(V>t\mid Z)\le2e^{-\ell t^2}$ since $m_0\ge R\ell/2$. Integrating above one gives $\mathbb E[(1+V)^2\mathbf1_{\{V>1\}}\mid Z]\le Ce^{-\ell/2}$. Hence

$$
\mathbb E(x-p)^2\le \frac CR(b_{N,\ell}+\ell^{-2}+e^{-\ell/2}).
$$

## Boolean implementation

Let $L_0=\lceil\log_2(2R(\ell+1))\rceil$ and $P_0=20L_0$ fractional bits. For dyadic $v$ of $O(L_0)$ bits use the exact endpoint value at zero or one. Else start at mode $k_0=\lfloor(R+1)v\rfloor$ with relative weight one. Step at most $4dL_0$ terms each way, stopping at endpoints. Right and left ratios are

$$
\frac{R-k}{k+1}\frac v{1-v},\qquad
\frac{k(1-v)}{(R-k+1)v}.
$$

They are at most one. Mask inactive steps with divisor one. Round ratios and products down to $P_0$ bits. Each weight error is at most $2R2^{-P_0}$ by induction. Sum weights and their products with $a_J(k)$ exactly in $O(L_0)$ bits and divide. Both denominators are at least one, and the numerator at most its denominator, giving rounding error $O((R+1)^22^{-P_0})$. The omitted probability is at most $2\exp(-2(4dL_0-1)^2/R)$ by Hoeffding and $|k_0-Rv|\le1$. Conditioning on the window changes a bounded average by at most this probability. Total error is $O(1/\ell)$.

Truncate $Y_i$ to $P_0$ bits and bisect $I$ for $P_0$ steps by the approximate comparisons. Return the best approximate discrepancy among endpoints and tested midpoints. If a minimiser is discarded, monotonicity places the tested midpoint within $O(1/\ell)$ of the target. Otherwise the final width and upper slope give excess at most $Cd2^{-P_0}$. Approximate selection preserves the required tolerance. All lengths are $O(L_0)$ and printing and size are $O(d\operatorname{poly}(L_0))=O(R\ell)$ because any fixed logarithmic power here is $O(\sqrt R\,\ell)$.

## Printers and summation

The explainer scans $T$ edges, marking the first occurrence of each training input with a training child as an edge tail. Send one copy of each in that order with $O(T)$ identities. Send nothing if $T=0$. Otherwise run $A$ for at most $2K_AT$ steps, sufficient when $T\ge s$. On success with $T\ge s$, prepend an average of $R_0=\min(R,2^q)$ samples on the actual model with independent coins. This costs $O(R_0s)=O(T)$ and takes $1+\log_2R_0$ bits.

For $m\ge2^q$ enumerate exactly. Otherwise run $A$ for at most $5K_Ams$ steps, sufficient when $m\ge R$ since $T<4Rs$. In this case recover $Z$ from model and advice, rebuild $\widehat A[N]$ and use the three copies with zero advice length for $\widehat A$. This fits $O_A(ms)$ since $\ell Rs\le ms$.

On timeout or success with $m<R$, the preliminary average is present. Return the first $\min(s+1,|\pi|)$ bits as a binary number. Since $q\le s$ they include the entire prefix. Extra bits perturb by at most $1/R_0$. This costs squared error $O(1/R_0)$ at at most $R_0$ budgets. The printer need not know the prefix length on timeout. Stop comparisons with $2^q$ once the budget is exceeded.

For multiple outputs double as in [[ONE_OUTPUT_BIT|Theorem 3]], retaining fractional bits and at least $r+1$ positions for $r$ original outputs. Saturate at the largest representable value if the result reaches two. The true mean is at most $2-2^{1-r}$ so squared error grows by at most four. Each $\ell$ occurs at most $R$ times, hence

$$
\sum_{m\ge1}a_{N,m}\le C_A\left(1+\sum_{\ell\ge1}b_{N,\ell}\right).
$$

The extra prefix bound and $s_*\le s\le Cs_*$ give the stated length after taking logs. This meets the ordinary limit if $z_N=O_A(s_*)$.

Finally (1) implies (2) since $z_N=0$ and (3) since zero-cost training permits no advice bit under [[CIRCUIT|Definition 2]]. If (1) fails, apply the construction to a bounded-sum pair for each $\widehat A$. This negates both (2) and (3).

# RELATION TO MOTIVATION

Each assertion implies [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]]. The amplified slope offsets the $1+T/s$ cost of simulating training inside inference. With inputs-only training this is the advice-free average case of [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC’s conjecture]].

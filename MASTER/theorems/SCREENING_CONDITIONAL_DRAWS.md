# STATEMENT

**Theorem 55.** Consider a regular fixed-step program with a live square product. Given the visible model $W$, let the target be the expectation of a bounded contribution $F(W,X)$ on fresh input $X$. Use $V=V_N$ for the original inference noise. A fixed sum of contributions is allowed, with the conditions below on each. Couple $X$ to a record $P$ given $W$, preserving the marginal of $X$. Let $b(W,P)$ be a bit flagging records worth further work and $h(W,X)\in[0,1]$ an alarm probability. Define
$$
 a(W)=\mathbb E[b\mid W],\qquad p(W,P)=\mathbb E[h\mid W,P],\qquad
 c(W,X)=\Pr\{b=1,\ p(W,P)\le N^{-\delta}\mid W,X\}.
$$
For some fixed rational $0<\delta<1$ suppose
$$
 \mathbb E(F^2/h)\le\widetilde O(V),\quad
 \mathbb E[F^2 a(W)]\le\widetilde O(VN^{-\delta}),\quad
 \mathbb E[F^2\mathbf1_{\{c(W,X)<N^{-\delta/300}\}}]
            \le\widetilde O(VN^{-\delta}).                         \tag{1}
$$
Use $0/0=0$ and $u/0=+\infty$ for $u>0$. For a narrow pulse one can take $h$ to be the indicator of its support. These tests concern the true distribution. The algorithm need never compute $a,p,c$.

Require uniform procedures to draw either marginal, sample in either conditional direction, evaluate $F,b$ and generate an alarm with probability $h$. Require records of $\widetilde O(N)$ bits and a bounded number of sequential rounds using the batched operations in [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]]. Specifically a round of at most $N^\beta$ calls for fixed rational $1<\beta<\beta_k$ must print and run within $\widetilde O(N^{k+2})$ work, including any preparation. This holds for ordinary bounded lists of model matrix-vector products on the columns and $\widetilde O(N)$ other work per column. Use exact finite draws or couplings of all required ordinary sampling orders to arbitrary inverse-polynomial accuracy and confidence, including agreement of decision bits.

Then every sufficiently high order holds without advice.

# PROOF

## Splitting the expectation

Write $K=k+1$ and take
$$
 L=\lceil N^{\delta/100}\rceil,\quad T=\lceil N^{\delta/4}\rceil,\quad
 M=\lceil N^{K-\delta/8}\rceil,\quad R=\lceil N^{K-\delta/2}\rceil .
$$
Given $W,X$ draw $L$ conditionally independent records $P_j$. For each record draw $T$ independent further completions from $X\mid W,P_j$, with independent alarms. Accept a flagged record when none of these alarms fires. Let $I$ be the first accepted index, or zero if there is none. This splits the expectation exactly into terms $F\mathbf1_{\{I=j\}}$ for $0\le j\le L$. When $c\ge N^{-\delta/300}$, each trial succeeds with probability at least $N^{-\delta/300}(1-TN^{-\delta})$. Thus (1) yields
$$
 \mathbb E[F^2\mathbf1_{\{I=0\}}]\le\widetilde O(VN^{-\delta}).
$$
Estimate this term directly with $R$ independent experiments given $W$.

For $j>0$ the same experiment can start with $P_j$ from its marginal, then $X$ conditional on $W,P_j$, the other records conditional on $W,X$, and all the alarm draws. Set $f_j(P_j)=\mathbb E[F\mathbf1_{\{I=j\}}\mid W,P_j]$. Alarms on record $j$ are independent of $X$ given that record and $W$. Conditional Cauchy–Schwarz gives
$$
 |f_j(P_j)|^2\le b(W,P_j)(1-p)^{2T}p\,\mathbb E[F^2/h\mid W,P_j],
 \qquad \mathbb E f_j^2\le\widetilde O(V/T),
$$
using $p(1-p)^{2T}\le1/T$.

## Two sample sizes

For each $j>0$ independently draw $M$ marginal records $P^{(i)}$ given $W$, and form their mean flag $\bar b$. Return zero if it vanishes. Otherwise select $R$ uniform flagged positions with replacement. For each position run an independent completion with this as record $j$, including all the tests. Average $\bar b F\mathbf1_{\{I=j\}}$. Conditional on the list this has expectation $M^{-1}\sum_i f_j(P^{(i)})$ because unflagged positions contribute zero. The variance of that mean averaged over models is at most $\widetilde O(V/(MT))$. Additional variance given the list is bounded by
$$
 \frac{\bar b}{RM}\sum_i b(W,P^{(i)})\,\mathbb E[F^2\mid W,P^{(i)}].
$$
Expanding $\bar b$, equal indices cost at most $\mathbb E F^2/(MR)$. Distinct indices cost at most $\mathbb E[F^2 a(W)]/R$ by conditional independence. Even multiplying the largest per-term variance by $(1+L)^2$ gives $\widetilde O(VN^{-K})$. The same bound holds for a fixed sum of contributions.

## Work and limits

There are $LM$ initial records and $O((L+1)^2R(T+1))$ further calls. Both counts are $O(N^{K-\delta/10})$. Since $K-\beta_k=1/(4\beta_k)\to0$, a rational $\beta$ strictly between $K-\delta/10$ and $\beta_k$ exists for every sufficiently large $k$. All candidates and alarms in one round can be generated in parallel. Compute first successes and flag ranks by prefix sums. Use sorted requests and copying for list lookup, scaling sufficiently long random words to select ranks with negligible error. Thus the stated round bound gives the required work, including printing, since $t_I=\Omega(N^2)$.

For numerical comparison one may couple independent completions for every record and every one of the $R$ slots before selecting positions. This costs only a polynomial union bound in the proof. Only selected completions are computed. Arbitrary polynomial confidence and precision, bounded outputs and the regular noise floor suffice for the final clipping and rounding as in Theorem 25.

This criterion still requires finding suitable records. For the original saturated window, taking the entire sign pattern as $P$ makes the completion deterministic. At each hit with indicator $h$ one then has $p=1$, so this choice fails the last test in (1) whenever hits carry a nonnegligible fraction of $V$.

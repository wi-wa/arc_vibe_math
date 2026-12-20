# STATEMENT

**Theorem 44.** Fix a [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|transfer record]] $M$ and test $e$. Suppress $N,m$ and write $\mu_e=\mu_e(W,Y_e)$. The minimum squared error among all real-valued decoders of $(M,e,Y_e)$ with unrestricted computation is
$$
 I_e(M)=\mathbb E\operatorname{Var}(\mu_e\mid M,Y_e).
$$
Every decoder, including one using independent coins, satisfies
$$
 a_e=I_e(M)+\mathbb E\big[(D-\mathbb E[\mu_e\mid M,Y_e])^2\big].
$$

For every test independent of the joint pair $(W,M)$, one common function $g_M(x)=\mathbb E[F_W(x)\mid M]$ attains this minimum by integration against the disclosed law.

In particular take independent fair signs $\sigma_1,\ldots,\sigma_n$ on the reference tape. Let $Y_e=(Y_i)_{i\le n}$ with the pairs $(\sigma_i,Y_i)$ independent across coordinates and independent of $(W,M)$. All other tape bits remain fresh. Write
$$
 z_i=\mathbb E[\sigma_i\mid Y_i],\qquad p_i=\mathbb E z_i^2,\qquad
 p_S=\prod_{i\in S}p_i,\qquad
 c_S(W)=\mathbb E_{X\sim P_N}\left[F_W(X)\prod_{i\in S}\sigma_i\right].
$$
With $p_\emptyset=1$,
$$
 \begin{aligned}
 I_e(M)&=\sum_{S\subseteq[n]} p_S\,\mathbb E\operatorname{Var}(c_S(W)\mid M),\\
 V_e&=V_{\rm ref}-\sum_{S\ne\emptyset}p_S\,\mathbb E[c_S(W)^2].
 \end{aligned}
$$
Thus among these channels with $p_i\le p<1$, independent reveals with probability $p$ simultaneously maximise $I_e(M)$ for every record and minimise $V_e$. Also $V_e\ge(1-p)V_{\rm ref}$.

# PROOF

Put $B=\mathbb E[\mu_e\mid M,Y_e]$. Conditional on $M,Y_e$, the residual $\mu_e-B$ has mean zero and is independent of the decoder's fresh coins. The cross term with $D-B$ vanishes. Taking $D=B$ attains the minimum. Under independence the conditional law of $W$ given $M,Y_e$ equals its law given $M$. Therefore
$$
 B=\sum_x Q_{e,Y_e}(x)\,\mathbb E[F_W(x)\mid M].
$$
This identity uses no restriction on the computation that produced $M$.

Integrate out the other tape bits and expand the resulting function of the signs in the orthonormal Walsh basis. Its coefficients are $c_S(W)$. Conditional expectation replaces each monomial by $z_S=\prod_{i\in S}z_i$, so
$$
 \mu_e-B=\sum_S\big(c_S(W)-\mathbb E[c_S(W)\mid M]\big) z_S .
$$
Distinct $z_S$ are orthogonal since the $z_i$ are independent and centred. Their squared norms are $p_S$. Squaring and averaging proves the first sum. Given $W$, total variance subtracts the variance of $\mu_e$ over the disclosure from the reference variance. The same orthogonality gives the second sum, with the constant omitted.

Each nonempty support has $p_S\le p$. By Parseval the sum of squared nonconstant coefficients is bounded by the reference variance at fixed $W$, since averaging over the remaining bits can only decrease variance. This proves the noise bound. The two sums are respectively increasing and decreasing in each $p_i$, and revealing a sign with probability $p$ has $p_i=p$.

# RELATION TO MOTIVATION

Revealing each sign with probability $1/4$ and independently reporting each sign correctly with probability $3/4$ through symmetric flips both give $p_i=1/4$. In the first experiment $z_i$ is zero or a sign. In the second it is a sign times $1/2$. The optimal errors and noises agree for every fixed record. [[DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK|Question 14]] asks whether the work agrees.

The first error decomposition holds for a matched environment as well. There the disclosure may change the posterior law of the weights given $M$, so the common integral formula need not hold. Even when it holds, evaluating the integral can be expensive.

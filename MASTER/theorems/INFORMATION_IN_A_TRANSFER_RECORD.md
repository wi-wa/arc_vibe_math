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

Revealing each sign with probability $1/4$ and independently reporting each sign correctly with probability $3/4$ through symmetric flips both give $p_i=1/4$. In the first experiment $z_i$ is zero or a sign. In the second it is a sign times $1/2$. The optimal errors and noises agree for every fixed record. For the initialized ReLU network [[ORDER_ONE_CHANNEL_CONVERSION|Theorem 48]] proves equality of the work exponents through order one. [[DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK|Question 14]] asks about the higher orders.

The first error decomposition holds for a matched environment as well. There the disclosure may change the posterior law of the weights given $M$, so the common integral formula need not hold. Even when it holds, evaluating the integral can be expensive.

## Capacity and entropy of a finite record

The following application of [[resources/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY.md|Simultaneous adelic comparison and arithmetic tensor geometry]] separates two measures of record length from the work of using it. Use the paper's ordinary and cone functionals (Definitions 1.2, 3.7 and 3.9–3.13) and natural logarithms. Let $x$ be a uniform tape on $d$ words containing all the finite randomness at a fixed budget and width. Write $M=f(x)$, where $f$ factors through the allowed model and compiler coins. A disclosure $Y$ may depend on the same tape.

Take a unit vector $e$, a closed sector $I$ of positive length inside $n\cdot e>0$, and $h>0$. Give the tape sector $I$ and place its basis label at $0$ and the message at $he$. Then
$$
 T_f=\sum_x[x]_0[f(x)]_{he},\qquad
 \Pi(T_f)=h\log|\operatorname{im} f|,\qquad
 \Pi^{\rm cone}_I(f)=h W_I(e)\operatorname{Ent}(M),
 \quad W_I(e)=\int_I n\cdot e\,d\theta/2 .
$$
Indeed, the first label separates the assignments and all entries are integral. A shared message label at both points gives $T_f$ by mapping $[m]$ at zero to the sum of its preimages. Conversely, map one representative of each fibre to its label and the other vectors to zero. These integral restrictions and the shared-label formula give the ordinary value. One can also add a copy of $f(x)$ at zero for free by a local basis embedding with a left inverse. The initial tape alone has cone value zero, so Proposition 3.17 of the paper bounds the cone value above by the displayed expression.

For the reverse inequality, fix the rear distance $R$ in the cone construction, with tape labels on $S=\{0\}\cup D_I(R)$. Write $b_m=|f^{-1}(m)|$ and $p_m=b_m/d$ on the support. In $n$ copies with $d\mid n$, project the message leg onto words with exactly $np_m$ occurrences of $m$. There are
$$
 K_n=n!/\prod_m (np_m)!\quad\text{such words, each with}\quad J_n=\prod_m b_m^{np_m}
$$
preimages. At each point of $S$ relabel the surviving tape words by their message word and index in its fibre. This splits the restriction into a shared $K_n$-label on $S\cup\{he\}$ and an independent $J_n$-label on $S$. Monotonicity and additivity give
$$
 n\Pi_R(T_f)\ge W(S\cup\{he\})\log K_n + W(S)\log J_n .
$$
First let $n$ tend to infinity at fixed $R$. The log counts per copy tend to $\operatorname{Ent}(M)$ and $\log d-\operatorname{Ent}(M)$. Subtract $W(S)\log d$ and then let $R$ tend to infinity. The width difference tends to $hW_I(e)$ by §3.3 of the paper, giving equality.

If $Y$ is already present at $he$, subtracting the formula for $Y$ from that for $(Y,M)$ gives increment $hW_I(e)\operatorname{Ent}(M\mid Y)$. A duplicate at the same point costs zero. So does appending any deterministic local calculation by a basis embedding, even parity of $s$ separate bits, which needs at least $s$ input edges. Equal entropies also allow different risks. For two independent fair bits, with the first as target, storing the first gives zero error and storing the second gives optimal squared error $1/4$.

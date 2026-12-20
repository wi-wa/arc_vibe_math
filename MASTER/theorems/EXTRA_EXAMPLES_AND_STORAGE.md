# STATEMENT

**Theorem 50.** Fix a dyadic $0<p<1$ and an integer $h\ge1$. Draw $r\ge h$ inputs independently conditional on the same hidden [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|sign environment]]. Give both parties the entire list, including quantile signs, and independent coins. The encoder can use all initial and trained weights as well. Use one of the following models.

1. Freeze the hidden matrices of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] at any fixed depth $d\ge1$. Take a bounded number of readout steps
$$
 a\gets a-\eta(a^\top v_{T^l}-y)v_{T^l},\qquad v_D=h_d(D)/\sqrt N ,
$$
where $h_d$ is the final hidden vector. The bounded labels, bounded rates and indices can depend on the first $h$ inputs, the hidden matrices and independent auxiliary randomness. They have no other dependence on the environment or initial readout.
2. At depth one make the simultaneous step of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]] on the first input. One can take $h=1$, or any fixed $h$ while ignoring examples $2,\ldots,h$ in optimization.

The matched target $\mu_W(Y)$ uses the clipped network. All information from initialization or training beyond the free items that reaches the decoder counts toward the $s$-bit message. In particular, initial-weight-dependent labels are charged when retained. The decoder is unrestricted computationally, and the same applies to the encoder.

Set
$$
 q_t=\frac p{p+(1-p)2^{1-t}},\qquad
 \theta=\frac{1-q_r}{1-q_h}=\frac{q_r}{q_h}2^{h-r}.
$$
For $j=1,2$ there are positive constants $c_j,b_j,C_j,N_0$, independent of $N,r$, such that for **every** $N\ge N_0$ and **every finite** $r\ge h$,
$$
 s\le c_jN^j\quad\Longrightarrow\quad
 \mathbb E(D-\mu_W(Y))^2\ge b_j\theta^j.
$$
Conversely, a record of $O(N^{j-1}(1+\log(1/\theta)))$ bits attains error at most $C_j\theta^j$. The upper bound relies on free access to all the examples. Use the fixed-precision arithmetic of [[GRADIENT_ARCHITECTURE]] for the updates. Both results hold for the quantile grid, with the same latent signs at rounded zero as in [[TRANSFER_UNDER_DISTRIBUTION_SHIFT]], and in the corresponding real Gaussian experiment. There is no upper limit such as polynomial growth on $r$. No additional examples enter optimization or the choice of its parameters.

# PROOF

Only the first $h$ examples can affect training. First we obtain a correlation bound at this fixed count. Additional examples reduce posterior uncertainty by an exactly calculable factor. We use that factor on the printed target itself so even exponentially small risks do not require a uniform coupling over the extra data.

## 1. Posterior and the fixed-sample correlation

Let $A_i^{(t)}$ be the indicator that the first $t$ signs at $i$ agree and $\tau_i$ the first sign. If they disagree, $J_i=0$ is known. If they agree, their likelihood under $J_i=1$ relative to $J_i=0$ is $2^{t-1}$. Thus the posterior on the active coordinates, those with $A_i^{(t)}=1$, consists of independent Bernoulli variables of parameter $q_t$. All magnitudes and lower quantile randomness give no further information conditional on the signs. Define
$$
 Z_i^{(t)}=A_i^{(t)}\tau_i\frac{J_i-q_t}{\sqrt{q_t(1-q_t)}},\quad
 P_1^{(t)}=Z^{(t)},\quad
 P_2^{(t)}=Z_L^{(t)}(Z_R^{(t)})^\top
$$
with the halves $L,R$ of [[QUADRATIC_STORAGE_AFTER_TRAINING|Theorem 47]]. Given the first $t$ inputs these coordinates are independent, centred and have conditional second moments $A_i^{(t)}$. Distinct entries of each $P_j^{(t)}$ are orthogonal, and all nonzero entries have squared norm one.

Use the real Gaussian initialization even when the network on which the message depends is rounded. Write $A_1=[U\ V]$, $a$ for the initial readout and
$$
 b=(A_2^\top/\sqrt N)\cdots(A_d^\top/\sqrt N)a,\quad
 B_1=A_1^\top b/N,\quad B_2=U^\top\operatorname{diag}(b)V/N^{3/2},
 \qquad R_j^{(t)}=\langle B_j,P_j^{(t)}\rangle_F .
$$
For $d=1$ use $b=a$. Because $b$ is independent of $A_1$ and $\mathbb E\|b\|^2=N$, $\mathbb E\|B_1\|^2=1$ and $\mathbb E\|B_2\|_F^2=|L||R|/N^2$. In particular $\|R_j^{(t)}\|_{L^2}\le1$ uniformly in $t$. Conditioning on the initialization and inputs leaves the posterior distribution of the indicators unchanged.

We first show, at **fixed** $h$,
$$
 \mathbb E[R_j^{(h)}\mu_W(Y)]\ge\delta_j>0
 \tag{1}
$$
for all sufficiently large $N$. Denote $Z=Z^{(h)}$. For any of the first $h$ inputs $T^l$ and the matched fresh input $X$ in the real experiment,
$$
 \mathbb E Z_iT_i^l=0,\qquad
 \mathbb E Z_i X_i=\kappa_h=\sqrt{2/\pi}\sqrt{p(1-p)2^{1-h}} .
$$
The first equation follows by posterior centring. Only $J_i=1$ contributes to the second, giving $\sqrt{2/\pi}\,p\sqrt{(1-q_h)/q_h}$. The law of large numbers gives inner products divided by $N$ tending to these constants and half of them on each half. The squared norm of $Z$ divided by $N$ tends to $\Pr(A_i^{(h)}=1)$.

For a given $j$, start with $g_1=A_1 Z/\sqrt N$ for $j=1$, or $g_1=(UZ_L/\sqrt N)\odot(VZ_R/\sqrt N)$ for $j=2$. Propagate $g_\ell=A_\ell g_{\ell-1}/\sqrt N$ linearly to $u=g_d/\sqrt N$. In parallel define the ReLU features $h_0(D)=D$, $h_\ell(D)=(A_\ell h_{\ell-1}(D)/\sqrt N)_+$ and $v_D=h_d(D)/\sqrt N$. The normalizations give exactly $R_j^{(h)}=a^\top u$. For one row at layer one and input $D$, the expected product of the two propagated coordinates is
$$
 \frac{Z^\top D}{2N}\quad(j=1),\qquad
 \frac{(Z_L^\top D_L/N)(Z_R^\top D_R/N)}
      {\sqrt{2\pi\|D\|^2/N}}\quad(j=2).
$$
The first equality is Gaussian sign symmetry and the second is obtained by regressing the two independent Gaussian block projections on the standardized preactivation $G$. Their conditional product mean is $(Z_L^\top D_L/N)(Z_R^\top D_R/N)(G^2-1)/(\|D\|^2/N)$, and $\mathbb E[G_+(G^2-1)]=1/\sqrt{2\pi}$. The value for zero input is zero. Row averaging gives convergence to these expectations on bounded normalized norms since fourth moments of the linear and ReLU factors and all fixed moments of the product of two Gaussian factors are bounded there. At each subsequent layer the conditional expected product is half the preceding normalized inner product by simultaneous sign reversal. Its conditional variance as a row average is bounded by three times the product of the preceding normalized squared lengths divided by $N$ by Gaussian fourth moments. For the lengths themselves, each later conditional mean of the normalized squared length equals its previous value for the linear vector and half for the ReLU vector, with conditional variance bounded by three times the square of that previous value divided by $N$. This inductively controls all norms and inner products jointly for the fixed input list. In particular, $\|u\|$ and $\|v_D\|$ are bounded by constants with probability tending to one and
$$
 u^\top v_{T^l}\to0,\qquad u^\top v_X\to
 \gamma_j=2^{1-d}
 \begin{cases}
 \kappa_h/2 & j=1,\\
 \kappa_h^2/(4\sqrt{2\pi}) & j=2.
 \end{cases}
$$

In the frozen model, given all inputs, hidden matrices, disclosure and auxiliary randomness, the output before clipping is $a^\top w+c$. Indeed a step maps the current readout by the linear part $I-\eta v_{T^l}v_{T^l}^\top$ and translation $\eta y v_{T^l}$. Applying the transposed linear parts in reverse order to $v_X$ shows $w=v_X+\sum_{l=1}^h\lambda_l v_{T^l}$. The coefficients and $c$ are bounded on the preceding bounded-norm event by induction over the fixed number of bounded steps. The selection rule ensures their independence of the initial readout under this conditioning. In the simultaneous model, Theorem 46, §5 gives the same affine form up to $o(1)$ in clipped $L^2$ with $w=v_X-\lambda v_{T^1}$ and $c=\lambda$, using the matched coefficient $\lambda=\lambda_1$ there. The extra $h-1$ samples affect the witness and leave that calculation intact.

In each model $u^\top w\to\gamma_j>0$, and $\|w\|$ is bounded above and away from zero with probability tending to one. Gaussian integration by parts in the initial readout against the clipped affine score gives conditional correlation $(u^\top w)\Pr_a(0<a^\top w+c<2)$ with a uniform positive lower bound there. The complement costs $o(1)$ by Cauchy–Schwarz. The same bound holds for the finite output by Theorem 46, §6 and Cauchy–Schwarz with the unit second-norm bound on the witness. For frozen hidden layers use exactly the labels, rates and indices selected in the finite run also in the real calculation. Conditional on the hidden Gaussian matrices, inputs and auxiliary randomness these choices are independent of the initial readout. The fixed number of forward ReLU and readout operations only amplify grid errors polynomially on polynomial boxes. The frozen case uses no reverse comparison of hidden gates. Thus (1) follows, averaging the fresh input conditional on $Y$. Only the first $h$ samples and one fresh draw were coupled here.

## 2. What the extra examples remove

Condition on the first $h$ examples, all initialization and the auxiliary coins, so the trained network is fixed. On the active coordinates the fresh signs $\sigma_i$ have independent marginals with means $q_h\tau_i$ and variances $1-q_h^2$. Their standardized values $\xi_i=(\sigma_i-q_h\tau_i)/\sqrt{1-q_h^2}$ satisfy
$$
 \mathbb E[\xi_i\mid Y,T_{\le h}]
 =\sqrt{\omega}\,Z_i^{(h)},\qquad \omega=\frac{q_h}{1+q_h}<1/2 .
$$
Indeed the conditional sign mean is $J_i\tau_i$. Integrate out magnitudes and inactive fresh signs in the output. Products of the $\xi_i$ over the active coordinates form an orthonormal basis. Expanding in that basis, then averaging conditional on the disclosure, gives
$$
 \mu_W(Y)=\sum_S\omega^{|S|/2} f_S\prod_{i\in S}Z_i^{(h)},\qquad
 \sum_S f_S^2\le4 .
 \tag{2}
$$
The bound follows by conditional Jensen and Parseval. Inactive coordinates have known $J_i=0$. This identity also holds exactly at rounded zeros because the quantile sign is a tape bit and the output may ignore it.

Split each active $Z_i^{(h)}=m_i+w_i$ with $m_i=\mathbb E[Z_i^{(h)}\mid T_{\le r}]$. Conditional on activity at $h$ the probability of remaining active at $r$ is $q_h/q_r$, since $J_i=1$ implies both activities. The posterior variance of $J_i$ at $r$ is $q_r(1-q_r)$ on continued activity and zero otherwise. Hence
$$
 \mathbb E w_i^2
 =\frac{q_h}{q_r}\frac{q_r(1-q_r)}{q_h(1-q_h)}=\theta,\qquad
 \mathbb E m_i^2=1-\theta,\qquad
 \mathbb E m_i w_i=\mathbb E m_i=\mathbb E w_i=0
$$
under the conditioning at the start of this section. The pairs $(m_i,w_i)$ are independent across coordinates.

Expand (2) by this split and retain the terms with fewer than $j$ factors $w_i$. For fixed extra examples $w_i$ vanishes at inactive coordinates and otherwise is a scalar multiple of $Z_i^{(r)}$. Thus the retained terms give precisely the conditional projection onto degrees below $j$ in the posterior basis after all examples. The discarded terms are pairwise orthogonal after averaging over the extra examples and the disclosure. Their squared norm is
$$
 \sum_S\omega^{|S|}f_S^2\,\Pr\{\operatorname{Bin}(|S|,\theta)\ge j\}
 \le 4\sup_{l\ge j}\omega^l\binom lj\,\theta^j\le C_j\theta^j .
 \tag{3}
$$
For the first inequality use the expected number of successful $j$-subsets. This is an averaged estimate, sufficient for the risk and projection arguments below.

The retained coefficient vector, padded at inactive indices, has dimension $d_1=1$ or $d_2=N+1$ and norm at most two for each realization by conditional Parseval. Write $d=d_j$ and $r_0=\theta^{j/2}$. Round to the nearest multiple of $r_0/\sqrt d$ in each entry, for error norm at most $r_0/2$. Count only the integer vectors $k$ with $\|k\|_2\le (2/r_0+1/2)\sqrt d$. The disjoint unit cubes around such vectors lie in the ball of radius $(2/r_0+1)\sqrt d$. Its volume is at most $(C/r_0)^d$ by integrating $\exp(-\|x\|^2/(2(2/r_0+1)^2))$, which is at least $\exp(-d/2)$ on this ball. Thus one can index the list with $O(d(1+\log(1/\theta)))$ bits. Posterior orthogonality and (3) prove the upper bound. Finite computations can enumerate the tapes and the finite list. All coefficients involve rational probabilities and square roots of positive rationals, so comparisons for rounding can be made exactly by algebraic arithmetic. The returned real value may also be rounded to error $O(r_0)$ if needed. Unbounded computation is used here. When $r$ is large the decoder must be allowed the requisite precision.

## 3. Lower bound uniform in $r$

Conditional on $Y,T_{\le h}$ one has the exact identity
$$
 \mathbb E[Z_i^{(r)}\mid Y,T_{\le h}]=2^{(h-r)/2} Z_i^{(h)} .
$$
Both sides vanish on inactivity at $h$. Otherwise the left side is a function of $J_i$ with posterior mean zero by the tower property. At $J_i=1$ the ratio of the two standardized values is $\sqrt{(1-q_r)q_h/(q_r(1-q_h))}=2^{(h-r)/2}$, which determines the equality on a two-point law. Extra examples factor by coordinate given the environment and are conditionally independent of initialization and the target. Using (1) at fixed $h$ gives
$$
 \mathbb E[R_j^{(r)}\mu_W(Y)]
 =2^{(h-r)j/2}\mathbb E[R_j^{(h)}\mu_W(Y)]
 \ge \delta_j q_h^{j/2}\theta^{j/2}.
 \tag{4}
$$
The last inequality uses $q_r\le1$. The exact multiplier applies to the **finite** target, so no rounding error depending on $r$ was introduced.

Let $D_j$ be the projection of the decoder as a function of $Y$ onto the span of entries of $P_j^{(r)}$ given all $r$ inputs, independent coins and the message. The projection uses the posterior given the inputs, which is unchanged by conditioning further on initialization, trained weights or message. In particular,
$$
 \mathbb E[D R_j^{(r)}]=\mathbb E[D_j R_j^{(r)}],\qquad
 \|D_j\|_{L^2}\le \sqrt e+C\theta^{j/2},
 \qquad e=\mathbb E(D-\mu_W(Y))^2 .
$$
Indeed (3) bounds the projection of the target onto the indicated span, which contains only degree $j$, and orthogonal projection contracts $D-\mu_W$. This uses (3) after averaging, without requiring the same tail estimate conditional on every extra training list.

For $j=1$ take side information $S$ consisting of the full examples, all independent coins and $b$. For $j=2$ give $U$ as well. Conditional on $S$, the coefficient array $B_1$ is a centred Gaussian vector of covariance $\|b\|^2 I/N^2$, whose operator norm has expectation $1/N$. For $B_2$ truncate $b_i$ at $H$ by replacing it by $b_i\mathbf1_{\{|b_i|\le H\}}$. The coefficient covariance after truncation has expected operator norm $O(H^2/N^2)$ since the independent columns have conditional covariance $N^{-3}U^\top\operatorname{diag}(\widetilde b_i^2)U$ and $\mathbb E\|U\|_{\rm op}^2=O(N)$ by Gaussian net bounds. The truncation costs $O_d(1/H)$ in witness $L^2$ since
$$
 \mathbb E\|B_2-\widetilde B_2\|_F^2
 =\frac{|L||R|}{N^3}\sum_i\mathbb E[b_i^2\mathbf1_{\{|b_i|>H\}}]
 \le O_d(H^{-2}).
$$
To check the fourth moments, each multiplication by an independent normalized Gaussian matrix has conditionally iid normal outputs of variance the preceding squared length divided by $N$. The expected square of that normalized squared length therefore grows by the factor $1+2/N$ per multiplication. Starting from the initial Gaussian readout, all coordinate fourth moments are bounded at fixed depth.

For a centred Gaussian array $G$ conditional on $S$, with conditional covariance norm $\lambda(S)$, any $s$-bit message $M$ satisfies
$$
 \mathbb E\|\mathbb E[G\mid M,S]\|^2\le 2s\log(2)\,\mathbb E\lambda(S).
$$
At fixed $S$ and a message of probability $u>0$, Jensen applied to the exponential in the unit direction of the conditional mean bounds $t\|\mathbb E[G\mid M,S]\|$ by $t^2\lambda(S)/2+\log(1/u)$ for $t>0$. Optimize and average using the entropy bound $s\log2$. Apply this to $B_1$ or $\widetilde B_2$. Given the data, coins and message, the coefficients of $D_j$ in the active orthonormal basis are fixed, with Euclidean norm equal to its conditional second norm. Thus in pairing them with the witness one can take the conditional mean of its coefficient array given $M,S$ and apply Cauchy–Schwarz. For the truncation error use Cauchy–Schwarz with $D_j$ as well. This gives
$$
 |\mathbb E[D R_j^{(r)}]|
 \le (\sqrt e+C\theta^{j/2})
 \begin{cases}
 C'\sqrt{s/N} & j=1,\\
 C'/H+C'H\sqrt{s}/N & j=2 .
 \end{cases}
$$
The independence used here is joint independence of the coefficient arrays, message and initialization **from the environment** given the training inputs and independent coins. The message can be a function of the coefficient arrays. The environment-dependent factors $P_j^{(r)}$ are handled by conditional orthogonality alone.

Fix $H$ sufficiently large for $j=2$ and then $c_j$ small enough that, for $s\le c_jN^j$, the coefficient of $\theta^{j/2}$ on the right is at most $\delta_j q_h^{j/2}/2$. As $|\mathbb E[(D-\mu_W(Y))R_j^{(r)}]|\le\sqrt e$, equation (4) yields $\sqrt e\ge c'_j\theta^{j/2}$. All constants are independent of $r,N$. The argument requires no concentration over an increasing list, no uniform pointwise bound for $Z_i^{(r)}$, and no union bound for rounding across the $r-h$ extra examples.

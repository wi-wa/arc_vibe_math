# STATEMENT

**Theorem 49.** Fix a depth $d\ge1$ as in [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]]. Choose either direction of conversion between erasures and noisy signs in [[DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK|Question 14]]. In real arithmetic consider a target model and $m$ query models at the same width. All use the same independent downstream weights, comprising the later matrices and readout. Conditional on the chosen descriptions, the first-layer matrices of these $m+1$ models may be **arbitrarily jointly centered Gaussian**, with each individual matrix having independent standard normal entries. Their joint law is independent of the downstream weights. One can condition first on independent auxiliary randomness used to choose the descriptions and the coupling. Query models may use either the source test or the reference law. The target uses its actual test. Each erasure description is typical in that its revealed fraction differs from $1/4$ by at most $N^{-1/2}(1+\log N)^2$. There is no restriction on the sign patterns or alignment.

Write $\mu_t$ for the conditional fresh mean for model $t$, with $t=0$ the target. Let $m+1=M=N^{o(1)}$. For arbitrary coefficients $c_t$ fixed under the preceding conditioning, suppose $W=1+\sum_{t=1}^m|c_t|=N^{o(1)}$. Then
$$
 \left\|\mu_0-B-\sum_{t=1}^m c_t\mu_t\right\|_2
        \ \ge\ \frac{c_d}{MN} . \tag{1}
$$
Here $B$ may be any square-integrable function of the downstream weights and all first-layer responses to the corresponding input means, even of the target model. In fact the same bound allows observing any additional $N^{1+o(1)}$ fixed linear forms of the underlying first-layer Gaussian variables. The norm integrates over all model weights. The bound holds uniformly for all sufficiently large widths along such sequences.

Thus this linear span does not suffice for order $k\ge2$, even allowing arbitrary computation with the public responses in an additive term. The conclusion includes signed combinations of a subpolynomial number of ideal source and reference answers with subpolynomial sum of absolute coefficients. These restrictions matter. For example, the result leaves arbitrary nonlinear postprocessing and computations on the target residual matrix open. The grid consequence appears below.

Even after a final clamp the root mean squared error is at least $c_{d,\beta}/(WMN^{1+\beta})$ for each fixed $0<\beta<1/4$. The same obstruction holds for the rounded calls with the marginal law specified below. It excludes extending the linear combination in [[ORDER_ONE_CHANNEL_CONVERSION|Theorem 48]] to higher orders within this class. It leaves open whether the two unrestricted work exponents agree.

**Initialization control.** This is an obstruction for the stated combinations of calls. It leaves general short decoders open.

# PROOF

## Notation and the two distinct variance statistics

Let $X_t$ be the input under the chosen posterior sign law. Its coordinates are independent. A coordinate is a fair or biased sign times an independent absolute standard Gaussian. Its mean $m_{tj}$ is the posterior sign mean times $\sqrt{2/\pi}$ and its variance is $1-m_{tj}^2$. Write $m_t$ for the mean vector, $V_t$ for the diagonal covariance, and put
$$
 a_t=N^{-1}\operatorname{tr}V_t,\qquad b_t=N^{-1}\operatorname{tr}(V_t^2).
$$
For $h=2/\pi$ and $\delta_N=N^{-1/2}(1+\log N)^2$, the three laws give
$$
 \begin{array}{c|cc}
  &a_t&b_t\\ \hline
 \text{erasure}&a+O(\delta_N)& b_E+O(\delta_N)\\
 \text{noisy}&a&b_D\\
 \text{reference}&1&1
 \end{array}
 \qquad
 a=1-h/4,\quad b_E=1-h/2+h^2/4,\quad b_D=(1-h/4)^2 .
 \tag{2}
$$
In particular $b_E-b_D=3h^2/16>0$. The value of $a$ is common to both tests, as expected from [[INFORMATION_IN_A_TRANSFER_RECORD]].

Realize the joint first-layer matrices using a common standard Gaussian $G$ on a finite Euclidean space $\mathcal H$. There are isometries $R_{ti}\colon\mathbb R^N\to\mathcal H$ such that row $i$ of model $t$ acting on $x$ is $G^\top R_{ti}x$. For fixed $t$ the ranges over $i$ are mutually orthogonal, by independence within a matrix. Across models they may overlap in any way, by factorization of the joint covariance. Let $P$ project off the span of all $R_{ti}m_t$ and the extra observed directions. Its removed rank $r$ obeys $r\le N^{1+o(1)}$. The allowed additive term depends only on the downstream model and $(I-P)G$. The residual $PG$ is independent of these.

## A downstream test that detects the first layer

Write $A_2,\ldots,A_d$ for the unscaled later matrices and $a_{\rm out}$ for the unscaled readout as a column. Define
$$
 v^{(d)}=a_{\rm out},\qquad v^{(l)}=A_{l+1}^\top v^{(l+1)}/\sqrt N
       \quad (1\le l<d),\qquad v=v^{(1)} .
$$
Then $\mathbb E v_i v_j=\mathbf1_{i=j}$ by induction using independent later weights. The vector $v$ is independent of $G$. With $f(s)=\min(2,s_+)$, let $S$ be the unclipped final score. For a deterministic layer-$l$ activation $H$ before applying the remaining weights one has
$$
 \mathbb E_{\rm later}[v^{(l)} f(S)\mid H]
    = N^{-1/2} H\, g_{l,N}(\|H\|/\sqrt N). \tag{3}
$$
For $l=d$, Gaussian integration by parts gives $g_{d,N}(z)=\Phi(2/z)-1/2$ for $z>0$, extended by $1/2$ at zero. Given $H\ne0$, write $Z_j=A_{l+1,j}H/\|H\|$ for the independent standard row projections, and $Q=N^{-1}\sum_j\rho(Z_j)^2$, $\rho(z)=z_+$. The next hidden vector is $(\|H\|/\sqrt N)\rho(Z)$. Conditional on the projections the mean of row $j$ is $Z_j H^\top/\|H\|$. Substitution into (3) gives the recursion
$$
            g_{l,N}(z)=\mathbb E[Q g_{l+1,N}(z\sqrt Q)] .
$$
At $H=0$ both sides of (3) vanish. The functions are uniformly bounded and Lipschitz on $[0,\infty)$ since $g_{d,N}$ has bounded derivative and $Q$ has bounded moments of every fixed order. They are uniformly positive on every fixed compact interval for large $N$, by descending induction using $\Pr(Q\in[1/4,1])\to1$.

For $l=2,4$ let $\mathcal W_l(PG)$ denote the symmetric tensor of degree-$l$ Gaussian Wick products on $\operatorname{ran}P$. Its expectation is zero and its pairing with a deterministic symmetric tensor $D$ has variance $l!\|D\|_F^2$ by the Wick generating function as in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]]. Put
$$
 \Theta_{ti}^{(l)}=\mathbb E[\mu_t\,v_i\,\mathcal W_l(PG)].
$$
For each $t$, the vector $X_t$ has a direction $w=X_t/\|X_t\|$ independent of $s=\|X_t\|/\sqrt N$, since a standard Gaussian radius is independent of its absolute direction and the imposed signs are independent of both. In particular $s$ is the same normalized chi variable in every model. Write $d_2=N$, $d_4=N(N+2)$ for the radial moments $\mathbb E\|X_t\|^l$. With $\mathcal M_t^{(l)}=\mathbb E[(X_t-m_t)^{\otimes l}]$ we obtain estimates with constants $\alpha_{l,N}$ independent of model and row with $|\alpha_{l,N}|\gtrsim_d1$. Specifically,
$$
 \frac{\sqrt N\,d_l}{\alpha_{l,N}}\Theta_{ti}^{(l)}
     =(PR_{ti})^{\otimes l}\mathcal M_t^{(l)}+E_{ti}^{(l)},
 \qquad
 \|E_{ti}^{(2)}\|_F\le C_d,\qquad
 \|E_{ti}^{(4)}\|_F\le C_d\sqrt N. \tag{4}
$$

To prove (4), fix $w$ and put $Z_j=G^\top R_{tj}w$, independent standard normals. At the first hidden vector (3) gives after removing the common $1/\sqrt N$ factor the function
$$
            s\,\rho(Z_i)\,g_{1,N}(s\sqrt Q).
$$
Replace $\sqrt Q$ by $1/\sqrt2$. The error in $L^2(s,Z)$ is $O_d(N^{-1/2})$ by the uniform Lipschitz bound, $|\sqrt Q-1/\sqrt2|\le\sqrt2|Q-1/2|$, the bounded moments of $s$, and the fourth moment $O(N^{-2})$ of $Q-1/2$. Let $K_{j_1\ldots j_l}$ be the degree-$l$ tensor of correlations of this original function with the Wick products of the $Z_j$, integrating over $s,Z$. Bessel's inequality and the Wick norm give
$$
 \|K-\alpha_{l,N}e_i^{\otimes l}\|_F=O_d(N^{-1/2}),\quad
 \alpha_{l,N}=\mathbb E_s[s g_{1,N}(s/\sqrt2)]\,
                      \mathbb E_Z[\rho(Z)\mathrm{He}_l(Z)] .
$$
Here $Z$ on the right is scalar and $\mathrm{He}_l$ is the probabilists' Hermite polynomial. The last factors are $\phi(0)$ and $-\phi(0)$ for $l=2$ and $4$, respectively, by the half-normal moments. Positivity on compact intervals and concentration of $s$ give the lower bounds on $|\alpha_{l,N}|$.

Conditional expectation of $\mathcal W_l(PG)$ given the row projections is obtained by mapping each Wick coordinate through $e_j\mapsto PR_{tj}w$. This follows by conditioning the generating function $\exp(\langle u,PG\rangle-\|Pu\|^2/2)$. Consequently
$$
 \sqrt N\,d_l\, \Theta_{ti}^{(l)}
 = P^{\otimes l}\!
   \sum_{j_1,\ldots,j_l} K_{j_1\ldots j_l}
    (R_{tj_1}\otimes\cdots\otimes R_{tj_l})\,\mathcal M_t^{(l)}. \tag{5}
$$
Indeed integrating $w^{\otimes l}$ gives $\mathbb E X_t^{\otimes l}/d_l$ by radial independence, and replacing that raw moment by the centered one is exact after $P$ since $PR_{tj}m_t=0$ for every $j$. Before applying $P^{\otimes l}$ the ordered row tuples in (5) have orthogonal ranges. Therefore the error from the approximation of $K$ has Frobenius norm at most $O_d(N^{-1/2})\|\mathcal M_t^{(l)}\|_F$. Independence, centering and bounded fourth moments give $\|\mathcal M_t^{(2)}\|_F=O(\sqrt N)$ and $\|\mathcal M_t^{(4)}\|_F=O(N)$, the latter because only pairs or a single fourfold coincidence can contribute. This proves (4).

## Constraints on the span

Put $\lambda_0=1$, $\lambda_t=-c_t$ for $t>0$, and let $\eta$ denote the left side of (1). Define
$$
 C_{ti}=PR_{ti}V_tR_{ti}^\top P,\qquad
 T_{ti}=(PR_{ti})^{\otimes4}\mathcal M_t^{(4)},\qquad
 D_i=\sum_t\lambda_t C_{ti},\qquad F_i=\sum_t\lambda_t T_{ti}.
$$
For each fixed $l$ the tests $v_i$ times degree-$l$ Hermites of $PG$ are orthonormal after the usual Wick normalization. Every test is orthogonal to the allowed $B$ by conditioning on the downstream weights and $(I-P)G$. Thus Bessel gives
$$
 \sum_i\left\|\sum_t\lambda_t\Theta_{ti}^{(l)}\right\|_F^2\le l!\,\eta^2 .
$$
Using (4), dividing the resulting sum by $N$ and taking square roots, one obtains
$$
 \frac1N\sum_i\|D_i\|_F\le C_d(N\eta+W),\qquad
 \frac1N\sum_i\|F_i\|_F\le C_d(N^2\eta+W\sqrt N). \tag{6}
$$

The projection loses at most $r$ dimensions summed over rows of a fixed model. More precisely
$$
 L_{ti}=\operatorname{tr}(R_{ti}^\top(I-P)R_{ti}),\quad
 \sum_i L_{ti}\le r,\qquad
 |\operatorname{tr} C_{ti}-Na_t|\le L_{ti},\quad
 |\operatorname{tr}(C_{ti}^2)-Nb_t|\le 2L_{ti}. \tag{7}
$$
The first bound follows from orthogonality. For the others the nonzero eigenvalues of $C_{ti}$ agree with those of $V_t^{1/2}R_{ti}^\top PR_{ti}V_t^{1/2}$. This matrix is between 0 and $V_t\le I_N$ and has trace deficit at most $L_{ti}$. Its trace-square deficit is at most twice this by cyclicity and the operator norm bound.

Let $S_i$ be the span of the ranges of the $PR_{ti}$ over $t$, of dimension at most $MN$. All tensors for row $i$ are supported there. Taking the trace of $D_i$ on $S_i$ costs at most $\sqrt{MN}\|D_i\|_F$. Contracting $T_{ti}$ with the identity on $S_i$ twice gives
$$
        (\operatorname{tr} C_{ti})^2+2\operatorname{tr}(C_{ti}^2)
            +\sum_j\kappa_{tj}\|PR_{ti}e_j\|^4
        =N^2a_t^2+O(N(1+L_{ti})), \tag{8}
$$
where $\kappa_{tj}=\mathbb E(X_{tj}-m_{tj})^4-3V_{t,jj}^2$ are bounded. This is the fourth-moment expansion for independent centered coordinates. The double contraction of $F_i$ costs at most $MN\|F_i\|_F$. Thus by (6)–(8),
$$
 \begin{aligned}
 \left|\sum_t\lambda_t a_t\right|
    &\le C_d\!\left(\sqrt{MN}\,\eta+W\sqrt{M/N}+Wr/N^2\right),\\
 \left|\sum_t\lambda_t a_t^2\right|
    &\le C_d\!\left(MN\eta+WM/\sqrt N+W(1+r/N)/N\right).
 \end{aligned} \tag{9}
$$

A further constraint comes from a trace on the span of the compressed covariance matrices. Regard $T_{ti}$ as an operator on the symmetric matrices on $S_i$ with Frobenius inner product, grouping the first and last pairs of indices. The fourth-moment expansion gives
$$
 T_{ti}(X)=\langle C_{ti},X\rangle_F C_{ti}
             +2 C_{ti}X C_{ti}
             +\sum_j\kappa_{tj}\langle w_jw_j^\top,X\rangle_F w_jw_j^\top,
 \qquad w_j=PR_{ti}e_j .
$$
The second and third terms have operator norms $O(1)$. For the last term the map $X\mapsto(w_j^\top Xw_j)_j$ has norm at most one because compression by $PR_{ti}$ and diagonal extraction both contract Frobenius norm. The first term is a rank-one operator supported on $\operatorname{span}\{C_{ti}\}$. Denote by $U_i$ the span of these matrices over all $t$. Its dimension is at most $M$. Taking the trace of the compression of $F_i$ to $U_i$ therefore yields
$$
 \left|\sum_t\lambda_t\operatorname{tr}(C_{ti}^2)\right|
 \le \sqrt M\,\|F_i\|_F+C M W .
$$
Here the sum is the trace of the first terms, and restriction of an operator to a subspace cannot increase its Hilbert–Schmidt norm. Equations (6) and (7) now give
$$
 \left|\sum_t\lambda_t b_t\right|
 \le C_d\!\left(\sqrt M N\eta+W\sqrt{M/N}+MW/N+Wr/N^2\right). \tag{10}
$$

If $\eta\le c/(MN)$, all right sides of (9) and (10) are $O_d(c)+o(1)$. The $o(1)$ estimates use $M,W=N^{o(1)}$ and $r\le N^{1+o(1)}$. Put $s=\sum_{t\ {\rm source}}c_t$ and $t_*=\sum_{t\ {\rm reference}}c_t$. Since $W\delta_N=o(1)$, (2) and (9) imply
$$
      a(1-s)-t_*=O_d(c)+o(1),\qquad
      a^2(1-s)-t_*=O_d(c)+o(1).
$$
As $0<a<1$, these force $s=1+O_d(c)+o(1)$ and $t_*=O_d(c)+o(1)$. In (10) the left side is then at least $3h^2/16-O_d(c)-o(1)$ by (2), a contradiction for small enough $c=c_d>0$. This proves (1).

If $B$ depends only on the descriptions and auxiliary randomness, the same argument yields $c_d/(\sqrt M N)$ on the right in (1). The additional test $N^{-1/2}\sum_i v_i$ has norm one and expectation zero. Its correlation with every $\mu_t$ is the same and bounded below by a positive constant by (3), the convergence of $Q$ to $1/2$ and concentration of the input length. It follows that $|1-s-t_*|\le C_d\eta$. This replaces the second inequality of (9), whose factor $M$ was the largest.

## Finite precision and arbitrary source algorithms

Use the midpoint coupling in [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]], §5 for each model with its Gaussian first-layer realization, common downstream weights and correct test signs. The leading quantile bit fixes the input sign before rounding. With $b=\lceil\log_2(N+1)\rceil^2$, the printed conditional means and their real counterparts are negligibly close in $L^2$ by the polynomial arithmetic bound and conditional Jensen. The statement is uniform in each fixed disclosure, because a coordinate law is a mixture of the two sign-conditioned laws with mixture weights in $[0,1]$. The union over $N^{o(1)}$ models and multiplication by $W=N^{o(1)}$ preserve negligibility. This transfers (1) to the ideal grid answers in this joint coupling. A correction computed from the rounded *public Gaussian observations* remains orthogonal to the residual tests. A discontinuous correction using other bits of the weights need not be measurable with respect to these observations.

Suppose the $m$ source or reference algorithms used to form the linear combination all meet order $k\ge2$ in the actual model. Require each marginal pair of query weights and description, including all randomness used by the algorithm, to have its prescribed independent law up to negligible total variation. Matching only small numerical error in each weight would be insufficient for an arbitrary Boolean decoder. The corresponding root mean squared errors are then at most $\widetilde O(N^{-(k+1)/2})$ plus negligible terms by boundedness of printed outputs. No joint independence across calls is needed. The triangle inequality bounds the error of replacing all ideal means in a weighted sum by $m\max_t |c_t|$ times that bound for deterministic coefficients, or $mW$ times that bound for coefficients uniformly bounded as above under the conditioning. This is $o(1/(MN))$. Typicality of every erasure description holds jointly with negligible failure by mask concentration in each marginal and a union bound. The conditional estimate (1) on these descriptions therefore gives the same obstruction in the averaged risk. In particular a final operation that merely rounds an already valid range value to negligible error does not remove the obstruction.

## Extension to clipping after the affine combination

In fact the obstruction survives the final clamp. Let $S=B+\sum_{t>0}c_t\mu_t$ as above. For every fixed $0<\beta<1/4$,
$$
 \|\mu_0-f(S)\|_2 \ \ge\ \frac{c_{d,\beta}}{W M N^{1+\beta}}
 \tag{11}
$$
for large $N$. Thus an arbitrary subpolynomial family of these affine reductions followed by clipping and rounding still cannot reach order $k\ge2$ in either direction. The exclusions on adaptive or nonlinear reuse beyond this final clamp remain.

### A residual Hermite tail

Write $\mathcal F$ for the sigma-field generated by the downstream weights and $(I-P)G$. Let $\Pi_{\ge l,P}$ project onto degrees at least $l$ in $PG$ with arbitrary dependence on $\mathcal F$. For every fixed integer $l\ge1$ and any one of the models,
$$
                    \|\Pi_{\ge l,P}\mu_t\|_2 \le C_l N^{-l/4}. \tag{12}
$$
To see this, first remove only the directions $R_{ti}m_t$ of this model. Call the complementary projection $P_t$. Since $\operatorname{ran}P\subseteq\operatorname{ran}P_t$, every function of degree at least $l$ in $PG$ with arbitrary dependence on $(I-P)G$ belongs to the subspace of degrees at least $l$ in $P_tG$. This follows by expanding the additional independent Gaussian variables in an orthonormal Hermite basis. It suffices to prove the bound for $P_t$.

At fixed downstream weights and fixed $(I-P_t)G$, let $D$ be the input projection orthogonal to $m_t$, taking $D=I_N$ if $m_t=0$. For fixed $X_t=x$, the output is a bounded function of the independent standard normals $G^\top R_{ti}D x/\|D x\|$ if $D x\ne0$, and is fixed if $D x=0$. For an independent second input $x'$ the corresponding standard normal vectors are correlated coordinatewise by
$$
 \omega=\frac{\langle D x,D x'\rangle}{\|D x\|\|D x'\|},
$$
with cross-coordinate correlations zero. Matching Hermite multiindices pair with multiplier $\omega^{|\alpha|}$, hence the absolute inner product of the two degree-at-least-$l$ parts is bounded by $4|\omega|^l$, with zero understood for a vanishing projection. Integrate in the two inputs. The centered independent coordinate vectors $X_t-m_t$ have uniformly bounded moments. The numerator of $\omega$ has fixed $L^p$ norms $O_p(\sqrt N)$ by the centered-sum argument and the rank-one projection correction. Indeed a fixed unit linear form in $X_t-m_t$ has bounded moments by the subgaussian moment generating function for a centered signed half-normal, or by expanding its even moments using the squared-summable coefficients. Likewise $\|D X_t\|^2$ is at least $cN$ outside a negligible event by concentration of $\sum_j(X_{tj}-m_{tj})^2$ and subtraction of a single squared linear form. This proves $\mathbb E|\omega|^l=O_l(N^{-l/2})$ and (12).

Put $h_0=\mathbb E[\mu_0\mid\mathcal F]$ and $\delta=N^{-\beta}$. Then
$$
                  \Pr(|\mu_0-h_0|>\delta)
                   \text{ is negligible.} \tag{13}
$$
For this assertion use first the smaller sigma-field $\mathcal F_0$ with only $(I-P_0)G$ and the downstream weights, and $g_0=\mathbb E[\mu_0\mid\mathcal F_0]$. The preceding proof gave (12) for $P_0$ even conditionally on $\mathcal F_0$. For any requested failure exponent $A$ take $l$ so large that $N^{-l/2}\delta^{-2}=O(N^{-A-2})$. Degrees $1,\ldots,l-1$ form a Gaussian polynomial of conditional $L^2$ norm $O(N^{-1/4})$. Its fixed higher moments are bounded by the corresponding powers of this norm times a constant depending only on the degree and moment order, by the Wick contraction argument in [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]], equation (11). Markov at a sufficiently large fixed moment gives probability $O_A(N^{-A})$ for exceeding $\delta/8$ because $\beta<1/4$. The higher degrees have this bound by their second moment. Thus $|\mu_0-g_0|\le\delta/4$ with negligible failure. Since $\mathcal F_0\subseteq\mathcal F$ and the variables are bounded by two,
$$
 |h_0-g_0|\le \delta/4+2\Pr(|\mu_0-g_0|>\delta/4\mid\mathcal F).
$$
A further use of Markov proves (13).

### Interior probability

For some $c=c(d,\beta)>0$ the event
$$
               H=\{2\delta\le h_0\le2-2\delta\}
$$
satisfies $\Pr(H^c)\le C N^{-c}$. We include details because merely knowing the average noise is positive would not imply this estimate.

All posterior laws here can be generated from independent standard Gaussians by a uniformly Lipschitz coordinate map. For erasures use the identity or a signed absolute value. For noisy signs use the increasing quantile map $x=T(g)$ to the law with density $c_\pm\phi(x)$ on the positive and negative sides, $c_\pm\in\{1/2,3/2\}$. On $x>0$ the derivative is $\phi(g)/(c_+\phi(x))$. If $g\ge x$, it is at most two. If $g<x$, the upper tail identity makes it the ratio of Gaussian hazard rates $h(g)/h(x)\le1$, where $h(z)=\phi(z)/(1-\Phi(z))$. The rate is increasing since $1/h(z)=\int_0^\infty e^{-zu-u^2/2}\,du$. Reflect for $x<0$ and use continuity at zero. Thus the input map is at most 2-Lipschitz.

Conditional on the first $d$ matrices, the last hidden vector $H_d$ has uniformly bounded Lipschitz constant, $\mathbb E_X\|H_d\|^2\le C_dN$ and covariance trace at least $c_dN$ except with negligible failure. Use the row argument in Theorem 46, §3, inductively. At every layer the matrix norm is bounded by 10 outside exponentially small probability, and the independent row variances conditional on the previous layers average to at least one eighth of the preceding normalized trace except with negligible probability, by row symmetry and high fixed moments. The initial normalized trace is at least $1-2/\pi$. Thus with $u=a_{\rm out}/\sqrt N$, the final scalar has conditional input mean $b=u^\top\mathbb E_X H_d$ and variance $v=u^\top\operatorname{Cov}_X(H_d)u$. Over $u$, $b$ is centered normal with variance bounded by $C_d$, while $v$ lies in $[c_d',C_d']$ except with negligible probability by the Gaussian quadratic form estimates. The independent readout projection estimate of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] gives $\|\mu_0-g_2(b,v)\|_2=O_d(N^{-1})$ including bounded failures, where $g_2$ is the scalar Gaussian expectation of $f$.

For $|b|\le t\sqrt{\log N}$ and $v$ in the displayed strip, both $g_2(b,v)$ and $2-g_2(b,v)$ are at least half the Gaussian probability of $[1/2,3/2]$. The density formula bounds this below by $4\delta$ for all sufficiently large $N$ if $t>0$ is chosen sufficiently small in terms of $d,\beta$. The Gaussian tail of $b$ beyond this smaller window is $O_d(N^{-c})$ for some $c>0$. By Markov the projection error exceeds $\delta$ with probability $O_d(N^{-2+2\beta})$. Combining with (13) proves the claim.

### The localized tests

Since each $\mu_t\in[0,2]$, replacing $B$ by its truncation to $[-2W-3,2W+3]$ does not change the clamped prediction. Assume this bound. On $H$ outside the negligible event in (13), the target belongs to $[\delta,2-\delta]$. Therefore
$$
 \eta_H:=\|\mathbf1_H(\mu_0-S)\|_2
      \le C W\delta^{-1}\|\mu_0-f(S)\|_2+\text{negligible}.
$$
Indeed when the clamp changes $S$, the clamped error is at least $\delta$ while the unclamped error is $O(W)$.

In the tests leading to (6), replace the error by its restriction to $H$. On $H^c$ only the terms $\mu_t$ contribute since the tests are orthogonal to $\mathbf1_{H^c}B$. For symmetric coefficient tensors $D_i'$ with $\sum_i\|D_i'\|_F^2=1$, the test
$$
                 Z=\sum_i v_i\langle D_i',\mathcal W_l(PG)\rangle
$$
has second norm $\sqrt{l!}$ and fourth norm $O_{d,l}(1)$ by the fixed-degree Gaussian polynomial moment bound. As $H$ is $\mathcal F$-measurable, $\mathbf1_{H^c}Z$ still has degree $l$ in $PG$. By (12),
$$
 |\mathbb E[\mathbf1_{H^c}Z\mu_t]|
 \le \|\mathbf1_{H^c} Z\|_2\|\Pi_{\ge l,P}\mu_t\|_2
 \le C_{d,l}\Pr(H^c)^{1/4} N^{-l/4}.
$$
Taking the supremum over the tensors shows that (6) still holds with $\eta$ replaced by $\eta_H+C_d W\Pr(H^c)^{1/4}N^{-l/4}$ in the respective degree $l$ estimates. In (9) and (10) these added terms cost at most $C_d M W\Pr(H^c)^{1/4}=o(1)$. The same contradiction used for (1) gives $\eta_H\ge c_d/(MN)$. This proves (11). The finite-precision and source-decoder replacements above remain valid since the outer clamp is 1-Lipschitz.

# Enlarging one active site

**Status.** This proposed extension of [Theorem 56](../theorems/WINDOW_WITH_INACTIVE_FILL.md) keeps inactive sites at zero. The main points to check are the uniform selector count in §2 and the fallback probabilities in §§4–5. The final section of the construction explains why a vanishing exponent cannot simply be substituted into its work estimate. The original three-layer problem remains open.

Use all the Gaussian variables of the three-layer window in [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]], with $z$ stored in row form. Keep the original selector $q$, masks $g$, saturation threshold $q$, inactive zeros, hidden layers and original readout. In the variant below, with probability tending to one over the model, the only change in the real formula for **every** fresh input is at **one active site**. On that event all original active signs are used and the one exceptional sign has a larger saturation height. There is no extra fresh label. We give the precise width-independent operations, which also specify the architecture outside that event.

**Proposed result.** The variant is regular with $V_n\asymp n^{-(4p+5)}$, $p=d+3$, and is advice-free mechanistic at **every order including zero for $d=3$**. At any fixed $d\ge2$ the same conclusions hold for the orders in (2) of [[WINDOW_WITH_INACTIVE_FILL|Theorem 56]], in particular all sufficiently high orders. Theorem 24(b) and the simultaneous high-degree lower bound of [the joint degree estimate](#joint-degree-estimate) hold. The number of altered sites converges to one in every fixed positive moment, also on any of the positive-probability full selector bands of that lower bound.

The construction uses the distribution of $|u_i|$ among active sites of $A_{{\rm win},d}$. On a suitable smaller interval of $|u_iv_i|$ there are still many sites, but the expected number per unit interval of $\ln |u_i|$ tends to zero. Consequently the largest score dominates and the ratio of two empirical moments detects it. A second pair of moments covers the much less likely selectors where this procedure fails. The estimator groups samples by the signs of all substantially enlarged sites.

## 1. Formula

Write $n=N$, $L=1+\ln n$, $U_i=|u_i|$, $V_i=|v_i|$, $X_i=U_iV_i$, and $C_b(t)=\max(-b,\min(b,t))$ for $b\ge0$. Store $z$ as a $1\times n$ Gaussian matrix and put
$$
       Z=\bar z^\top 1,\quad
       q=\min(1,|(\bar z\mathbf1)\operatorname{mean} Z|),\qquad
       Q=\operatorname{mean}(Z^2),\quad R=\operatorname{mean}|Z|.
$$
In real arithmetic $q=\min(1,(\sum_i z_i/n)^2)$ exactly. Take $g_i=\min(q^2,(q|T|-X_i)_+)$ as before. To make a smaller selector radius define
$$
 \begin{split}
    C_i&=(R-X_i)_+,\qquad
    F=\bar z\big(C_{C_i}(Z_i)\big)_{i=1}^n,\qquad
    P=\operatorname{mean}\big((R-FU_i^2)_+\big),\\
    a_0&=\min(q|T|,64Q),\qquad a=\min(a_0,RP),\\
    D_i&=(a-X_i)_+,\qquad D_i^0=(a_0-X_i)_+,\qquad W=q^2R.
 \end{split}                                                     \tag{1}
$$
The letters $D_i,D_i^0$ here refer to scalar weights, distinct from $D=2^J$ sign patterns. For the first test and its fallback take
$$
 \begin{split}
 A&=\operatorname{mean}(D_i U_i),\qquad B=\operatorname{mean}(D_i U_i^2),\\
 A_0&=\operatorname{mean}(D_i^0),\qquad
 B_U=\operatorname{mean}(D_i^0 U_i),\qquad
 B_V=\operatorname{mean}(D_i^0 V_i),\\
 H_i^{(1)}&=\min(W,D_i,(2U_iA-B)_+),\\
 H_i^{(2)}&=\min\{(W-B)_+,D_i^0,
                        \max(2U_i A_0-B_U,2V_i A_0-B_V,0)\},\\
 H_i&=\max(H_i^{(1)},H_i^{(2)}).
 \end{split}                                                     \tag{2}
$$
Finally replace only the formula for $h^0$ by
$$
               h_i^0=g_i C_q(x_i)+ C_{H_i}\big(qR C_q(x_i)\big).
                                                                    \tag{3}
$$
All subsequent operations are exactly as in Theorem 24. All of (1)–(3) use allowed wide operations, with $\mathbf1$ formed from $u$. In particular (1) uses the same row twice, and $F\ge0$. Each site with $H_i>0$ is active. The sign at saturation is unchanged, with absolute value $qg_i+H_i$. When $H_i=W$, the second summand in (3) is simply $qR C_q(x_i)$ on the whole input range.

## 2. Scales and numbers of altered sites

Write $\nu$ for any quantity that is $O_s(n^{-s})$ for every fixed $s$. We first work with the real model. With failure probability $\nu$ the bounds
$$
   1/(2n)\le Q\le 2/n,\quad
   1/(2\sqrt n)\le R\le2/\sqrt n,\quad
   F\asymp L/\sqrt n,\quad P\asymp 1/\sqrt{nL},\quad
              c/(n\sqrt L)\le RP\le C/(n\sqrt L)                 \tag{4}
$$
all hold, where $c,C>0$ are absolute constants. The first two follow by ordinary Gaussian concentration. For the lower bound on $F$, sum the sites with $|z_i|\ge2$ and $X_i\le1/(4\sqrt n)$. There are at least $c'\sqrt n L$ of them off negligible probability, by the product density $f_*(t)=(2/\pi)\ln(1/t)+O(1)$ of Theorem 24 and the binomial bound. Each gives at least $1/(2n)$ on the event for $R$. For the upper bound use
$$
                 F\le(2/n)\sum_i |z_i|\mathbf1[X_i\le 2/\sqrt n].
$$
The exponential moment at one of the sum on the right is at most $\exp(C'\sqrt n L)$ by independence. This proves the two-sided bound. Then $P$ is bounded above by $R$ times the fraction with $U_i\le C''/\sqrt L$ and below by $R/2$ times the fraction with $U_i\le c''/\sqrt L$ for suitable constants. The half-normal density and binomial bound prove (4), without requiring independence between the several tests.

Let $J=\#\{i:g_i>0\}$ and $H=\#\{i:H_i>0\}$. We will use both
$$
   \Pr(H>\eta\ln n)=\nu\quad\text{for every fixed }\eta>0,\qquad
   \mathbb E H^r=O_r((1+\ln L)^{2r})\quad(r\ge1\ \text{fixed}).       \tag{5}
$$
For a detailed count impose (4), $q\le L^2/n$, $|T|\le L$, $J\le L^5$ and $n^{-L}\le U_i,V_i\le L$ for all $i$. Their joint failure is negligible by Theorem 24 and Gaussian tails. Both radii lie below $128/n$. For an integer $h\ge (1+\ln L)^2$, if a radius below $1/(nL^3)$ has at least $h$ sites, the binomial count at the latter deterministic radius has mean $O(L^{-2})$ and hence the event has probability $\le (C_1 L^{-2}/h)^h$.

For either radius $b\in[1/(nL^3),128/n]$, the sites with $0<b-X_i<b/L^6$ lie in a band of relative width $L^{-6}$. Uniformly over $b$, except on probability $L^{O(1)}(C_2 L^{-5}/h)^{\lfloor h/8\rfloor}$, there are fewer than $\lfloor h/8\rfloor$ such sites. Indeed cover by $O(L^6\ln L)$ enlarged bands of relative width at most $4L^{-6}$ on a multiplicative grid. At each band the expected count is $O(L^{-5})$, by the product density. This proof permits the actual radii to be data dependent.

Consider one of the three positivity tests in (2), with its coordinate $Y=U$ or $V$. If it selects $h$ or more sites, order all sites with $X_i<b$ by decreasing $Y_i$ and let $y$ be the $\lfloor h/4\rfloor$th value. One site in this initial segment has weight $b-X_i\ge b/L^6$. For the first test the threshold $B/(2A)$ is at least $y/(4L^{11})$. In fact, writing $A$ as the sum over $Y_i\ge y$ and its complement, the first part is at least $by/(nL^6)$ and the complement at most $Jby/n$. The numerator $B$ is at least $y$ times that first part. For either fallback test the same lower bound on the threshold follows from $B_Y\ge by/(nL^6)$ and $A_0\le Jb/n$. Consequently at least $h/2$ sites have $Y_i\in[y/(4L^{11}),y]$ and $X_i\le128/n$.

The last event has probability at most $O(L^2)(C_3\ln L/h)^{\lfloor h/2\rfloor}$. Indeed enlarge the interval of $Y_i$ by factors of two and use a dyadic grid with $O(L^2)$ points covering $[n^{-L},L]$. For one interval the count has mean $O(\ln L)$ by integrating the bounded density at $s=Y_i$ against the bound $C_4/(ns)$ for the other coordinate. This proves (5) by applying the three tests with $h$ of order $\eta\ln n$ or $\lceil(1+\ln L)^2\rceil$. In the latter case the exceptional probabilities beat all fixed inverse powers of $L$ and the count is bounded by $J\le L^5$ outside negligible failure.

## 3. A single change with high probability

With probability $1-O(L^{-\gamma})$ for some $\gamma>0$, there is exactly one site with $H_i>0$, and at it $H_i=W$. This implies $\mathbb E|H-1|^r=o(1)$ for every fixed $r>0$ by (5) and Cauchy–Schwarz. The conclusions persist after conditioning on any selector event whose probability is bounded below.

First $q|T|\ge C/(n\sqrt L)$ except with probability $O(L^{-1/8})$ by bounding the two events $nq<L^{-1/4}$ and $|T|<C L^{-1/4}$. Thus we may use $a=RP$ between $a_-=c/(n\sqrt L)$ and $a_+=C/(n\sqrt L)$ in (4). The large value of $C$ needed here is fixed. With probability $1-O(L^{-5})$ every positive $D_i$ is at least $a/L^6$ on this event. In detail, to test site $i$ compute $F,P$ omitting its summands, keeping the divisor $n$ and all $z$ coordinates unchanged. On the bounds in the proof of (5) the change in $F$ is $O(L/n)$, so the change in $RP$ is $O(L^3/n^{3/2})$. The new radius is independent of $X_i$, and the union bound by the concave distribution function of $X_i$ in Theorem 24 is
$$
                 n F_*\big(O(a_+/L^6+L^3/n^{3/2})\big)
                                 =O(L^{-5}).
$$
Thus no special independence of $a$ from the selected scores is needed.

Set $s=\exp(-C_5\sqrt L\ln L)$ for a sufficiently large fixed $C_5$. Off probability $O(L^{-5})$ some site has $X_i\le a_-/2$ and $U_i\in[s,1]$. Indeed its expected count is at least $c_5 n a_-\ln(1/s)$ by the lower bounds on the two half-normal densities near zero, and sites are independent for this deterministic test. Hence
$$
                 B\ge a_-s^2/(2n)=n^{-2-o(1)}>W
$$
for large $n$ on the upper bounds for $q,R$. The fallback in (2) vanishes. At the site with largest $U_i$ among $X_i<a$, one has $2U_i A-B\ge B$ and $D_i\ge a/L^6>W$, so $H_i=W$.

For a second site to pass the first test, its $U$ value must be at least the largest value divided by $2L^{11}$, since $B$ includes the largest site's term and $A$ uses at most $J$ sites. In particular two sites with $X_i\le a_+$ would have $U$ values above $s/(2L^{11})$, below $L$ and within a factor $2L^{11}$ of each other. The probability is $O((\ln L)^2/\sqrt L)$ by the expected number of ordered pairs. Indeed the expected count of first sites in this interval is $O(n a_+\ln(2L^{12}/s))=O(\ln L)$, while for a fixed first value the expected number of other sites within the indicated ratio is $O(n a_+\ln L)$. These bounds again use the integral in $ds'/s'$ from the proof of (5). This proves the claim.

## 4. A substantial enlargement on the selectors used for grouping

Let $J_0=\lceil(\log_2 n)/4\rceil$. Impose the high-probability bounds in (5) and $J\ge J_0$. We may also assume $q|T|\ge 1/(nL^3)$ off negligible probability, since otherwise the count at the deterministic upper radius has mean $O(L^{-2})$. In particular $q\ge1/(nL^4)$. We claim
$$
               \max_i H_i\ge W/4
                             \quad\text{except on probability }O(n^{-4})
                                                                    \tag{6}
$$
on this branch. Here and below probability bounds for failures on a branch are for their joint occurrence with that branch.

Call a site suitable if
$$
       D_i^0\ge a_0/L^2,\qquad
                 \max(U_i,V_i)\ge s_0=n^{-1/2}L^{12}.
$$
It gives $\max(B_U,B_V)\ge a_0s_0/(nL^2)\ge n^{-5/2}L^7>2W$. If $a_0=q|T|$, condition on $z,T,J$. Given activity, the probability of failing the first test is $O(L^{-2})$ by the product density. The probability of failing the second is $O(\ln L/L)$, since
$$
       \Pr(U_i,V_i\le s_0,\ X_i\le a_0)
            \le C_6 a_0(1+\ln(s_0^2/a_0))
$$
by direct area, and $F_*(a_0)\asymp a_0 L$. The conditional marks on the active sites are independent given the set. At $J\ge J_0$ the probability that none qualify is therefore negligible. If $a_0=64Q<q|T|$, condition only on $z,T$. Here $a_0\ge32/n$ and the same density and conditional estimates show the expected number of suitable sites is at least $10\ln n$. Independence then gives failure at most $n^{-10}$. We have not conditioned the independent tests on the empirical quantities $P$ or $F$.

For either ratio in (2), if its numerator $B'$ is at least $W/2$, some site of weight at least $W$ attains the ratio test with margin at least $B'/2$. Indeed the contribution of all sites with smaller positive weight to $B'$ is at most $J W L^2/n=o(W)$. Among the remaining sites some value of the coordinate is at least $3 B'/(4A')$ where $A'$ is the corresponding denominator before the factor two. This follows by comparing their numerator to their denominator, and the full denominator is at least as large. Thus $2Y_i A'-B'\ge B'/2$. Apply this first when $B\ge W/2$. Otherwise the fallback cap $W-B$ exceeds $W/2$, and the suitable site gave one of its numerators greater than $2W$. This proves (6). Unlike §3, the estimate handles failures at inverse powers of $n$.

## 5. Estimator

Use $K=k+1$ and the usual cutoffs $n^{-k-10}\le q\le L^2/n$, $J\le L^5$, $|T|\le L$, with the bounds for $Q,R$ of (4). Below the lower cutoff the squared loss of returning zero is at most $36 n^{-(4p+4)(k+10)}$ by the output bound of Theorem 24. Outside the other cutoffs the joint probability is negligible. We describe an implementation of the average over $n^K$ true independent inputs, apart from a fallback branch.

When $J<J_0$, there are $O(n^{1/4})$ fully saturated sign patterns, even allowing partial model windows. Compute all passes on them by one product per layer of dimensions $n,n,O(n^{1/4})$. These cost $\widetilde O(n^2)$ by permuting the trilinear legs in [[UNEQUAL_RECTANGULAR_PRODUCTS]], with $1/4<1/2$. Permute the legs of the fixed rational trilinear formula before recursing. Its coefficient denominators and the index loops have the same bit and printing bounds after this permutation. The samples with *any* unsaturated active site will be handled separately.

When $J\ge J_0$, check $q\ge1/(nL^4)$ and the availability of a site with $H_i\ge W/8$. If either check fails use only $n^k$ ordinary independent samples. These checks depend only on the selectors. Their failure probability on this branch is $O(n^{-4})$ by §4. The integrated squared error on the fallback is at most
$$
                      O(n^{-4})(L^2/n)^{4p+4} n^{-k}
$$
by the output amplitude. This fits the required scale.

On the remaining branch mark the sites $i$ with $H_i\ge q^3$, and group the fully saturated samples by their signs on those sites. There are at most $n^\eta$ groups off negligible failure by (5), for any fixed small $\eta>0$ chosen below. The required large site is marked since $W/q^3=R/q\ge\sqrt n/(2L^2)$. For each group let $s_*^0$ equal the saturated $s^0=h^0/q^3$ on its marked sites and zero elsewhere. Then
$$
      \|s_*^0\|\ge c_7\sqrt n/L^2,\qquad
      |\operatorname{supp}(s^0-s_*^0)|\le L^5,\qquad
                        \|s^0-s_*^0\|_\infty\le2 .                \tag{7}
$$
These bounds require no uniform lower bound on the smaller changes in (3). The number of unsaturated samples, over all groups or on the small $J$ branch, is at most $\lceil n^{K-1} L^{10}\rceil$ off negligible probability by a binomial bound with single-sample probability at most $C_8 Jq$. Compute these passes individually in $\widetilde O(n^{K+1})$ total cost.

Compute all baseline layers $Y_*^\ell=\bar M_\ell s_*^{\ell-1}$ and $s_*^\ell=\operatorname{clip}_{[0,1]}(Y_*^\ell/q)$ for the groups at once. The products cost $\widetilde O(n^2)$ for $\eta<1/2$ as on the small $J$ branch. The variation method in [[WINDOW_WITH_INACTIVE_FILL|Theorem 56]] applies inside each group. Here are details including the changes of logarithmic factors. For layer $\ell\ge1$ list the indices
$$
        |Y_{*,i}^\ell|\le 3 n^{-2^{-\ell}}L^{12}
$$
with capacity $\lceil n^{1-2^{-\ell}}L^{17}\rceil$. In layer zero list all active sites. The conditional density at the first margins is at most $O(L^2)$ by (7), and the preactivation scale dominates $q$. A binomial estimate gives baseline norm at least $\sqrt n/4$ after the first and every later layer except with negligible failure. At later layers the conditional density bound is constant. Thus the capacities suffice by row independence, including with the factor three replaced by four.

At the first layer the difference of margins for each sample and row has conditional standard deviation at most $2L^{5/2}/\sqrt n$. At later layers it is at most $n^{-2^{-\ell}}O(L^{17/2})$ by the preceding capacity, since the clips differ by at most one. Thus uniformly over all samples the difference is at most $n^{-2^{-\ell}} L^{12}$ except with negligible failure, by Gaussian tails. Outside the list the clips are identical, including if the factor three is replaced by two. The displacement and count estimates apply individually given earlier layers and selector data. Their failures are combined by a union bound over the polynomially many groups and samples. The lists need no independence from the displacement at their own layer.

For each group use products of the indicated submatrices and the preceding differences to obtain the current differences on the list. One can pad **each group** to $n^K$ sample slots for these calculations. At the first layer direct summation then costs $\widetilde O(n^{1/2+K+\eta})$. For $\ell\ge2$ the three exponents per group are
$$
                     1-2^{-\ell},\quad 1-2^{1-\ell},\quad K .
$$
Section 2 of [[WINDOW_WITH_INACTIVE_FILL|Theorem 56]] proves a strict slack below $1+K$ in the rectangular exponent for all these products under the stated order condition. Take $\eta>0$ rational smaller than half the least slack and smaller than $1/4$. Then a fixed rational base formula with all its logarithmic precision costs and rounding of the powers as in that note still fits $\widetilde O(n^{1+K})$ after charging the $n^\eta$ groups. In particular at depth three and order zero the largest exponent per group from these corrections is $5329/2688<2$.

For the final scalar and norm calculations store the full baselines once per group. For each padded slot compute corrections only on the listed sites of the last layer, also for the sum of squares. This fits the same bound since the last list exponent plus $K$ is already bounded by the last product exponent. There is no need for a full output vector at each padded slot. The complete fresh inputs need to be generated only once, with their group indices, saturation flags and active values sent to the padded slots. All submatrix selections use at most the product input areas in queries, with one copy of the original matrix and sorting and replication for the lookups. Thus all list manipulations, masked calls, comparisons, repeated sample values on the initial active sites and selection of the scalar results fit the same budget with logarithmic overhead. On capacity overflow return zero.

### Printed implementation and risk

Use the word coupling and guard arithmetic of Theorem 24. The comparisons with $q$, $|T|$, active sites and fresh saturation transfer by that theorem's density and concavity bounds. One may use slack factors of two in the checks on $Q,R$ and at $q=1/(nL^4)$, shrinking the radius cutoff $1/(nL^3)$ in the proof by a constant when needed. Likewise (6) implies success of the printed $W/8$ check off the stated failures. A printed success suffices with lower bound $W/16$. All selector data in (1)–(3) have polynomial error amplification, and $q^3$ is bounded below by an inverse power on the retained branch. Hence the printed marked set lies between the exact sets for $2q^3$ and $q^3/2$ outside negligible failures. This is enough for (7) with 2 replaced by 3 and for (5). Conditional on the whole selector data and the printed choices this set is independent of the matrices and readout. There is no test requiring exact transfer of the sign of a small quantity in (2). On the listed sites evaluate the actual clips, and for the layer lists use the factor-two and factor-four inclusions just proved. The arithmetic on the retained branch, including the normalizations by powers of $q$, has polynomial error amplification at fixed $k,d$. Thus guard precision of polylogarithmic length gives negligible final error. Clip the estimator to $[0,2]$.

On the usual branch the error contribution is bounded by that of the ordinary mean over $n^K$ independent true samples plus negligible terms, since the estimator computes those values on success. On the fallback branch the integrated variance estimate above applies also using printed selectors in the coupling. A negligible additional error in the target is harmless by the noise bound in §6. Altogether the squared error is $\widetilde O(V_n/n^K)$ at cost $\widetilde O(n^{1+K})$. The small-budget and bounded-width convention in Theorem 24 with [[SAMPLING_THEN_ENUMERATION]] gives the claimed advice-free orders.

## 6. Noise, separation and regularity

Condition on the same selector events as in Theorem 24(b), strengthened by $R\le 2/\sqrt n$. They still have positive probability. For any two inputs with an opposite saturated coordinate one has, on those events,
$$
     1\le\|s^0\|,\|s'^0\|\le C_9\sqrt{n L},\qquad
     \theta_0\ge 1/\|s^0\|+1/\|s'^0\|,
$$
where $\theta_0$ is the angle between the initial vectors. Indeed their unit vectors differ by at least the right side on that coordinate, since its absolute normalized initial value is at least one in each input. The upper bound follows from $1+R/q$ per active coordinate and $J=O(L)$. At the first matrix the probability for a $(1,0)$ endpoint mismatch is at least
$$
          \theta_0/(2\pi)-q\sqrt n/\|s^0\|\ge c_{10}/\sqrt{nL}.
$$
This uses the angle lower bound with its individual norm factors before subtracting the ramp loss. It works also when some of the larger entries are unsaturated. The opposite orientation has the same estimate. The first norms are at least $\sqrt n/4$ with negligible failure by binomial concentration. The row mismatches of each orientation number at least $c_{11} n/\sqrt{nL}$ except with negligible failure. The angular propagation of Theorem 24 then gives at least this order of mismatches through every subsequent layer, since the next unit direction distance is at least a constant times $(nL)^{-1/4}$ and the next ramp loss is $O(q)$.

Consequently the final readout directions of those inputs have $1-\langle e_x,e_{x'}\rangle\ge c_d/\sqrt{nL}$ except with negligible failure. The probability of having no opposite saturated coordinate is unchanged. The noise lower bound in Theorem 24 now uses $O(q^6(nL)^{1/4})=o(q^5)$ on separated pairs. The upper bound there is unchanged since $0\le h^d\le q^p$ and the independent readout is identical. In the two-block test for Theorem 24(b), correlations of separated pairs raised to powers at least $n^2/128-2$ remain negligible. Thus the same bound applies including the omitted-coordinate terms and all the passes permitted there.

On a positive-probability full selector band of [the joint degree estimate](#joint-degree-estimate), impose the same bound on $R$. The diagonal contribution there is unchanged since on equal saturated sign patterns the inputs to every dense layer coincide. Its perturbation proof uses $\|s^0\|\ge1$ for an input with one saturated coordinate, and the upper bound $\sqrt n$ on the subsequent normalized layers. Both hold here. Hence on any such band with $1/n\le q\le2/n$ and $n^a\le 2^J\le n^{b_0}$ for fixed $0<a<b_0$, the true mean and the saturated-only average retain squared mass at least $c q^{4p+5}/2^J$ in the readout degree band there simultaneously with total degrees above $n^{2-\epsilon}$ in every hidden matrix separately, for $0<\epsilon<1$.

The new written quantities have bounded second moments. In particular $\bar z\mathbf1$ is a standard normal, $0\le F\le\sum_i Z_i^2$ has bounded moments of every fixed order, and the other selector quantities are finite products, sums, means or clips of quantities with such bounds. The matrices used after (3) are independent of (3). Their moment bounds follow by conditioning and using $|h_i^0|\le q^3+q^2R$, while all later clips have the original bounds. The same polynomial box Lipschitz estimates as in Theorem 24 apply. Coupling to the printed process thus gives the required bounds, transfers $V_n$ up to negligible error, and transfers the forward-pass obstruction because the inputs occur only through $C_q(x_i)$. The Gaussian draws and dense templates give $n^2\lesssim t_I\le\widetilde O(n^2)$ as before.

For positivity at finite widths take the finite assignments of Theorem 24, with both $u=v=0$ and every $z_i=2$. Then all scores in (2) vanish. The printed $q$ is one. Indeed at $n=1$ both factors before the minimum are two. At $n=2,3$ and precision four, the factors are at least $2$ and $3/4$ respectively by rounding the positive products down. At $n\ge4$ the factor $\bar z\mathbf1$ is at least $\sqrt n$ and the mean of $Z$ at least $3/(2\sqrt n)$, since $2^{-b}\le n^{-3}$ and each scalar multiplication or rounding of a coefficient loses at most its usual mesh bound. For example $Z_i\ge 2/\sqrt n-2\cdot 2^{-b}$ and the mean loses at most $(2n+1)2^{-b}$ more. This gives the same two distinct outputs as in Theorem 24. The regularity assertions follow.

This modification treats only one activated site differently with probability tending to one. The absolute height at that site on full saturated selector bands grows by a factor of order $\sqrt n$. The mechanism here depends on this larger height. The original equal-height law, with no exceptional site, remains open.

## 7. Arbitrarily small positive powers at the one site

The relative increase in height can have arbitrarily small positive exponent, with the same convergence of the number changed and all sufficiently high orders at each fixed depth. No additional draws are needed. For any integer $r\ge2$ take the largest integer $j$ with
$$
               \lambda_j=\tfrac12(1+1/r)^j<1,\qquad
                                      \alpha=1-\lambda_j.
$$
Thus $0<\alpha\le1/(r+1)$. Starting with $R_0=R$, use the fixed number of instructions
$$
              R_{l+1}=\operatorname{mean}\big((R_l-U_i^r)_+\big),
                          \qquad 0\le l<j .
$$
Change $W$ to $q^2R_j$ and change the multiplier $qR$ inside (3) to $qR_j$. Keep $R$ in (1) unchanged. Off negligible failure $R_l\asymp n^{-\lambda_l}$ for every $l\le j$. Indeed given deterministic lower and upper envelope constants at stage $l$, use the counts below a sufficiently small and a sufficiently large constant times $n^{-\lambda_l/r}$ for $U_i$. Both counts are comparable to $n^{1-\lambda_l/r}$ off negligible failures by binomial concentration, and give the bounds at the next stage. These deterministic count tests are simultaneous even though the empirical scales use the same vector $u$.

Now $R_j\le R$, so the bounds giving (5) and (6) still apply, and on the single-site event of §3 the new fallback also vanishes. The only site changed on that event has saturated coefficient $q^3+q^2 R_j$ on a full selector band. This is a factor $\asymp n^\alpha$ above the original for $q\in[1/n,2/n]$. The baseline in (7) has norm at least $c n^\alpha/L^2$ on the grouping branch. One can test $R_j$ against a slightly smaller lower constant times $n^{-\lambda_j}$, or simply count failure of the envelope in the negligible errors. The first baseline margin density is now $O(n^{1/2-\alpha}L^2)$, so the first list capacity is $n^{1-\alpha}L^{17}$ up to integer rounding. It still suffices to use the first displacement bound $n^{-1/2}L^{12}$. The first baseline margin scale still dominates $q$. For $\ell\ge2$ take the displacement bound $n^{-\alpha/2^{\ell-1}}L^{12}$ and list capacity $n^{1-\alpha/2^{\ell-1}} L^{17}$ up to rounding. The same conditional Gaussian estimates prove their sufficiency.

The product exponents for $\ell\ge2$ are thus $(1-z,1-2z,K)$ with $z=\alpha/2^{\ell-1}$. The strict slack calculation of §5 now applies provided
$$
                \frac{z K}{(1-z)(1-2z)}>3-2\sqrt2,
                                   \qquad z=\alpha/2^{d-1}.
$$
The direct first-layer corrections use exponent $1-\alpha+K+\eta$, so take $\eta$ also smaller than $\alpha$. Every fixed $\alpha>0$ as above permits all sufficiently large $k$. The upper bounds on initial norms in §6 only improve, and all the separation, degree, moment and finite-width conclusions still hold. The first selector with the original $R$ was used for the all-orders statement at depth three. These methods still require a positive power of enlargement for a fixed order.

## Joint degree estimate

This is a limitation of Gaussian polynomial approaches to [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON]]. It applies regardless of computation cost.

Fix $A_{{\rm win},d}$ with $d\ge1$ from [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]], with its notation $p=d+3$, $J$, $G=(w_0,w)$, and hidden matrices $M_1,\ldots,M_d$. Work first in the real Gaussian model. Write $n=N$, and choose constants
$$
 0<a<b_0<k+1,\qquad 0<\varepsilon<1.
$$
There is an event $E_n$ depending only on $(z,u,v,T)$ with probability bounded below, on which all active windows are full, $1/n\le q\le 2/n$, and
$$
                  n^a\le D=2^J\le n^{b_0}.
$$
Conditional on any such selectors, the conditional mean over the fresh input has squared $L^2$ energy at least
$$
               c\,q^{4p+5}/D
$$
in the joint Hermite subspace of the following degrees simultaneously.

* The total degree in $G$ is at least $n^2/128$.
* For **each** $r=1,\ldots,d$ the total degree in $M_r$ exceeds $n^{2-\varepsilon}$.

Consequently no sum of square-integrable terms, each having degree below the stated range in at least one of these $d+1$ blocks, achieves order $k$. Each term can depend arbitrarily on the other blocks and selectors. The same holds for the closed linear span and for estimators within $o((V_N n^{-b_0})^{1/2})$ in $L^2$ of this span in the continuous coupling. In particular this rules out closing the conjecture by allowing a choice of a different low-degree Gaussian block in each summand of a conditional expansion. The conclusion concerns an approximation class, and does not rule out arbitrary circuits on the actual model bits.

### Proof

Select $1\le\zeta=n(\operatorname{mean}z)^2\le 2$ and $|T|$ in a fixed compact subinterval of $(0,\infty)$ such that $(2\ln2/\pi)\zeta|T|$ lies in a closed subinterval of $(a,b_0)$, choosing a positive-probability rectangle by narrowing the interval for $\zeta$ if necessary. The density estimate and binomial concentration in [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]] give the bounds on $J$ with probability tending to one on this rectangle. The probability of a partial window there is $O(n q^2(1+\ln(1/q)))=o(1)$. Impose both desired conditions to get $E_n$. All subsequent claims are conditional on these selectors.

Write $s^j(x)=h^j(x)/q^{3+j}$ and put
$$
 \psi_x=(1,(\mathbf 1+s^d(x))/\sqrt n),\quad
 \lambda_x=\|\psi_x\|^2,\quad e_x=\psi_x/\sqrt{\lambda_x},\quad P(t)=(q^2-t^2)_+.
$$
The mean is the sum of a hidden-matrix-independent term and
$$
 H=q^{2p}\mathbb E_x\lambda_x P(\langle G,e_x\rangle).
$$
Only $H$ contributes to the subspace in the statement. Denote by $R$ its projection in $G$ onto even degrees $j$ in the band $1/32\le j q^2\le1/16$, all at least $n^2/128$. For two hidden tuples $M,M'$ the readout inner product is
$$
 \mathbb E_G R(M,G)R(M',G)
 =q^{4p}\sum_{j\text{ in band}}\widehat A_j^2\,
     \mathbb E_{x,x'}\lambda_x\lambda'_{x'}\langle e_x,e'_{x'}\rangle^j,
 \tag{1}
$$
where $\widehat A_j$ are the orthonormal Hermite coefficients of $P$ and $x,x'$ are independent. The band mass is between $c q^5$ and $Cq^5$ by the Hermite estimates of that theorem. Every summand is nonnegative. For $M=M'$ the event that both inputs are fully saturated on active windows with identical signs has probability $(2\Phi(-q))^{2J}/D\ge c/D$. On it $e_x=e'_{x'}$ and $2\le\lambda_x\le5$. Thus $\|R\|^2\ge c q^{4p+5}/D$ even before averaging over the hidden matrices.

### Perturbing one hidden matrix

Fix $r$ and set $\delta=n^{-1+\varepsilon/2}$. Keep all $M_j$ unchanged except
$$
 M'_r=\sqrt{1-\delta^2}\,M_r+\delta W
$$
for a new independent standard Gaussian matrix $W$. We show that the expectation of (1) over this coupling is $\nu q^{4p+5}$, where $\nu=O_L(n^{-L})$ for every fixed $L$.

Except with probability $\nu$, both inputs have at least one active site saturated. Indeed the probability of no saturated site is at most $(Cq)^J$. Thus $1\le\|s^0\|,\|s'^0\|\le\sqrt n$. Given any such preceding vector $s$, the next coordinates take the form
$$
 \operatorname{clip}_{[0,1]}(Z_i\|s\|/(q\sqrt n)),\qquad
 Z_i=\langle m_i,s\rangle/\|s\|,
$$
where $m_i$ is a standard Gaussian row and $Z_i$ has standard normal law independently across rows. Each coordinate equals one whenever $Z_i\ge1$, for large $n$. Applying a binomial tail bound at each step in each run gives $c\sqrt n\le\|s^j\|,\|s'^j\|\le\sqrt n$ for $j\ge1$ except on probability $\nu$.

At layer $r$, conditional on the preceding pair, the normalized margins $Z_i,Z'_i$ are Gaussian pairs with correlation at most $\sqrt{1-\delta^2}$, independently across rows. For any such correlation,
$$
        \Pr\{\delta\le Z_i\le 2\delta,\ Z'_i\le0\}\ge c\delta.
$$
For nonnegative correlation use the conditional standard deviation at least $\delta$ and the conditional mean at most $2\delta$ on this interval. For negative correlation the conditional chance is at least $1/2$. Therefore on at least $cn\delta$ sites, except with probability $\exp(-c'n\delta)$, the second activation is zero and the first is at least $\delta\sqrt n/2$. This uses $\|s^{r-1}\|\ge1$ and $q\le2/n$, even for $r=1$. For the two activation vectors $s,s'$ just obtained,
$$
 \frac1n\operatorname{dist}(s,\mathbb R s')^2
 \ge c n\delta^3\ge \delta^2
 \tag{2}
$$
at all sufficiently large $n$ since $n\delta\to\infty$. Their squared sine of angle is at least $\delta^2$ by $\|s\|\le\sqrt n$. This ensures exactly the same upper bound on normalized margin correlation at the next layer even with identical matrices. Induction proves (2) at the final layer outside probability $\nu$.

For all real $u$,
$$
 \|s^d-s'^d\|/\sqrt n
 \le \|\psi_x-u\psi'_{x'}\|+2|1-u|
 \le 3\|\psi_x-u\psi'_{x'}\|.
$$
Thus $1-\langle e_x,e'_{x'}\rangle^2\ge c\delta^2$ since $\lambda_x\le5$. Every band power of the correlation is at most $\exp(-c n^2\delta^2)=\nu$ on this event. The other factors in (1) are bounded, proving the claimed upper bound. This argument includes unsaturated inputs.

### Joint projection

Write $R_{r,l}$ for the component of $R$ in degree $l$ of $M_r$ alone. By the Gaussian noise identity the expectation in (1) for this coupling is
$$
             \sum_{l\ge0}(1-\delta^2)^{l/2}\|R_{r,l}\|^2.
$$
Every weight through $l\le n^{2-\varepsilon}=\delta^{-2}$ is bounded below by an absolute constant. Therefore these degrees contribute only $\nu q^{4p+5}$. The degree projections in separate blocks commute, so removing the low-degree subspaces in all $d$ blocks loses at most their summed squared norms. As $D\le n^{b_0}$, this leaves the stated lower bound.

Integrating over the selector event gives a lower bound $cV_N n^{-b_0}$ by [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]] and its noise exponent. Every term in the indicated class projects to zero there. Private randomness independent of the model cannot improve the bound, by conditional averaging. Under the same theorem's word coupling the actual target differs from the real target by $\nu$ in $L^2$, proving the transfer by the triangle inequality.

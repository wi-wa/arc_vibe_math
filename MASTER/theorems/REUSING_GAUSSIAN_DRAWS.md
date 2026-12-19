# STATEMENT

**Lemma 23.** We extend [[ADAPTIVE_SCALAR_REDUCTIONS]] to permit dependence on the same Gaussian entries that determined earlier linear reductions. The construction uses conditional Gaussian sampling on successively smaller groups of sites. All normalisations of small covariance matrices are handled even at exact rank drops.


In either case of [[ADAPTIVE_SCALAR_REDUCTIONS]], the following more general stage is allowed. Its local inputs are independent standard Gaussian blocks $Z_i$ of bounded dimension, fresh when the stage starts.

1. Before the local functions are evaluated, the program is given
$$
T=\sum_{i=1}^N C_i Z_i ,
$$
of bounded dimension, with model-dependent dyadic coefficients of polynomial bit length in $b$ and polynomial magnitude. These include any model linear observations in their chosen dyadic simulation. The coefficients are available within the preprocessing budget of that theorem.
2. The scalar $y$ of the stage may now depend also on $T$ through the ordinary operations. The sums returned by the stage use the values $g_i(y,Z_i)$ with the **same** $Z_i$ as in $T$. The earlier observations and other scalar coefficients are still available outside these sums.

This gives advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for all integers $k\ge1$. For example the theorem covers $\sum_i (Z_i-\operatorname{mean}Z)_+$ with an ordinary normalisation and any subsequent scalar operations. It also permits several previously observed projections, arbitrary linear dependencies among them, and a nonlinear scalar function of their values entering every local maximum.

# PROOF

## Normalised observations and groups

Stack the $C_i$ horizontally. Retain a maximal independent selection of its rows using the small rational Gram matrix. Row span relations are exact. If the rank $p$ is zero the previous theorem applies directly. For positive rank, write $C$ for the retained rows and $C_i$ for their blocks. For a remaining collection $R$ of sites put
$$
G_R=\sum_{i\in R} C_i C_i^\top=L_R L_R^\top,\qquad
U_i=L_R^{-1} C_i\quad(i\in R)
$$
where $L_R$ is the lower triangular Cholesky factor. We maintain $G_R$ positive definite. Write $U$ for the concatenation over $R$, so $UU^\top=I_p$. In the exact conditional procedure the current observation is $r=UZ_R$. Initially draw $r$ as a standard $p$-normal. The observed sums are obtained from it. In fact for any original row $d$ of the stacked array its observed scalar is $(dU^\top)r$ for the initial $U$. This avoids multiplying an inaccurate observation by a potentially large row-dependence coefficient. The norm of $dU^\top$ is at most the norm of $d$.

While $|R|\ge4p$, let $A$ consist of the $\lfloor |R|/(2p)\rfloor$ smallest values of $\|U_i\|_F^2$ with ties broken by index. Write $V$ for the concatenation of the $U_i$ on $A$ and $R'=R\setminus A$. Since the squared norms sum to $p$,
$$
H=VV^\top\preceq I_p/2,\qquad
G_{R'}=L_R(I-H)L_R^\top .
$$
Thus $G_{R'}$ is positive definite and the transition matrix
$$
D=L_{R'}^{-1}L_R \quad\text{satisfies}\quad D^\top D=(I-H)^{-1},\quad \|D\|_{\rm op}\le\sqrt2 .
$$
The number of stages of removal is $O_p(\log N)$. The sets are determined by the model alone.

To implement the partition, compare the rational numbers $\operatorname{tr}(G_R^{-1} C_iC_i^\top)$ exactly. At each step recompute the small Gram from the original dyadics. All rational bit lengths are $\operatorname{poly}(b)$ by fixed dimension and the common dyadic denominator. Nonzero pivots, as ratios of nonzero principal determinants, are bounded below by $2^{-\operatorname{poly}(b)}$. Recomputing each $L_R$ separately therefore permits any $\operatorname{poly}(b)$ bits of accuracy for $U_i,D$ and $dU^\top$ with polynomial guard precision by bisection and ordinary arithmetic. The norm bounds above concern the actual transitions, independently of the sizes of the unnormalised inverses. Scans and sorting give $\widetilde O(N)$ work for this partition. All purely model computations needed for the original $C_i$ are counted separately.

## A conditional draw on one group

Given $UZ_R=r$, the conditional density of $Z_A=z$ relative to independent standard normals has the form
$$
\det(I-H)^{-1/2}
\exp\big((\|r\|^2-\|D(r-Vz)\|^2)/2\big).
$$
This is the ratio of the density of the remaining Gaussian observation at $r-Vz$ to the density of the full observation at $r$. For any $c\in\mathbb R^p$, translating by $U^\top c$ changes the conditional observation from $r-c$ to $r$, leaving the centred conditional noise unchanged. Consequently the following is an exact rejection procedure.

- Take $c$ within one in each coordinate of $r$.
- Propose $z=V^\top c+w$, with independent standard normals $w$.
- Accept with probability
$$
\exp\big(-\|D(r-c-Vw)\|^2/2\big).
$$

The mean acceptance probability is $\det(I-H)^{1/2}\exp(-\|r-c\|^2/2)$, at least $2^{-p/2} e^{-p/2}$. At acceptance the new normalised observation for the remaining sites is
$$
r'=D(r-Vz)=D(r-Hc-Vw).
$$
Conditioned on the chosen group and the observation, the remaining entries have their original independent Gaussian law conditioned on this new observation. These statements follow from conditioning independent Gaussian blocks on their sum. They hold for every choice of centre meeting the accuracy requirement. After the removals, only $O_p(1)$ sites remain. For them draw directly by $U^\top r+(I-U^\top U)w$.

The exact procedure gives the joint law of the original observations and local inputs. In particular the marginal $r$ at **each** fixed removal step is standard normal: it is $U Z_R$ for the deterministic remaining group in the original experiment. Large deviations of the observations across these steps have negligible probability by a union bound.

## Batched implementation

Work with the same $L$ columns as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. For each group the finite calculation chooses $c$ by rounding the stored $r$ to the nearest integer vector, with a bounded fallback outside $[-2b,2b]^p$. This gives $\operatorname{poly}(b)$ possible centres. Use $b$ independent proposal attempts per removal, choosing the first acceptance separately in each column. For each fixed possible $c$ and each attempt, generate the following **joint** tuple on the group:
$$
\left(Vw,\quad \left(\sum_{i\in A} c_{ji}\, g_{i,j}(y,U_i^\top c+w_i)\right)_j\right). \tag{1}
$$
Here $c_{ji}$ are the original output weights, distinct from the centre $c$. Use the new-block procedure of [[ADAPTIVE_SCALAR_REDUCTIONS]], with independent seeds for the attempts and centres. Include the linear responses $Vw$ as extra sums in that same procedure so they use the same local draws. For a fixed centre the shifts are model-dependent. Thus the only varying scalar parameter inside $g_i$ is $y$. The joint tuple fits the earlier theorem with its original number of lists up to logarithmic factors. One may run the procedure for the full batch for every centre and select the appropriate results, avoiding any distributional assumption on how many columns use each centre. Add the selected sums over removed groups and include the final bounded number of sites. All group and attempt overheads are logarithmic powers.

Before overflow tests and fast numerical evaluation this gives an ideal finite calculation with conditionally pairwise independent columns, exactly by the transition-law argument of the previous theorem. Initial normalised observations can be drawn by separate rounded Gaussian draws in that calculation. Every centre choice and first-acceptance decision is made within one column. The conditional uniformity of new masks and uniforms given the past suffices even though the observations and the selected sums are strongly dependent.

## Marginal accuracy

For a single column couple the finite calculation before fast evaluation to the exact conditional construction. Use the same initial normal draws up to the usual rounding error from [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], and approximate the bounded model quantities $U_i,D,H,dU^\top$ to $2^{-2b}$ or better. Couple each proposal (1) using [[ONE_PARAMETER_CHARTS]] for all its functions together. The reference $w_i$ have independent normal law conditional on the past. The centre used in the **reference** procedure can always be the finite calculation's chosen centre as long as it is within one per coordinate of the true $r$. Otherwise use a true nearest centre. This preserves the exact conditional law since the choice precedes all current proposals and rejection is exact for each centre. On the comparison event below the two choices coincide by construction. No lower bound on the distance to a half-integer is needed.

All reference observations and all proposed normals among the polynomially many entries and attempts have magnitude at most $b$ off negligible tails. Allowing a larger fixed multiple of $b$ in local bounds covers the translated proposals. The linear tuple $Vw$ is independent of the scalar parameter in its defining function. In particular, an error in $y$ does not enter the propagation equation for $r$. Up to an acceptance disagreement and except for negligible coupling failures, the norm error $e$ in $r$ after a common acceptance obeys
$$
e_{\rm next}\le 2e+N^{O(1)}2^{-b}.
$$
Indeed $\|D\|_{\rm op}\le\sqrt2$, all centre and observation magnitudes on the good event are polynomial, and the new linear tuple has only fresh sampling, coefficient and quantisation errors. Quantise group sums as in the earlier theorem. Across $O_p(\log N)$ steps the error stays $N^{O(1)}2^{-b}$, validating the centre choice. The rejection probabilities differ by at most $N^{O(1)}2^{-b}$ since $x\mapsto\exp(-\|x\|^2/2)$ has bounded derivative, and can be evaluated to $2^{-b}$ with the elementary series, using zero beyond a sufficiently large cutoff. Coupling the acceptance uniforms gives a negligible probability of disagreement even summed over all attempts. The probability of needing more than $b$ attempts in any group is negligible by the constant acceptance lower bound on the reference calculation. It can continue with additional reference draws on that exceptional event.

For the nonlinear tuple in (1), parameter and shift errors propagate through the original ordinary operations with polynomial Lipschitz bounds. These errors are added across groups. They are never iterated through the local functions in the update of $r$. Thus any earlier stage errors receive only a polynomial amplification from this entire new stage, apart from the fixed number of ordinary padded simulations already covered by Theorem 8. The direct formula for the last few sites has bounded projection norms. This proves the marginal coupling required by [[ADAPTIVE_SCALAR_REDUCTIONS]].

## Cost and final error

For comparison with the fast arithmetic, use the same independently dithered quantisations at all group sums, including linear observations inside (1). Use identical finite calculations outside them, including the centre choices and rejection tests. Conditional on agreement at earlier quantisations the next inputs to the fast sums are identical, so the original comparison works over all the additional steps. Set the allocated overflow probability per call to the reciprocal of four times a fixed polynomial upper bound on the total number of calls. This costs another logarithmic power. Repeating full trials as in the previous theorem covers the overflow and leaves error $O(V_N/L)+\nu$.

Every attempt for each centre costs at most $\widetilde O(N^2+L)$ in the local case, or $\widetilde O(N^3+NL)$ in the dense case. The number of such attempts is $\operatorname{poly}(b)$. The original uniform budgets and absorption of negligible errors by [[REGULAR]] prove the claim.

## Remaining issue

This proof uses the exact conditional density of a linear observation. It leaves open general reuse after a nonlinear reduction. It also leaves open several arbitrary scalar parameters inside the same local branch tests and subsequent dense products of nonlinear dense responses.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

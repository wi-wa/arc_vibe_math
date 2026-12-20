# STATEMENT

**Lemma 25.** This extends [[ADAPTIVE_SCALAR_REDUCTIONS]] to another type of reuse of a local Gaussian block. It covers sharp, saturated tests before the reuse. It does not require a density for the observation.

Use the stage hypotheses and cost conventions of [[REUSING_CATEGORY_COUNTS#Reusing polynomial observations|Reusing polynomial observations]]. Replace its polynomial observation by the following one. A bounded number of observations is given by
$$
 T_0=\sum_i F_i(Z_i)
$$
where each $F_i$ is a model-dependent tuple on the local block of standard normals. On the box $[-4b,4b]^d$ use a partition at site $i$ into a fixed bounded number of ordinary categories and an exceptional part $E_i$. The partition has semialgebraic tests of polynomial description in $b$, constructible with the site data. On each ordinary category $j$ suppose $F_i$ equals a vector $v_j$ **common to the sites** up to an error $\nu=O_C(N^{-C})$ for all fixed $C$. Allow a fixed number of separate lists of such levels on subsets of sites. One may first subtract any known deterministic site term. On $E_i$ the ordinary computation of $F_i$ may be arbitrary. Assume
$$
 \sum_i\Pr(Z_i\in E_i)\le\operatorname{poly}(b).
 \tag{1}
$$
The bounds may hold outside a set of models of probability $\nu$. All coefficients and levels are available to polynomial bit precision in the usual preprocessing bounds.

From $T_0$ and the previous computations obtain the parameter $y$ of the same stage. Return the allowed local or dense sums of $g_i(y,Z_i)$ using the **same** site draws. The resulting architectures admit advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every $k\ge1$.

For example, for $x_+=\max(x,0)$ let
$$
 F_i(z)=(z-a_i)_+-(z-a_i-q)_+,\qquad q\ge0.
$$
For common $q\le\operatorname{poly}(b)/N$ there are two ordinary levels $0,q$ and the transition intervals satisfy (1), for arbitrary model thresholds $a_i$. Later uses of $z$ need not be saturated. The same construction handles a fixed number of correlated threshold tests at each site.

# PROOF

## Conditional counts

For discrete observations the site probabilities can be arbitrarily small and can vary within a category.

### Setting

Use the width $N$ and precision $b$ of [[WIDE_ARCHITECTURE]], with $\widetilde O$ hiding powers of $b$. There are $n\le N$ independent site labels with values in $\{0,\ldots,r\}$ for fixed $r$. The probabilities $p_{ij}$ are positive rationals of $\operatorname{poly}(b)$ bits. Suppose
$$
p_{i0}\ge 1/(r+1),\qquad a_j\le p_{ij}\le 2a_j \quad(j\ne0)
$$
for common positive dyadic $a_j$. Absent categories may be left out. A set of at most $b^c$ sites is deleted, where $c$ is fixed. Deletions may differ by query and are supplied as lists. Conditional on the deletions in one query, sample the category counts of the remaining sites from the product law. Later we want to sample the labels again **conditional on those counts**, possibly using other parameters already computed from the counts.

We describe the work in terms of a batch operation. In one call we can propose independent labels on a fixed interval of sites, restricted to a fixed set $F$ of allowed categories containing zero. Their probabilities at site $i$ are
$$
 q_{ij}^{F,\lambda}
 =\frac{p_{ij}e^{\lambda_j}}{\sum_{l\in F} p_{il}e^{\lambda_l}},
 \qquad j\in F,\qquad \lambda_0=0. \tag{1}
$$
Here $\lambda$ is common to the sites, may vary by query and satisfies $|\lambda|_\infty\le 1$. We can read counts from the call, accumulate weighted sums of associated local data sampled jointly with the labels, and read individual proposed sites as needed. We implement this operation in the final section.

### Estimate

After $\widetilde O(n)$ preprocessing there is a conditional sampler requiring $\operatorname{poly}(b)$ calls and $\operatorname{poly}(b)$ other bit cost and individual reads per query. This overhead excludes the work of accumulating the requested weighted sums in a call. A bounded number of local data per individually sampled site can be generated separately. All intervals and allowed sets can be listed in advance, with $\operatorname{poly}(b)$ possibilities. The caller can sample the original counts using one unconditioned call and deleting the listed sites.

When exact label proposals are used, the sampler can couple with the true posterior with failure probability $\nu=O_C(N^{-C})$ for every fixed $C$, **averaged over the original counts** conditional on the deletion list. All scalar arithmetic can use $\operatorname{poly}(b)$ bits. It suffices to couple the proposals with error probability $\nu$ at the same tilts. Auxiliary information used for the local data may depend on the true counts and on external randomness. Given those, it must supply no additional information about which labels realise the counts.

### Common estimates for count probabilities

Set $H=b^{100+2c}$. On an interval of $s$ sites with $s>H^4/3$, allow $O_r(H)$ holes, including all previous deletions. Delete these sites from the product law. In this section $F$ contains zero and
$$
D_j=\sqrt{s a_j}\ge\sqrt{H/4}\qquad(j\in F\setminus\{0\}).
$$
Let $D$ denote the diagonal matrix of these $D_j$, and $K$ the counts excluding category zero. Write $\mu,\Sigma$ for the mean and covariance at zero tilt on the surviving sites. All constants in this section can depend on $r$.

For any $|\lambda|_\infty\le1$ the probabilities in (1) are comparable to the original probabilities on $F$. In particular the probabilities of zero are bounded below by a positive constant. For one label the variance of a linear statistic with values $v_j$, $v_0=0$, is
$$
 \tfrac12\sum_{j,l} q_{ij}q_{il}(v_j-v_l)^2.
$$
The terms involving zero bound this below, and the second moment bounds it above. Thus the covariance at any such tilt is between $c_1 D^2$ and $C_1 D^2$ in positive semidefinite order. In particular $V=D^{-1}\Sigma D^{-1}$ and its inverse have bounded norm.

Suppose $|\theta|\le C_2 b$ and $\lambda=D^{-1}\theta$, with any fixed $C_2$. For $d=|F|-1$ the point masses obey
$$
 (\det D)\Pr_\lambda(K=k)
 =\varphi_V\big(D^{-1}(k-\mu)-V\theta\big)+o(1)
 \qquad(k\in\mathbb Z^d). \tag{2}
$$
Here $\varphi_V$ is the centred normal density with covariance $V$ and the error is uniform. In particular the left hand side has a fixed upper bound $C_3$, and a fixed positive lower bound when the argument of the density has norm at most one. In dimension zero use the empty product and mass one.

Indeed, for $t_j\in[-\pi,\pi]$ and $t_0=0$, one minus the squared modulus of a single characteristic function is $\sum_{j,l} q_{ij}q_{il}(1-\cos(t_j-t_l))$. Using the terms with index zero gives a bound $\exp(-c_4|Dt|^2)$ on the modulus of the product characteristic function. On the other hand, for complex $|z|\le C_5 b^2$ and the untilted law,
$$
 G(z)=\log\mathbb E e^{z\cdot D^{-1}(K-\mu)}
 =\tfrac12 z^\top V z+O\big((1+|z|)^3/\sqrt H\big). \tag{3}
$$
Take the sum of the individual logarithms continued from zero. Each centred normalised summand has norm at most $C_r/\sqrt H$, and the sum of their expected squared norms is bounded. Taylor expansion of the exponential and of the logarithm gives (3). In lattice Fourier inversion put $u=Dt$. On fixed bounded sets of $u$, (3) gives the tilted centred transform $\exp(G(\theta+iu)-G(\theta))$ within $o(1)$ of $\exp(iu^\top V\theta-u^\top V u/2)$, uniformly for the stated tilts. The global Gaussian bound gives integrable tails, proving (2).

Given $k$ with $|D^{-1}(k-\mu)|\le C_6 b$, choose a tilt by taking
$$
 \theta=V^{-1}D^{-1}(k-\mu),\qquad \lambda=D^{-1}\theta. \tag{4}
$$
Use dyadic approximations changing $\theta$ by $o(1)$. The resulting point mass in (2) has the positive lower bound. This remains true with the **same** tilt after deleting up to $O_r(H)$ further sites, with the same $k$. In fact the change to the mean in normalised coordinates is $O_r(H/\sqrt s)$, using $q_{ij}\le C a_j$, and the change to $V$ is $O_r(H/s)$ by the same variance estimate. Both perturbations in the argument of (2) are $o(1)$.

For each fixed interval and $F$ we can preprocess in $\widetilde O(s)$ so that (2)'s **left hand side** is evaluable to absolute error $2^{-b}$ per query with $\operatorname{poly}(b)$ work, including the varying holes and tilt. Store the means, covariance and coefficients of the sum of the Taylor polynomials of the individual logarithms in (3), with dyadic rounding before accumulation. For each hole subtract its terms. On the complex box used in (3), each site exponential argument has modulus $O_r(b^2/\sqrt H)$ and each expectation is within $1/2$ of one. Thus truncating the exponential and then the series for the logarithm at a sufficiently large polynomial in $b$ achieves uniform error $2^{-5b}$ per site. These operations use rational arithmetic with polynomial precision, using guard bits for the polynomially many coefficients of polynomial degree, the input lengths and the algebraic square roots. The total error can be taken below $2^{-3b}$.

Use zero for impossible counts. If $|D^{-1}(k-\mu)|>C_7 b^2$ use zero as well. To see sufficiency, take real coordinate shifts of $\theta$ of size $b^2$ in (3) and apply exponential Markov. For sufficiently large fixed $C_7$ this gives $e^{-c_8 b^4}$, even allowing the factor $\det D\le N^{r/2}$. A constant slack in this comparison handles rounding. Otherwise integrate
$$
 \exp\{G(\theta+iu)-G(\theta)-iu\cdot D^{-1}(k-\mu)\}
$$
over $[-b^2,b^2]^d$ with factor $(2\pi)^{-d}$. Omitting the rest of the inversion box costs $O(e^{-c_9 b^4})$. The exponent has modulus $O_r(b^4)$ by (3) and nonpositive real part before approximation. Taylor expand the exponential to sufficiently large polynomial degree and integrate monomials on the box as in [[CONDITIONAL_POLYNOMIAL_SUMS]]. The operation count and all lengths are polynomial in $b$ since the dimension is fixed. This gives the claimed absolute precision. Increasing the accuracy exponent by a fixed factor is harmless. It is the computed mass, not its Gaussian leading term, that will be used in rejection.

### Removing categories and halving the sites

Keep a suffix of the original sites, initially all $n$. Its nominal length $s$ includes the holes. Keep a set $J$ of categories, initially all of them. The state specifies the counts of the surviving sites in these categories. The desired distribution is their product law restricted to $J$ and conditioned on those counts. After removing categories their selected sites become additional holes.

When $s\le H^4$ use direct finite dynamic programming. On these $\operatorname{poly}(b)$ sites compute all suffix count distributions on $J$ by the one-site recurrence and sample successively by the ratios of the two adjacent distributions at the required counts. There are polynomially many entries since $r$ is fixed. All rational products have polynomial bit lengths by common denominators at each site. Conditional choices can be rounded to total variation $2^{-b}$ or better. Generate associated local data given the labels.

For $s>H^4$, take
$$
 F=\{0\}\cup\{j\in J\setminus\{0\}:sa_j>H\},\qquad E=J\setminus F.
$$
The labels in $E$ will be assigned individually. The proof of the probability estimates below allows a fallback on any violation of these bounds.

* At most $C_r H$ occurrences of labels in $E$ are needed. The accumulated number of holes stays at most $C'_r H$.
* In the law restricted to $F$ with the present holes, the desired counts $k_F$ of $F\setminus\{0\}$ satisfy $|D^{-1}(k_F-\mu)|\le C_6 b$.

If $E$ is nonempty choose the tilt (4) on $F$, ignoring the holes about to be introduced. For each requested occurrence of $j\in E$ independently draw an index $i$ among the nonholes with weights
$$
 w_{ij}=\frac{p_{ij}}{\sum_{l\in F}p_{il}e^{\lambda_l}}.
$$
They are between two fixed positive multiples of $a_j$. Thus uniform index rejection with an envelope $C_r a_j$ takes bounded expected trials and has an exponential tail, even proposing from the full nominal interval and rejecting holes. Reject the whole list if two indices coincide. The probability of a collision is $O_r(H^2/s)=o(1)$. Denote the proposed assignment by $D_E$. On the sites **left** after this assignment use (1) on $F$ and accept the list with probability
$$
 \frac{\det D}{C_3}\Pr_\lambda(K=k_F\mid\text{these remaining sites}). \tag{5}
$$
This is uniformly bounded below by a positive constant by (2) and the deletion estimate following (4).

To verify the law, tilt all weights of the sites by $e^{\lambda_l}$ on $F$ and leave the others unchanged. This multiplies the weight of a full assignment with the prescribed counts by a constant. Summing over the remaining assignments gives the product of $p_{ij}$ at assigned indices, times the product of the denominators of $w_{ij}$ at **unassigned** indices, times the probability in (5). Factoring out the product of all denominators leaves exactly the proposal weights and the probability in (5). Permutation of occurrences within a category gives a constant multiplicity. Thus on acceptance the removed labels have the true marginal posterior, and the remaining sites again have the claimed count-conditioned law, now on $F$. Generate associated data for the removed sites given their labels. If $E$ is empty no such step is needed.

Next split the nominal interval into a prefix and a suffix of length $s'=\lfloor s/2\rfloor$ for the suffix. Choose (4) anew for the counts on $F$ at the full interval with all current holes. Propose the prefix independently under (1), ignoring its holes in the resulting counts and sums. Subtract the proposed counts to determine the suffix target $k'$. Accept with probability
$$
 \frac{\det D'}{C_3}\Pr_\lambda(K'=k'),\qquad D'_{jj}=\sqrt{s'a_j},
$$
using the suffix and its own holes. This is a legal probability by (2), since $s'a_j\ge H/4$ and $D'\lambda=O_r(b)$ in norm. The expected acceptance is the full-interval mass at the target under (1), times $\det D'/C_3$. It is bounded below by a positive constant by (2), (4) and $\det D'/\det D=(s'/s)^{d/2}$. Conditioning on fixed counts cancels the common tilt. Hence on acceptance the prefix is correct and the suffix has precisely the next required law. Retain the associated sums on acceptance. Continue with the suffix, its remaining holes and the new counts.

### Probability bounds and implementation

Consider the ideal experiment with unlimited sampling and an exact posterior on any exceptional state. Each state with its accepted history has the law obtained by revealing the same part of the original product assignment, by the conditional identities just proved. The nominal suffixes and removed categories at every step are deterministic. For a given suffix condition only on the original deletions and the locations of its previously removed categories. At the other sites the labels are independent restricted to $J$. Therefore the count of any category to be removed now has mean at most $C_r H$, and exceeds a sufficiently large multiple of $H$ with probability $O(e^{-c_r H})$ by the exponential Markov bound for sums of indicators. Each category is removed only once. For a frequent $j$ the independent counts have variance at most $C_r D_j^2$. They differ from their means by more than $C_r b D_j$ with probability $O(e^{-c_r b^2})$, by the same bound and $D_j\ge\sqrt H$. For example apply it at arguments $\pm b/D_j$ and use $e^x-1-x\le x^2$ for sufficiently small real $x$. Replacing $J$ by $F$ in the mean before assigning the rare indices changes that mean by at most $C_r H a_j$, since the total removed probability at any one site is at most $2rH/s$. The normalised change is $O_r(H/\sqrt s)$. Inserting the new holes has the same bound. This proves both state estimates except with probability $\nu$ over all suffixes, and validates the use of (4) after each removal. The estimates need only hold after averaging over the original counts. They require no independence between the counts and the later scalar parameters used for the associated data.

Use sufficiently large fixed multiples of $b$ trials for each rejection loop and allow a bounded fallback on exhaustion. All these caps cost probability $\nu$ by the lower bounds. Rounding (5), the suffix probabilities and the other scalar choices to errors $O(2^{-b})$ costs probability $\nu$ in total by shared uniforms. The tilt can be computed to more than $b$ bits, with slack for the comparisons and the normalisations. Using the resulting common tilt in proposal and acceptance leaves the exact conditional identity intact. The finite number of deterministic suffixes is $O(\log N)$, all fixed $F$ are drawn from a constant-size list, and the logarithm preprocessing therefore costs $\widetilde O(n)$. Index proposals, collision tests, holes, direct samples and terminal tables require only polynomial work in $b$ per query. This proves the lemma.

## Reusing Gaussian draws

We extend [[ADAPTIVE_SCALAR_REDUCTIONS]] to permit dependence on the same Gaussian entries that determined earlier linear reductions. The construction uses conditional Gaussian sampling on successively smaller groups of sites. All normalisations of small covariance matrices are handled even at exact rank drops.

In either case of [[ADAPTIVE_SCALAR_REDUCTIONS]], the following more general stage is allowed. Its local inputs are independent standard Gaussian blocks $Z_i$ of bounded dimension, fresh when the stage starts.

1. Before the local functions are evaluated, the program is given
$$
T=\sum_{i=1}^N C_i Z_i ,
$$
of bounded dimension, with model-dependent dyadic coefficients of polynomial bit length in $b$ and polynomial magnitude. These include any model linear observations in their chosen dyadic simulation. The coefficients are available within the preprocessing budget of that theorem.
2. The scalar $y$ of the stage may now depend also on $T$ through the ordinary operations. The sums returned by the stage use the values $g_i(y,Z_i)$ with the **same** $Z_i$ as in $T$. The earlier observations and other scalar coefficients are still available outside these sums.

This gives advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for all integers $k\ge1$. For example the theorem covers $\sum_i (Z_i-\operatorname{mean}Z)_+$ with an ordinary normalisation and any subsequent scalar operations. It also permits several previously observed projections, arbitrary linear dependencies among them, and a nonlinear scalar function of their values entering every local maximum.

### Normalised observations and groups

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

### A conditional draw on one group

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

### Batched implementation

Work with the same $L$ columns as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. For each group the finite calculation chooses $c$ by rounding the stored $r$ to the nearest integer vector, with a bounded fallback outside $[-2b,2b]^p$. This gives $\operatorname{poly}(b)$ possible centres. Use $b$ independent proposal attempts per removal, choosing the first acceptance separately in each column. For each fixed possible $c$ and each attempt, generate the following **joint** tuple on the group:
$$
\left(Vw,\quad \left(\sum_{i\in A} c_{ji}\, g_{i,j}(y,U_i^\top c+w_i)\right)_j\right). \tag{1}
$$
Here $c_{ji}$ are the original output weights, distinct from the centre $c$. Use the new-block procedure of [[ADAPTIVE_SCALAR_REDUCTIONS]], with independent seeds for the attempts and centres. Include the linear responses $Vw$ as extra sums in that same procedure so they use the same local draws. For a fixed centre the shifts are model-dependent. Thus the only varying scalar parameter inside $g_i$ is $y$. The joint tuple fits the earlier theorem with its original number of lists up to logarithmic factors. One may run the procedure for the full batch for every centre and select the appropriate results, avoiding any distributional assumption on how many columns use each centre. Add the selected sums over removed groups and include the final bounded number of sites. All group and attempt overheads are logarithmic powers.

Before overflow tests and fast numerical evaluation this gives an ideal finite calculation with conditionally pairwise independent columns, exactly by the transition-law argument of the previous theorem. Initial normalised observations can be drawn by separate rounded Gaussian draws in that calculation. Every centre choice and first-acceptance decision is made within one column. The conditional uniformity of new masks and uniforms given the past suffices even though the observations and the selected sums are strongly dependent.

### Marginal accuracy

For a single column couple the finite calculation before fast evaluation to the exact conditional construction. Use the same initial normal draws up to the usual rounding error from [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], and approximate the bounded model quantities $U_i,D,H,dU^\top$ to $2^{-2b}$ or better. Couple each proposal (1) using [[ADAPTIVE_SCALAR_REDUCTIONS#One parameter charts|One parameter charts]] for all its functions together. The reference $w_i$ have independent normal law conditional on the past. The centre used in the **reference** procedure can always be the finite calculation's chosen centre as long as it is within one per coordinate of the true $r$. Otherwise use a true nearest centre. This preserves the exact conditional law since the choice precedes all current proposals and rejection is exact for each centre. On the comparison event below the two choices coincide by construction. No lower bound on the distance to a half-integer is needed.

All reference observations and all proposed normals among the polynomially many entries and attempts have magnitude at most $b$ off negligible tails. Allowing a larger fixed multiple of $b$ in local bounds covers the translated proposals. The linear tuple $Vw$ is independent of the scalar parameter in its defining function. In particular, an error in $y$ does not enter the propagation equation for $r$. Up to an acceptance disagreement and except for negligible coupling failures, the norm error $e$ in $r$ after a common acceptance obeys
$$
e_{\rm next}\le 2e+N^{O(1)}2^{-b}.
$$
Indeed $\|D\|_{\rm op}\le\sqrt2$, all centre and observation magnitudes on the good event are polynomial, and the new linear tuple has only fresh sampling, coefficient and quantisation errors. Quantise group sums as in the earlier theorem. Across $O_p(\log N)$ steps the error stays $N^{O(1)}2^{-b}$, validating the centre choice. The rejection probabilities differ by at most $N^{O(1)}2^{-b}$ since $x\mapsto\exp(-\|x\|^2/2)$ has bounded derivative, and can be evaluated to $2^{-b}$ with the elementary series, using zero beyond a sufficiently large cutoff. Coupling the acceptance uniforms gives a negligible probability of disagreement even summed over all attempts. The probability of needing more than $b$ attempts in any group is negligible by the constant acceptance lower bound on the reference calculation. It can continue with additional reference draws on that exceptional event.

For the nonlinear tuple in (1), parameter and shift errors propagate through the original ordinary operations with polynomial Lipschitz bounds. These errors are added across groups. They are never iterated through the local functions in the update of $r$. Thus any earlier stage errors receive only a polynomial amplification from this entire new stage, apart from the fixed number of ordinary padded simulations already covered by Theorem 8. The direct formula for the last few sites has bounded projection norms. This proves the marginal coupling required by [[ADAPTIVE_SCALAR_REDUCTIONS]].

### Cost and final error

For comparison with the fast arithmetic, use the same independently dithered quantisations at all group sums, including linear observations inside (1). Use identical finite calculations outside them, including the centre choices and rejection tests. Conditional on agreement at earlier quantisations the next inputs to the fast sums are identical, so the original comparison works over all the additional steps. Set the allocated overflow probability per call to the reciprocal of four times a fixed polynomial upper bound on the total number of calls. This costs another logarithmic power. Repeating full trials as in the previous theorem covers the overflow and leaves error $O(V_N/L)+\nu$.

Every attempt for each centre costs at most $\widetilde O(N^2+L)$ in the local case, or $\widetilde O(N^3+NL)$ in the dense case. The number of such attempts is $\operatorname{poly}(b)$. The original uniform budgets and absorption of negligible errors by [[REGULAR]] prove the claim.

### Remaining issue

This proof uses the exact conditional density of a linear observation. It leaves open general reuse after a nonlinear reduction. It also leaves open several arbitrary scalar parameters inside the same local branch tests and subsequent dense products of nonlinear dense responses.

## Reusing polynomial observations

The single-parameter sampling theorem in [[ADAPTIVE_SCALAR_REDUCTIONS]] allows a stronger form of reuse than [[REUSING_CATEGORY_COUNTS#Reusing Gaussian draws|Reusing Gaussian draws]]. It suffices for the previously observed sums to be polynomial in the local Gaussian entries. No nondegeneracy of the polynomials or restriction on the inverse condition numbers of their covariance matrices is required.

Under the assumptions of [[REUSING_CATEGORY_COUNTS#Reusing Gaussian draws|Reusing Gaussian draws]], one may replace the observation by
$$
T_0=\sum_{i=1}^N F_i(Z_i)
$$
for any fixed list of fixed-degree polynomial observations as in [[CONDITIONAL_POLYNOMIAL_SUMS#Balancing the observations|Balancing the observations]]. Each stage may use its observation and the preceding scalars to compute a scalar $y$. It may then form the sums of $g_i(y,Z_i)$ allowed in [[ADAPTIVE_SCALAR_REDUCTIONS]], using the very same entries. In particular these local $g_i$ may contain arbitrary ordinary maxima. The allowed number of output sums and the role of live square products are as in that theorem. The resulting architectures admit advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for all $k\ge1$.

Scalar coefficients can be inserted between polynomial observations. For example a sequence of polynomial reductions and arbitrary scalar operations can precede the parameter $y$ if all required local moments can be placed in $F_i$ by treating the intervening scalars as indeterminates and expanding the fixed-degree monomials.

Use the partition and notation of [[CONDITIONAL_POLYNOMIAL_SUMS#Balancing the observations|Balancing the observations]], and put
$$
B=b^5,\qquad \sigma=2^{-b^2},\qquad \epsilon=2^{-b^4}
$$
as in [[CONDITIONAL_POLYNOMIAL_SUMS]]. The tilde hides fixed powers of $b$. In this proof all approximations of proposal sums, including the new polynomial observations, can be requested at accuracy $\epsilon$ or better. Changing these precision exponents does not change any cost bound up to the tilde.

#### Reference experiment

Truncate the fresh site normals to the boxes of radius $B$. Work in each positive-rank group separately and give the program the observation of that group with independent added noise. In normalised coordinates this is
$$
r_0=S_{R_0}=\sum_{i\in R_0}Y_i^{R_0}(Z_i)+\sigma G
$$
for a standard normal $G$ independent of all else. Use the observation recovery of the balancing lemma, adding the known means, to produce the original $T_0$ up to the additive error. Its noise magnitude on polynomial boxes is at most $N^{O(1)}\sigma$. All observed sums are first generated by the unconditional fast sampler, including the coordinates within each group jointly. For a zero-variance group the observation is deterministic. Draw its sites unconditionally by [[ADAPTIVE_SCALAR_REDUCTIONS|Lemma 21]] once $y$ is known. Set-aside sites, of which there are $\operatorname{poly}(b)$, can instead be generated individually and stored. Only the observation values of the other sites are retained from this first draw.

Compute $y$ from these observations. It now suffices to draw each remaining group's sites **conditional** on its noisy observation. This gives back the reference joint law, since the groups and their added noises were independent. It remains true when earlier external randomness is also used in $y$. Truncation and the added noises change the original output negligibly by the polynomial bounds and Lipschitz estimates of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] and [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS]]. Only the true inference operations are used for this last comparison.

#### A batched sampler for independently tilted sites

At a tail $R$ omit the superscript on $Y_i^R$. For a common parameter $\lambda$ with $|\lambda|\le 2b$ the tilted site density on its box is proportional to
$$
e^{\lambda\cdot Y_i(z)} e^{-|z|^2/2}.
$$
We need independent samples at the sites in a proposed set $A\subseteq R$, and the joint sums of $Y_i$ and of the desired local functions $g_i(y,z)$ with their weights. We show that the same batch cost as in [[ADAPTIVE_SCALAR_REDUCTIONS]] applies, even when $\lambda$ varies by column.

Use the chart proof of [[ADAPTIVE_SCALAR_REDUCTIONS#One parameter charts|One parameter charts]] for the site box, with the truncation radius $B$ here and polynomially increased auxiliary precision. That proof applies verbatim to a truncated normal: the chosen radius and precision can be different polynomials in $b$ as the discarded Gaussian tails are not part of the truncated law. Include $Y_i$ among the requested local functions, approximating its coefficients by dyadics to sufficiently high polynomial precision. Include the local coordinates themselves. The only parameter in the semialgebraic chart selection is $y$.

Under the untilted site law compute a polynomial approximation of
$$
R_i(\lambda,z)=
\frac{e^{\lambda\cdot Y_i(z)}}{\mathbb E e^{\lambda\cdot Y_i(Z_i)}} .
$$
Use the larger cube $[-2b,2b]^p$ for $\lambda$. On this cube $|\lambda\cdot Y_i|\le 2b\sqrt p\,b^{-40}$ by the balancing bounds. The ratio is between $1/2$ and two for large $b$. The numerator can be approximated uniformly to $\epsilon^{10}$ by an exponential polynomial. Integrate that polynomial against the polynomial density on the box as in the proof of [[CONDITIONAL_POLYNOMIAL_SUMS]] to approximate the denominator. This polynomial is within $1/2$ of one, so use the geometric series for its reciprocal. Thus one obtains polynomial degrees and lengths with uniform error below $\epsilon^6$. The same construction works at higher polynomial precision as needed.

On each chart multiply the approximate normalised density by the resulting polynomial evaluated on the chart coordinates. The errors can be kept below $\epsilon^5$ by sufficiently accurate chart approximations: the coefficient and degree bounds of the ratio polynomial give a derivative bound of $2^{\operatorname{poly}(b)}$ on its box with slack. On the grid of $y$ the new normalised densities still lie between fixed positive constants for all $\lambda$ in the cube. The summed integrals, with the original chart constants, still agree with the same constant normaliser up to $\operatorname{poly}(b)\epsilon^5$. Indeed the ratio has expectation one for every $\lambda$, and it is bounded on the discarded sets. The total of the chart constants is bounded by the original integral times a constant, by the positive lower bounds. Use the grid-to-hull step of [[ADAPTIVE_SCALAR_REDUCTIONS#One parameter charts|One parameter charts]] with the increased degree, uniformly for the other variables.

Finally apply the positive tensor Bernstein expansion of that lemma jointly in the affine coordinate of $y$, the $p$ affine coordinates of $\lambda$ and the chart variables. The inverse operator estimate there applies in the increased fixed dimension. In place of a single choice $m$ one has a multi-index of bounded dimension, with probabilities the products of the appropriate Bernstein polynomials. The coefficients of the summed mass in these parameters differ from the constant normaliser by at most twice its uniform approximation error, by the same inverse-operator bound. Thus sampling this multi-index with the common product probabilities, followed by the fixed mixtures and polynomial box maps of the lemma, achieves marginal coupling errors at most $\epsilon$ in both value and probability. Use enough binary digits, for example $2b^4$, in the common-mask choice of [[ADAPTIVE_SCALAR_REDUCTIONS]]. There are still only $\operatorname{poly}(b)$ choices. The masks and interval nodes in the batch procedure are unchanged except for polynomial factors. All $\lambda$-parameters used in the proposal can be chosen dyadic. In particular this procedure has the original cost even if $\lambda$ and $y$ are unrelated, because the new parameters enter only through the bounded density ratios.

#### Removal of a group of sites

At a current tail $R$ the observation is $r=S_R$. Write $R'$ for the next tail, $A=R\setminus R'$, $D=L_{R'}^{-1}L_R$, and put $Y_A=\sum_{i\in A}Y_i^R(Z_i)$. In the reference experiment, using the very same smoothing variable,
$$
S_R=Y_A+D^{-1}S_{R'} .
$$
Given $S_R=r$ the conditional law is unchanged by tilting by any $\lambda$ on $S_R$. Choose a dyadic $\lambda$ within one of the observation, with $|\lambda|\le2b$ on the good event $|r|\le b$. Under this tilt the variables in $A$ have the independent tilted site laws and $S_{R'}$ is independent of them with tilt $\lambda'=D^{-\top}\lambda$. Since $\|D^{-1}\|\le1$, this tilt fits the density lemma. For a proposed $A$ the new observation is
$$
r'=D(r-Y_A).
$$
Its conditional likelihood factor relative to the site proposal is
$$
|\det D|\, f_{R'}^{\lambda'}(r')/f_R^\lambda(r).
$$
Hence accept the proposed joint sums with probability $f_{R'}^{\lambda'}(r')/C$ for a fixed upper bound $C$ from [[CONDITIONAL_POLYNOMIAL_SUMS]]. At acceptance keep the proposed local sums and pass the new observation to $R'$. The expected acceptance is $f_R^\lambda(r)/(C|\det D|)$, bounded below by a positive constant by that lemma and $\|D\|\le\sqrt3$. At an actual acceptance, conditioning the remaining sites on $S_{R'}=r'$ is exactly the next required step, since their joint noise and sites were independent of the proposed sites before conditioning. No sites in a rejected proposal are reused.

The reference procedure can be defined also on exceptional observations by ordinary conditional sampling, with no complexity claim for that part of the reference law. Each accepted tail observation in the reference procedure has the unconditioned marginal of its $S_R$. This follows from the sequential conditional construction, which reproduces the reference joint law. Thus the probability that any accepted observation has norm greater than $b$ is negligible. At the start the same is true by part 1 of the density lemma. The use of independent numerical approximations to choose nearby tilts does not change these facts, since for every tilt the exact rejection step gives the same conditional law.

#### Terminal tail

On reaching the last tail $R$ choose the bounded set $P$ of part 3 of the density lemma. For $A=R\setminus P$ propose the tilted sites as above. Now accept with probability
$$
h^\lambda(r-Y_A)/C_b
$$
where $C_b$ is a polynomial upper bound from that lemma. The mean probability is $f_R^\lambda(r)/C_b\ge c/C_b$ on the good event. At acceptance, draw the remaining sites $P$ conditional on the sum value $x=r-Y_A$ using part 3. Compute their local contributions directly. The total size of this tail is polynomial in $b$, so the terminal rejection and integration routines can be applied separately in each column at polynomial cost. The smoothing density makes all likelihoods ordinary densities even when the individual observation functions have singular distributions.

#### Accuracy in one column

Take $b$ attempts at every nonterminal step and $\lceil b C_b/c\rceil$ at the terminal one. The probabilities of exhausting them along the good reference history are bounded by $e^{-c' b}$. Use a bounded fallback on any failure.

For the ideal batch before fast numerical evaluation, use the finite site samplers, scalar quantisations and exact affine uniform points of [[ADAPTIVE_SCALAR_REDUCTIONS]]. Its marginal comparison to the reference experiment goes as follows.

- Approximate initial normalised observations and linear transformations to errors at most $N^{O(1)}\epsilon$ with negligible exceptional probability. This uses the unconditional sampler on the truncated sites and an independent rounded Gaussian for the added noise, all at polynomially increased precision. Maintain the observations with grid step at most $\epsilon$ and the corresponding dithered quantisations. If the program computing $y$ introduces additional rounding error, only the ordinary local sums are affected. The proposed $Y_A$ has no dependence on the parameter $y$ in its defining function.
- In the reference rejection step use the dyadic tilt selected by the finite calculation as long as it meets the distance and magnitude requirements. If it does not, the reference may use its own choice. Prior to any disagreement, an observation error $e$ propagates to at most $2e+N^{O(1)}\epsilon$ on common acceptance, by $\|D\|\le\sqrt3$ and the tilted coupling of the joint sums. There are $O(\log N)$ removals so the bound remains $N^{O(1)}\epsilon$. This validates the common tilt choice, for instance taking the stored observation itself inside the magnitude cutoff. Outside the good comparison one can define the reference conditional law separately.
- In each nonterminal proposal, the probability of $|r'|>b^2/2$ is negligible for $|r|\le b$. Indeed under the tilt the exponential moments of $Y_A$ in any fixed coordinate at arguments $\pm1$ are bounded by $\exp(O_p(1+b))$: apply the expansion (3) of the density lemma to the subset, with covariance bounded above by $I$, at $\lambda$ and at the shifted tilt, and subtract. The error proof for (3) only needs the upper covariance bound for this use. Exponential Markov and $\|D\|\le\sqrt3$ give the claim. The finite computation can reject outside $|r'|\le b^2$. Within range the density accuracy and Lipschitz estimate imply that sharing the acceptance uniform costs only $N^{O(1)}\epsilon$ in disagreement probability. Use sufficiently many bits for that comparison.
- For the terminal density use the stability bound for (4) in [[CONDITIONAL_POLYNOMIAL_SUMS]]. The probability of an acceptance disagreement from the numerical errors is $O(\epsilon^{1/2})$. Reject also when the computed density is below $2\epsilon^{1/3}$, which costs $O(\epsilon^{1/3})$ per attempt. On common acceptance the two conditional laws of the pivot variables differ in total variation by $O(\epsilon^{1/2}/\epsilon^{1/3})$, by normalising the $L^1$ comparison. The conditional sampling error from part 3 is negligible as well. This compares the last **values** of the local functions by their ordinary polynomial Lipschitz bounds. A bounded fallback can be used on a failed numerical test.

All exceptional probabilities are negligible after the polynomial number of operations and columns. The ordinary local $g_i$ and any earlier scalar computations are compared at their true inputs by polynomial Lipschitz bounds, with errors from earlier stages amplified through the original functions only. In particular the parameter $y$ has no influence on the observation recursion of the reference law. Group outputs are added, and the number of stages in the original program is fixed. The padded Gaussian simulations of Theorem 8 have the same precision margins as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. This proves negligible marginal errors for the clipped output, including the noise and truncation error of the reference experiment.

#### Averaging, printing and budgets

Conditional on the entire past of the finite calculation, the new proposals can use independent seeds between attempts and conditionally pairwise independent columns within each attempt, with the law of each transition depending only on that column. This follows from the fixed-mask and interval argument in [[ADAPTIVE_SCALAR_REDUCTIONS]]. Use separate fresh randomness per column for each likelihood test and terminal sampling. Thus the complete ideal columns are pairwise independent given the model. The first observation samples are used only through their stored summaries apart from the sites explicitly set aside. The marginal comparison, pairwise independence and clipping give error at most $V_N/L+\nu$ for the ideal average with the notation of that theorem.

For the fast circuit use the dithered quantisations of that theorem at increased precision on the sums. All other scalar calculations can be identical finite routines in the ideal calculation and the implementation. At the first possible disagreement the histories coincide, so the fast-sum error and quantisation comparison apply conditionally, as before. Choose the overflow capacities for an inverse-polynomial-in-$b$ upper bound per call with total at most $1/4$. The number of groups, tails, centres of interval nodes per site, lists per scalar coordinate, and attempts contributes only logarithmic powers. Repeat full trials as before. The resulting error is $O(V_N/L)+\nu$.

The preprocessing for the partition and the densities is within $\widetilde O(N^2)$ apart from the originally allowed model preprocessing. The work bounds including printing are $\widetilde O(N^2+L)$ for a local stage and $\widetilde O(N^3+NL)$ for a dense stage by [[ADAPTIVE_SCALAR_REDUCTIONS]]. With $L$ the next power of two at least $N^{k+1}$, these are within the order-$k$ budgets for $k\ge1$ as proved there. Small widths and budgets, scalar-only inference and regularity are handled by the same argument. This concludes the proof.

### Limitation

The polynomial assumption concerns the observations made **before** reusing the draws. After a maximum, a coordinate can be almost a discrete two-point variable with an arbitrarily narrow transition region. A uniform Fourier gap as in (1) of [[CONDITIONAL_POLYNOMIAL_SUMS]] then does not follow from its variance. General nonlinear dense feedback is also outside the result.

## Reusing the counts

#### Site probabilities and conditional laws

Truncate the normal blocks at $4b$, losing probability $\nu$. Compute their categorical probabilities, including the exceptional parts, to absolute error $2^{-10b}$ by the fixed-dimensional chart and integration argument of [[GAUSSIAN_CHARTS]]. Use its polynomial normal density and dyadic bands, integrating the approximating chart polynomials. Delete categories of computed probability below $2^{-2b}$, and renormalise the remaining dyadics to rational probabilities. The product law changes in total variation by $\nu$, by summing the site errors. All retained true probabilities are at least $2^{-2b-1}$. On a site with no ordinary category left, treat the site as exceptional with probability one.

For any retained piece, the Gaussian coordinates and $g_i(y,Z_i)$ conditional on membership can be sampled to coupling accuracy $2^{-b}$ in probability and value by the same construction as [[ADAPTIVE_SCALAR_REDUCTIONS#One parameter charts|One parameter charts]]. In that proof restrict the charts to the piece, whose tests are independent of $y$. Take a sufficiently increased polynomial accuracy for the original density, discarded volume and chart approximations. The common integrated unnormalised mass $H_*$ is now at least $2^{-2b-2}$ times the old one. The grid-to-hull and inverse Bernstein operator estimates there are absolute. After division by the new lower bound the errors can still be taken below $2^{-b}$ with polynomial precision. The positive bounds on the density divided by its band power and the normalised widths are unchanged. For exceptional sites sample only the coordinates, without a parameter, and keep them for both computations. When a label is supplied individually the conditional sampler can be called directly on a single query at polynomial bit cost.

#### Exceptional sites

Independently select the exceptional sites with the just computed probabilities. The expected count is polynomial in $b$ by (1), since truncation and the probability approximations cost $\nu$. Cap it by a sufficiently large power $b^c$. The probability of overflow is $\nu$ by the exponential Markov bound for a sum of independent indicators.

Here is one implementation for many columns. Precompute a balanced binary tree of intervals of sites. At a node store the probability of no selection, the product of its two child values. Sample whether the root is occupied. At every occupied node draw the two child occupancy bits from their independent Bernoulli laws conditioned on at least one success. Descend on occupied children only. Each occupied node contains at least one selected site, so the cap of $b^c$ suffices separately at every level. Node probabilities can be rounded up to errors $O(N2^{-10b})$ by rounding products to $10b$ fractional bits and using the unit interval Lipschitz bound in each argument. For a positive probability of occupation the denominator is at least the smallest positive selection probability, at least $2^{-2b-2}$. Nodes with zero probability can be identified by exact Boolean flags. Thus the entire sampling changes with probability $\nu$ under this rounding and finite-bit choices. All addressed reads are implemented for the whole batch by sorting. Preprocessing costs $\widetilde O(N)$, and sampling costs $\operatorname{poly}(b)$ per column up to sorting.

Draw and store the selected sites individually as above. Conditional on the list, all other site labels are independent with probabilities restricted to the ordinary categories. The remaining observations are determined by category counts.

#### Grouping the ordinary sites

For each site with positive total ordinary probability, condition its computed probabilities on the ordinary set. Group sites by the list of levels used, by which categories have positive probability, by a most probable category designated zero, and by the dyadic band $[a_j,2a_j)$ of every other positive probability. There are only $\operatorname{poly}(b)$ groups by the bit bounds and fixed number of labels. The grouping depends on the model alone. Within each group the hypotheses of [[REUSING_CATEGORY_COUNTS#Conditional counts|Conditional counts]] hold. For each column supply the selected exceptional locations as deletions. The sum of their caps is still polynomial in $b$ even if the same cap is allocated per group.

First obtain each group's count vector by one batch call under the ordinary product law, subtracting the deleted terms. Generate $T_0$ by the levels, the deterministic terms and the exceptional contributions. Use it to obtain $y$. At this point the initial ordinary labels may be forgotten. Run the conditional algorithm of [[REUSING_CATEGORY_COUNTS#Conditional counts|Conditional counts]] separately in each group, using $y$ to generate the associated local data in each proposal or individual call. In a batch proposal calculate the needed count indicators jointly with all the local sums. Remove each hole's contributions by evaluating the identical proposal at that individual index. These evaluations, and the individually selected sites, cost $\operatorname{poly}(b)$ per column for the local case and $\widetilde O(N)$ in the dense case including the output weights. Accepted sites are used exactly once. The final stored exceptional sites are used with their original values.

For the exact reference experiment the conditional algorithm reproduces the original joint distribution of counts, ordinary labels and coordinates. Indeed, given the counts and exceptional locations and coordinates, the ordinary label arrangements are independent between groups with exactly the respective posterior laws. The parameter $y$ is computed from the recorded data and external variables. Within an arrangement the ordinary coordinates are independent under their indicated site conditions. This is why the common-level representation is useful even if many of the probabilities are tiny. The replacement of the observations by their stated levels costs only $\nu$ in value on the boxes. All continuity estimates in comparing to the original program concern its ordinary operations and apply as in [[REUSING_CATEGORY_COUNTS#Reusing polynomial observations|Reusing polynomial observations]]. In particular there is no continuity requirement on the partition tests as functions of the parameter.

#### Implementing the batch proposals

At a call on a fixed interval and allowed set $F$, first generate label (1) of [[REUSING_CATEGORY_COUNTS#Conditional counts|Conditional counts]] at every nominal site. The vector of tilts lies in a fixed-dimensional cube. Here are details giving fixed masks as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. For $j\in F$, the ratio to its probability at zero tilt is
$$
 R_{ij}(\lambda)=
 \frac{e^{\lambda_j}}{\sum_{l\in F}q_{il}^{F,0}e^{\lambda_l}}.
$$
On the cube it lies in $[e^{-2},e^2]$. Approximate by a polynomial of degree and bit length polynomial in $b$, uniformly to $2^{-5b}$. Use Taylor polynomials for the exponentials and the geometric expansion of the reciprocal about a fixed upper bound on the denominator with slack. The denominator is uniformly bounded away from zero. Use the positive Bernstein expansion of [[GAUSSIAN_CHARTS]] in the affine coordinates $(1+\lambda_j)/2$. With common degree polynomially large in the approximation degree, every coefficient is positive. For each multi-index the sum of the coefficients weighted by $q_{ij}^{F,0}$ over $j$ is within $2^{1-5b}$ of one by the same inverse-operator estimate applied to the approximated identity $\sum_j q_{ij}^{F,0}R_{ij}=1$.

Choose the multi-index by the product of the common binomial probabilities. At each index choose $j$ in proportion to the positive weighted coefficients. The resulting law is within $O(2^{-5b})$ of (1). After rounding its fixed cumulative-probability intervals, this second choice is a box mask of one further independent uniform. Use the digit trick of [[ADAPTIVE_SCALAR_REDUCTIONS]] for each common binomial choice. The count indicators are included as exact labels of the masks.

Conditional on $j$, sample the parameter-dependent local tuple as above, using additional independent uniforms. Refine the intervals of the parameter grid by the finitely many ordinary categories, then run the common-node construction of [[ADAPTIVE_SCALAR_REDUCTIONS]]. Each term now has the original form of a box polynomial multiplied by a column factor. Indeed each extra choice for $\lambda$ adds only fixed masks, with selected binomial index depending on the column. Taking products with the choices for $y$ and with the fixed category masks creates polynomially many terms in $b$ and uses only boundedly many uniform coordinates. The same procedure applies to the initial count call with no parameter-dependent local data. A single-site read at a hole uses the very same node, column number, torus seeds, masks and polynomial maps as the batch call. In the finite implementation use sufficient guard precision and read the masks directly. For the full count sums, rounding to the nearest integer after the fast evaluation recovers the exact ideal integer outside the negligible evaluation error and overflow events.

#### Error and work

Use the ideal affine torus points and common-mask computations in each call. At every new call, conditional on the earlier history, proposals for two different columns have product law and the marginal law of a column depends only on its own history and the model. This follows from the proof of [[ADAPTIVE_SCALAR_REDUCTIONS]], including individual reads at holes. Use new independent seeds for each attempt, and separate per-column coins for exceptional lists, rejection, assignment of rare labels and terminal sampling. Caps are applied separately per column, masking inactive calls. Thus ideal columns are pairwise independent given the model. Each conditional probability comparison and label choice can be coupled with its reference counterpart with probability of disagreement $\nu$ over all sites and attempts by the preceding bounds. Auxiliary output values drawn at a given label couple by the conditional chart bounds. Comparing the ideal column to true inference uses the polynomial Lipschitz bounds on the original computations for changes in $y$ and in the retained Gaussian coordinates. No stability of a count posterior with respect to $y$ is needed.

Apply the dithered quantisation and overflow-retry argument of [[ADAPTIVE_SCALAR_REDUCTIONS]], with precision increased for the polynomially many operations and arrays. Noninteger sums are routed through the same quantisations in the two implementations. Individual hole corrections are evaluated to increased precision before this rounding. The count sums use their integer property. On prior agreement, the fast-sum approximation and mask coupling estimates apply to the current call at its exact finite parameters. Use one common cap for the small-box hits in each call, with overflow probability at most the reciprocal of four times a polynomial upper bound on the call count in $b$. Repeating full independent trials and accepting the first without overflow costs at most a constant factor in ideal mean squared error, plus $\nu$. This gives error $O(V_N/L)+\nu$ for $L$ the next power of two at least $N^{k+1}$, with the bounded final output. On model exceptions the contribution is at most a constant times their probability.

The groups, suffixes, repetitions, masks and individual reads cost only powers of $b$ beyond the bounds of [[ADAPTIVE_SCALAR_REDUCTIONS]]. Perform the elementary probability computations, interval groupings, fixed-dimensional integrations and tree operations with the same uniform construction, padding all polynomial-size-in-$b$ tables to their deterministic capacities. All bounds and overflow flags can be enforced on every input. The total size and printing time are $\widetilde O(N^2+L)$ in the local case and $\widetilde O(N^3+NL)$ in the dense case. The budget and regularity arguments of that theorem now apply, including the other budgets and finite widths. This proves the result.

### Range

The count reduction uses a bounded list of common levels. A sum of independently selected **site-specific** weights may have many more possible values than any fixed tuple of category counts. The proof also leaves open a later dense product applied to nonlinear mixtures of the current dense sums.

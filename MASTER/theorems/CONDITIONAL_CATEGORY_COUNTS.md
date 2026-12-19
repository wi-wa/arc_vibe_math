# STATEMENT

**Lemma 22.** This lemma is the discrete analogue of [[CONDITIONAL_POLYNOMIAL_SUMS]]. The site probabilities may be extremely small. Neither equal probabilities within a category nor a positive lower bound on all the nonzero probabilities is needed.

# PROOF

## Setting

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
Here $\lambda$ is common to the sites, may vary by query and satisfies $|\lambda|_\infty\le 1$. We can read counts from the call, accumulate weighted sums of associated local data sampled jointly with the labels, and read individual proposed sites as needed. This is the operation implemented in [[REUSING_CATEGORY_COUNTS]].

## Lemma

After $\widetilde O(n)$ preprocessing there is a conditional sampler requiring $\operatorname{poly}(b)$ calls and $\operatorname{poly}(b)$ other bit cost and individual reads per query. This overhead excludes the work of accumulating the requested weighted sums in a call. A bounded number of local data per individually sampled site can be generated separately. All intervals and allowed sets can be listed in advance, with $\operatorname{poly}(b)$ possibilities. The caller can sample the original counts using one unconditioned call and deleting the listed sites.

When exact label proposals are used, the sampler can couple with the true posterior with failure probability $\nu=O_C(N^{-C})$ for every fixed $C$, **averaged over the original counts** conditional on the deletion list. All scalar arithmetic can use $\operatorname{poly}(b)$ bits. It suffices to couple the proposals with error probability $\nu$ at the same tilts. Auxiliary information used for the local data may depend on the true counts and on external randomness. Given those, it must supply no additional information about which labels realise the counts.

## Common estimates for count probabilities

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

## Removing categories and halving the sites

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

## Probability bounds and implementation

Consider the ideal experiment with unlimited sampling and an exact posterior on any exceptional state. Each state with its accepted history has the law obtained by revealing the same part of the original product assignment, by the conditional identities just proved. The nominal suffixes and removed categories at every step are deterministic. For a given suffix condition only on the original deletions and the locations of its previously removed categories. At the other sites the labels are independent restricted to $J$. Therefore the count of any category to be removed now has mean at most $C_r H$, and exceeds a sufficiently large multiple of $H$ with probability $O(e^{-c_r H})$ by the exponential Markov bound for sums of indicators. Each category is removed only once. For a frequent $j$ the independent counts have variance at most $C_r D_j^2$. They differ from their means by more than $C_r b D_j$ with probability $O(e^{-c_r b^2})$, by the same bound and $D_j\ge\sqrt H$. For example apply it at arguments $\pm b/D_j$ and use $e^x-1-x\le x^2$ for sufficiently small real $x$. Replacing $J$ by $F$ in the mean before assigning the rare indices changes that mean by at most $C_r H a_j$, since the total removed probability at any one site is at most $2rH/s$. The normalised change is $O_r(H/\sqrt s)$. Inserting the new holes has the same bound. This proves both state estimates except with probability $\nu$ over all suffixes, and validates the use of (4) after each removal. The estimates need only hold after averaging over the original counts. They require no independence between the counts and the later scalar parameters used for the associated data.

Use sufficiently large fixed multiples of $b$ trials for each rejection loop and allow a bounded fallback on exhaustion. All these caps cost probability $\nu$ by the lower bounds. Rounding (5), the suffix probabilities and the other scalar choices to errors $O(2^{-b})$ costs probability $\nu$ in total by shared uniforms. The tilt can be computed to more than $b$ bits, with slack for the comparisons and the normalisations. Using the resulting common tilt in proposal and acceptance leaves the exact conditional identity intact. The finite number of deterministic suffixes is $O(\log N)$, all fixed $F$ are drawn from a constant-size list, and the logarithm preprocessing therefore costs $\widetilde O(n)$. Index proposals, collision tests, holes, direct samples and terminal tables require only polynomial work in $b$ per query. This proves the lemma.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

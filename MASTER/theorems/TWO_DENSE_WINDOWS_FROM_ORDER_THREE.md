# STATEMENT

**Lemma 9.** The architecture $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] is advice-free [[MECHANISTIC_TO_ORDER_K|mechanistic to order $k$]] for every fixed integer $k\ge3$.

This resolves the case $d=2$ of the candidate in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]]. For [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]] the remaining order of this example is one by [[TWO_DENSE_WINDOWS_AT_ORDER_TWO]].

# PROOF

## Algorithms used

Use the printer and precision conventions of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Write $\widetilde O$ for fixed polylogarithmic factors and $\nu$ for quantities smaller than any power of $1/N$. Two matrix products are useful.

1. Put $\beta=k+1-13/200$. As $\beta<\beta_k$ for $k\ge3$, the rational block algorithm of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] prints and evaluates an $N\times N$ by $N\times\lceil N^\beta\rceil$ dyadic product in $\widetilde O(N^{k+2})$. This uses [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent theorem]].
2. An $N\times m$ by $m\times C$ dyadic product for $m=\lfloor N^{.46}\rfloor$ and $N\le C\le 2N$ costs $\widetilde O(N^2)$ to print and run, including polylogarithmic operand bit lengths. Here use Ryan Williams, [A Quasi-Linear Time Algorithm For Rectangular Matrix Multiplication](https://people.csail.mit.edu/rrw/ai-findings/rect-mm.pdf), Theorem 1.1. Split the columns in two and pad. Clear common dyadic denominators. Apply the finite-field algorithm separately for polylogarithmically many small prime moduli whose product exceeds twice the absolute size bound of each integer output, then reconstruct by the Chinese remainder theorem. The prime number theorem allows a polylogarithmic bound on the moduli, so trial division suffices for the printer. For circuit uniformity, Sections 4 and 5 of that paper give a fixed schedule of field operations on the input entries. Field construction, tables, exponents, permutations, block addresses, and interpolation points depend only on the dimensions and modulus. Execute this control flow at print time, emitting the field operations and tracking wire addresses, paying polylogarithmic overhead per step.

## Reduction to sign patterns

Use $p=5$ and the notation of Theorem 24. Work first with real Gaussians, writing $G=(w_0,w)$ for the final readout, independent of the selectors $(z,u,v,T)$ and matrices $M_1,M_2$. Write $q=\min(1,(\operatorname{mean}z)^2)$ and let $J$ be the number of active coordinates, those with $g_i>0$. We may return zero if $q>(1+\log_2 N)^2/N$ or $J>(1+\log_2 N)^5$ since this has probability $\nu$ by the proof of Theorem 24. Also return zero if $q<N^{-k-10}$, at squared cost at most $36N^{-(k+10)(4p+4)}$. Off these cases
$$
T_1=q^{2p}P(\langle G,e_*\rangle),\qquad T_2(x)=q^{2p}\lambda_xP(\langle G,e_x\rangle),\qquad P(t)=(q^2-t^2)_+
$$
sum to the output for all large $N$. We have $2\le\lambda_x\le 5$ and $\mathbb E_GT_2(x)^2\le C_0q^{4p+5}$.

The partial-window, unsaturated-input, and large-$J$ arguments of Theorem 24(c) apply verbatim with this $p$ and both dense layers. For clarity, if any window is partial, average $N^k$ full passes. The conditional probability of this branch given $z$ is $\widetilde O(Nq^2)$, giving squared error contribution $\widetilde O(N^{-(4p+5)}N^{-k-1})$. With full windows and $D=2^J>N^{k+1}$, use the Hermite truncation of the readout at degree $O(\sqrt J\log N)$, with the constant chosen using $c_2$ from the separation statement for $d=2$. Pairs lacking an opposite saturated coordinate have probability $O(1/D)$ and the remaining pairs have correlation at most $1-c_2/\sqrt J$ except on probability $\nu$. As in Theorem 24(c), $\widetilde O(N^k)$ passes suffice for the same error bound.

For full windows with $D\le N^{k+1}$, write $\Sigma$ for saturation of every active coordinate. Given $\Sigma$ the input to layer one is $q^3t$ on the active coordinates with $t$ uniform on $\{\pm1\}^J$, and zero elsewhere. The model-only term $T_1$ is computed once. Estimate the unsaturated contribution $\mathbb E_x T_2(x)\mathbf1_{\Sigma^c}$ by $N^k$ full independent passes with the same indicator. Its squared error averaged over $G$ is at most $C_0Jq^{4p+6}N^{-k}$. It remains to estimate
$$
H=\frac1D\sum_t T_2(t),
$$
and multiply by $\Pr(\Sigma)=(2\Phi(-q))^J$. If $D\le R=\lceil N^\beta\rceil$, compute $H$ exactly by the first matrix algorithm. Henceforth
$$
N^\beta <D\le N^{k+1}.
$$

## The first layer is sparse after a partial Walsh transform

Let $C=2^{\lceil\log_2 N\rceil}$, $P_0=D/C=2^L$ and split $t=(v,u)$ into $L$ prefix signs and $\log_2 C$ suffix signs. The first-layer vector normalized by $q^4$ has rows
$$
h_j(t)=\operatorname{clip}_{[0,1]}\left(\frac{\sum_{\ell=1}^J A_{j\ell}t_\ell}{q\sqrt N}\right),
$$
where $A$ consists of the active columns of $M_1$. Compute all $h_j(t)$ and their partial Walsh coefficients
$$
B_{jS}(u)=\mathbb E_v h_j(v,u)\prod_{\ell\in S}v_\ell,\qquad a_{jS}=\left(\mathbb E_u|B_{jS}(u)|^2\right)^{1/2}
$$
for subsets $S$ of the prefix bits. Keep the $mP_0$ largest $a_{jS}$ across all pairs $(j,S)$, setting the remaining blocks $B_{jS}$ to zero. Write $\widetilde h$ for the inverse partial Walsh transform. We claim
$$
\mathbb E_{M_1,t}\varepsilon_t^2\le\widetilde O(N^{-.30}),\qquad
\varepsilon_t=\|h(t)-\widetilde h(t)\|_2/\sqrt N,
\tag{1}
$$
uniformly given the selectors in this branch.

To prove this, put $B=(1+\log_2N)^3$. All margins $\sum_\ell A_{j\ell}t_\ell$ lie in $[-B,B]$ except on probability $\nu$. Extend the scalar clipped linear function of this margin to a continuous $4B$-periodic function, tapering linearly from 1 to 0 on $[B,2B]$ and using zero on $[-2B,-B]$. Its variation per period is 2, so the Fourier coefficients are $O(1/(1+|r|))$. A Fejér sum through $R_0=N^{20(k+2)}$ has uniform error $O((1+B/(q\sqrt N))\log R_0/R_0)$ by the Lipschitz bound and the first absolute moment of the Fejér kernel. This is $O(N^{-10(k+2)})$. These waves are only used for the estimate.

For one wave of frequency $\omega=\pi r/(2B)$, the suffix factor has modulus one. The sum over $S$ of the suffix $L^2$ norms of its prefix Walsh coefficients is
$$
\prod_{\ell=1}^L\big(|\cos(\omega A_{j\ell})|+|\sin(\omega A_{j\ell})|\big).
$$
The second moment of this product is at most $(1+2/\pi)^L$. Indeed $|\sin x|=2/\pi-(4/\pi)\sum_{l\ge1}\cos(2lx)/(4l^2-1)$, and each cosine has nonnegative expectation for a centered Gaussian. Independence across $\ell$ gives the product. By the triangle inequality in $L^2(M_1)$, the Fejér approximation and Parseval for its remainder,
$$
\mathbb E_{M_1}\left(\sum_S a_{jS}\right)^2\le \widetilde O((1+2/\pi)^L).
$$
On the exceptional margin event one may use $\sum_S a_{jS}\le\sqrt{P_0}$.

The sum of squares of all discarded $a_{jS}$ is bounded by $(\sum_{j,S} a_{jS})^2/(mP_0)$. Parseval and Cauchy–Schwarz now give
$$
\mathbb E_{M_1,t}\varepsilon_t^2
\le \widetilde O\left(\frac{N}{m}\left(\frac{1+2/\pi}{2}\right)^L\right).
$$
Here $L\ge2.935\log_2N-1$, $1-\log_2(1+2/\pi)>.289$ and $.289\cdot 2.935-.54>.30$. This proves (1).

For $k\ge4$ one may avoid the second matrix algorithm entirely by setting $C=1$, $L=J$, and $m=1$. Then $L\ge4.935\log_2 N$, so $.289\cdot4.935-1>.30$. Group products below become ordinary outer products with $N$ outputs each. This variant uses only the matrix multiplication result already cited in Theorem 25.

The Walsh transforms and all errors $\varepsilon_t^2$ cost $\widetilde O(ND)$. To obtain $M_2\widetilde h$, group retained blocks for each $S$ in groups of at most $m$ rows, padding the last one. In total there are at most $2P_0$ groups. In each group multiply the corresponding columns of $M_2$ by the $m\times C$ array of retained suffix values, using the second matrix algorithm. Sum by $S$ and invert the Walsh transform. For the stated choice $N\le C\le 2N$, total cost is $\widetilde O(ND)$, including routing the selected entries by sorting and segmented sums.

## Screening and exact samples

Let $b(t)$ denote the second layer normalized by $q^5$, obtained by applying the same clipped linear function to each row of $M_2h(t)$. Write $\widetilde b(t)$ for the result with $\widetilde h(t)$. Define
$$
z_t=w_0+\langle w,\mathbf 1+b(t)\rangle/\sqrt N,\qquad
\widetilde z_t=w_0+\langle w,\mathbf 1+\widetilde b(t)\rangle/\sqrt N.
$$
In particular $T_2(t)=q^{2p}(\lambda_tq^2-z_t^2)_+$. Put
$$
r_t=(1+\log_2N)^4\left(\sqrt{\varepsilon_t}+N^{-1/2}\right),
\qquad \mathcal C=\{t:|\widetilde z_t|\le r_t\}.
$$
Apart from probability $\nu$, simultaneously for all patterns,
$$
|z_t-\widetilde z_t|\le r_t/2.
\tag{2}
$$

Indeed, $\|h(t)\|\ge c\sqrt N$ simultaneously except on probability $\nu$, by independence of rows and a binomial tail. Conditional on $M_1$, if $\varepsilon_t\le c/2$, the angle between $h(t)$ and $\widetilde h(t)$ is $O(\varepsilon_t)$ and each has norm at least $c\sqrt N/2$. For a Gaussian row of $M_2$, distinct clipped values thus have probability $O(\varepsilon_t+q)$, by the sign disagreement formula and the Gaussian small-ball bound on either unsaturated interval. The same bound with a larger constant holds for $\varepsilon_t>c/2$. By independence of rows and a union bound, $\|b(t)-\widetilde b(t)\|^2\le O(N\varepsilon_t+(\log N)^3)$ for all $t$ off probability $\nu$. The readout difference is Gaussian of conditional variance $\|b(t)-\widetilde b(t)\|^2/N$, proving (2).

It follows that all patterns with $T_2(t)>0$ are in $\mathcal C$, and $|z_s|\le 2r_s$ for every $s\in\mathcal C$. Sample $R$ independent uniform candidates with replacement and return their average $T_2$ multiplied by $|\mathcal C|/D$, or zero when empty. Use the first matrix algorithm for this batch of exact evaluations. Conditional on the model, the conditional variance is at most
$$
\frac{1}{R D^2}\sum_{s,t}\mathbf1_{s\in\mathcal C}\,T_2(t)^2.
$$
The omission bias vanishes on (2) and contributes $\nu$ in mean square otherwise.

To bound the variance average, on the good event each summand is at most
$$
25q^{4p+4}\mathbf1_{\{|z_s|\le 2r_s,\ |z_t|\le \sqrt5q\}}.
$$
The separation proof of Theorem 24 applies simultaneously to all distinct pairs by a union bound, except on probability $\nu$. Given the selectors and matrices on this separation event the pair $(z_s,z_t)$ has density bounded by $O(J^{1/4})$ for $s\ne t$, and the radii are already fixed. The joint probability is therefore $O(J^{1/4}qr_s)$, and for $s=t$ the probability is $O(q)$. By (1), $\mathbb E_{M_1,s}r_s\le\widetilde O(N^{-.075})$. Hence
$$
\mathbb E(\widehat H-H)^2
\le\widetilde O\left(\frac{q^{4p+5}}{R}\left(D^{-1}+N^{-.075}\right)\right)+\nu
\le\widetilde O(N^{-(4p+5)}N^{-k-1}).
$$
The last display is conditional on the selectors. Truncating the final estimate to $[0,2]$ only improves its distance to the target.

## Precision and printing

Couple each printed Gaussian to a real Gaussian as in Theorem 24. The branch tests and active coordinates agree except on probability $\nu$, using the same density estimates for the additional cutoffs on $q$. The lower cutoff ensures inverse powers of $q$ are polynomial. All quantities other than tests, sorting and the previously treated Hermite branch require only fixed-degree arithmetic with polynomial bounds. Partial Walsh transforms have polynomial norm and use only additions and dyadic rescaling. Use dyadic accuracy $2^{-\Omega(b_N)}$ with $b_N=\lceil\log_2(N+1)\rceil^2$, and polynomially bounded integer parts. This gives negligible perturbations, including after square roots by Hölder continuity.

Two discontinuities require care. Select the retained pairs using the actual computed coefficients, with arbitrary tie breaking. The sum of discarded squared norms for the real coefficients then differs from the optimal sum by $\nu$, since every score changes by $\nu$ and there are polynomially many scores. Use this selected support in (1) and (2). It is independent of the real $M_2,G$. Evaluate the preliminary readouts and radii on the printed values. On the same events as above their deviations from the real quantities with this support are $\nu$. The radii are at least $N^{-1/2}$, so the printed candidate list still includes every active term and implies $|z_s|\le 2r_s$ for each listed pattern. No stability of the list itself is needed. Uniform candidate draws may use $O(b_N)$ bits and rounding down after multiplication by the list length, giving total variation $\nu$ over the batch. Sorting networks route all list accesses in $\widetilde O(ND+NR)$ work. Compute all possible $J$ in the sign-pattern branch with masks, a logarithmic number of circuits. The Hermite, partial-window and unsaturated branches transfer as in Theorem 24.

Total cost including printing is $\widetilde O(N^{k+2})$ and $V_N\asymp N^{-(4p+5)}$ by Theorem 24. Taking the prescribed polylogarithmic budget constant large enough, using [[SAMPLING_THEN_ENUMERATION|Theorem 5]] below threshold and enlarging the constant for finitely many widths completes the proof.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]].

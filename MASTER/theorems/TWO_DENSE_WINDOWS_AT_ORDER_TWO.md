# STATEMENT

**Lemma 8.** The architecture $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] is advice-free [[MECHANISTIC_TO_ORDER_K|mechanistic to order two]]. Combined with [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]], this leaves order one for this example in [[IS_ONE_MATRIX_PRODUCT_ENOUGH]].

# PROOF

## Reduction and parameters

Use the reduction to sign patterns in [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]], with $k=2$, $p=5$, and
$$
                R=\lceil N^{2.914}\rceil,\qquad D=2^J.
$$
The reduction, screening argument and precision analysis there allow $k=2$ provided the exact batch fits and the preliminary first-layer approximation has sufficiently small mean squared error. In detail, $2.914<(3+\sqrt 8)/2$, so by [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER]] up to $R$ exact evaluations fit in $\widetilde O(N^4)$, where $\widetilde O$ hides fixed polylogarithmic factors. Use $N^2$ full passes for partial windows or to estimate the unsaturated contribution, the degree-$O(\sqrt J\log N)$ Hermite scheme of Theorem 24 for $D>N^3$, and exact evaluation of the saturated contribution for $D\le R$. The selector cutoffs and the term depending only on the model are unchanged. These steps use the separation estimate for two layers and give squared error $\widetilde O(V_N N^{-3})$ as there.

It remains to estimate the uniform average over the saturated patterns when
$$
 R<D\le N^3,\qquad N^{-12}\le q\le(1+\log_2 N)^2/N .
$$
Write $A$ for the active columns of $M_1$. On those patterns the normalized layers are
$$
 f(s)=\operatorname{clip}_{[0,1]}(s/(q\sqrt N)),\qquad
 h(t)=f(A t),\qquad b(t)=f(M_2 h(t)),\qquad t\in\{\pm1\}^J.
$$
We construct $\widetilde h$ independently of $M_2$ and the readout, with
$$
 \mathbb E_{M_1,\text{coins},t}
               \frac{\|h(t)-\widetilde h(t)\|^2}{N}
                  \le\widetilde O(N^{-.3484})                    \tag{1}
$$
conditional on the selectors. The circuit computes both $\widetilde h$ and $M_2\widetilde h$ at cost $\widetilde O(N^4)$.

## Sampling the first layer

Split the signs into $m=\lceil 2.4\log_2 N\rceil$ prefix bits and $J-m$ suffix bits. Denote their numbers of assignments by $P=2^m$ and $Q=D/P\le N^{.6}$, respectively. Each row will use $L=\lceil N^{1.774}\rceil$ independent samples.

Put $B=(1+\log_2 N)^3$ and extend $f$ from $[-B,B]$ to a $4B$-periodic continuous function, tapering linearly from one to zero on $[B,2B]$ and using zero on $[-2B,-B]$. As in [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]], except on probability $\nu=O_C(N^{-C})$ for every fixed $C$, every margin belongs to $[-B,B]$. Take the Fejér sum of order $2^l-1$ with $l=\lceil 80\log_2 N\rceil$. Its uniform error for the periodic function is at most
$$
        O\big((1+B/(q\sqrt N))\,l\,2^{-l}\big)=O(N^{-60}).
$$
Its coefficients $c_r$ satisfy $|c_r|\le C/(1+|r|)$ by bounded variation. They are explicit integrals of the constant and linear pieces against an exponential, hence evaluable individually with $\operatorname{poly}(1+\log N)$ work to the precision below.

To take one sample in row $j$, choose a frequency $r$ with law $\pi_r$ by taking a uniform band from $0,\ldots,l$. Band zero consists of zero, and band $a>0$ is uniform on the $2^a$ integers with $2^{a-1}\le |r|<2^a$. Thus $|c_r/\pi_r|=O(1+l)$. Put $\omega=\pi r/(2B)$. For each bit $s=\pm1$,
$$
       e^{i\omega A_{j\ell}s}
                =\cos(\omega A_{j\ell})+i s\sin(\omega A_{j\ell}).
$$
The map $(x,y)\mapsto(s\mapsto x+i s y)$ is an isometry from complex Euclidean norm to root mean square on a uniform sign. On the prefix, apply [[PRODUCT_SAMPLING_BY_ROTATION]] to the real unit factors
$(\cos(\omega A_{j\ell}),\sin(\omega A_{j\ell}))$. Use the isometry on its result $Y$ to obtain a random function of the prefix. Multiply by $c_r/\pi_r$ and by the exact exponential on the suffix. Finally take the real part. Each sample has expectation equal to the Fejér sum on this row and expected squared root-mean-square norm at most
$$
                 O((1+l)^2)\,2^{.594m}.
$$
The suffix exponential has unit modulus. Let $\widetilde h_j$ be the sample mean. Independence gives its expected mean squared error from the Fejér sum at most
$$
       \widetilde O(2^{.594m}/L)
               =\widetilde O(N^{.594\cdot2.4-1.774})
               =\widetilde O(N^{-.3484}).
$$
This proves (1) up to an overflow check and the negligible margin exception. On the latter, the Fejér sum remains bounded by one.

## From samples to matrix products

Each sample uses at most $P$ coefficient records and the expected number is at most one. Conditional on the selectors and first matrix these record counts are independent. For a deterministic cap of $2NL$ on the total, the probability of overflow is $\exp(-\Omega(NL/P))=\nu$ by the bounded-variable Chernoff bound, using $NL/P=\Omega(N^{.374})$. Use zero as the preliminary approximation on overflow. This preserves (1).

There are only $\operatorname{poly}(m)$ possible product bases. Each record specifies a basis, a prefix coefficient label in that basis, a row $j$, a frequency and a scalar incorporating the sample weight. It contributes the scalar times the indicated exponential on the suffix. Within a basis, group by prefix label and split each list into panels of at most $\lceil N^{.374}\rceil$ records. The number of panels across all bases is at most
$$
       \operatorname{poly}(m)\,P+O(NL/N^{.374})
                         =\widetilde O(N^{2.4}).
$$
In a panel, multiply the corresponding columns of $M_2$ by the array of the suffix functions of its records, repeated row labels allowed. Use zero padding and [[UNEQUAL_RECTANGULAR_PRODUCTS|the unequal rectangular product lemma]] for each such product. Its outer exponents are $1,.6$ and $.374<.6/1.6=.375$, so its printed size and running cost are $\widetilde O(N^{1.6})$. That lemma gives the strict output-size region of the [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular exponent theorem]] with polylogarithmic overhead. Complex products use the corresponding real products.

Sum panel results by prefix label. For each basis, convert to values on prefix assignments by $m$ layers of two-dimensional maps composed with the isometry above. Sum the contributions of the bases and take real parts. This gives $M_2\widetilde h$. For $\widetilde h$ itself, directly sum the suffix arrays by basis, label and row, followed by the same conversion. Total cost is $\widetilde O(N^4)$, including computation of the true first layer on all patterns for error norms.

All list operations admit the printing convention of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. In particular we generate $NL$ descriptions first. Prefix sums of the counts check overflow and assign consecutive ranges to the records of the surviving descriptions. Sorting and scans associate each record slot to its sample and local offset, so the full $P$ slots per sample never have to be allocated. The local offset specifies a binary assignment on the two-coordinate factors. Each slot needs only polylogarithmic work for its prefix coefficient. Repeat labels, addressed column reads, panel formation and sums can all be handled by sorting at the indicated total sizes.

## Screening

Write $G=(w_0,w)$ and use the normalized readout and term of [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]],
$$
 z_t=w_0+\langle w,\mathbf1+b(t)\rangle/\sqrt N,\qquad
 T_2(t)=q^{2p}(\lambda_t q^2-z_t^2)_+,\quad 2\le\lambda_t\le5 .
$$
Define $\widetilde z_t$ by using $\widetilde h$ instead of $h$ in the second layer and set
$$
 \varepsilon_t=\|h(t)-\widetilde h(t)\|/\sqrt N,\qquad
 r_t=(1+\log_2 N)^4(\sqrt{\varepsilon_t}+N^{-1/2}).
$$
By (1), $\mathbb E r_t\le\widetilde O(N^{-.0871})$ for uniform $t$. List the candidates with $|\widetilde z_t|\le r_t$.

The Gaussian angle and readout argument of [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]] applies conditional on the sampled preliminary approximation. Indeed the second matrix and readout are still fresh independent Gaussians, so outside probability $\nu$, every active term is listed and every listed pattern satisfies $|z_t|\le2r_t$. For a nonempty list, draw $R$ uniform candidates independently with replacement, compute their exact terms by batching, and multiply the average by the fraction of patterns listed. Return zero for an empty list. The same pair-density variance bound gives, conditional on the selectors, squared error at most
$$
 \widetilde O\left(\frac{q^{4p+5}}{R}
                 (D^{-1}+N^{-.0871})\right)+\nu.
$$
Here $D>R$ and $2.914+.0871>3$. Averaging over selectors, restoring the saturation probability and combining the other branches gives $\widetilde O(V_N N^{-3})$ as $V_N\asymp N^{-(4p+5)}$.

## Precision

Couple rounded and real Gaussians as in Theorem 24, and use the bit implementation of [[PRODUCT_SAMPLING_BY_ROTATION]]. All elementary evaluations in the new branch have polynomially bounded magnitudes, including the frequencies, inverse powers of $q$, and coefficients in the product bases. Trigonometric functions of polynomial arguments use ordinary argument reduction with guard bits. The Fourier coefficients can be evaluated by integrating the three linear pieces with the constant mode handled separately. A common polynomial number of bits in $1+\log N$ suffices for error $2^{-\Omega(b)}$ at each elementary and panel calculation. The $m$ transform layers amplify errors by at most a polynomial, since every basis factor and inverse is from a fixed bounded list.

For (1), use the seed and representative choices computed on the rounded first-layer parameters, coupling the draws to their exact probabilities with those choices. The construction works for any choices meeting the bounds with the available slack. The small errors in the input margins and $q$ change the values of $f$ by $\nu$ on the retained selectors, so comparison to the real $h$ still gives (1). This construction uses no readout or second-matrix entries. Overflow and comparison tests may be coupled with the real calculation except for the final candidate tests, where the lower bound $r_t\ge N^{-1/2}$ and the slack in the readout estimate imply both required inclusions without list stability. The same argument for dyadic uniform candidate draws and for the remaining branches as in [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]] applies.

The total size and printing time are $\widetilde O(N^4)$. Use the estimator threshold and small-width convention of [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE]] to obtain the stated order.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]].

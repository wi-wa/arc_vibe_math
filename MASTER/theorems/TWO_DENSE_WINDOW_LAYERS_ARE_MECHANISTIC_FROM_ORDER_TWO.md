# STATEMENT

**Theorem 33.** The architecture $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] is advice-free [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every integer $k\ge2$. At the order-one budget it also has an advice-free estimator satisfying
$$
 a_{N,m}\le \widetilde O(V_N N^{-1.90})
 \qquad(m\ge K N(1+\ln N)^K)
$$
for some fixed $K$.

# PROOF

Order two is [[TWO_DENSE_WINDOWS_AT_ORDER_TWO|Lemma 8]]. It samples the dense product through random rotations ([[PRODUCT_SAMPLING_BY_ROTATION|Lemma 7]]) and evaluates the panels of the second dense layer by unequal rectangular products ([[UNEQUAL_RECTANGULAR_PRODUCTS|Lemma 6]]). Every order $k\ge3$ is [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE|Lemma 9]], which uses the block algorithm of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] and fast rectangular products.

## Order-one budget

Use Lemma 9's reduction with $k=1$, $p=5$, $D=2^J$ and $R=\lceil N^{1.866}\rceil$. By Theorem 25, $1.866<1+\sqrt3/2$ lets us evaluate $R$ arbitrary patterns in $\widetilde O(N^3)$ edges and printing steps. The selector cutoffs, model term, partial windows and unsaturated contribution cost at most $\widetilde O(V_N N^{-2})$ in squared error. Enumerate the saturated patterns when $D\le R$.

For full windows with $D>N^{1.90}$ apply the Hermite estimate of Theorem 24(c) to both layers as in Lemma 9. Truncate at degree $\lceil\sqrt J(1+\log_2 N)^2\rceil$. Pairs without an opposite saturated coordinate have probability $O(D^{-1})$. All other pairs have correlation at most $1-c/\sqrt J$ outside negligible probability by the two-layer separation estimate. Thus the omitted part of the mean has squared norm over the readout, averaged over the matrices, at most $O(q^{4p+5}/D)+\nu$, with $\nu$ negligible. The retained part estimated with $N$ passes has variance $\widetilde O(q^{4p+6}/N)$. Use $\mathbb E q^a=O_a(N^{-a})$ for fixed $a>0$ and $V_N\asymp N^{-(4p+5)}$.

For $R<D\le N^{1.90}$ change the parameters in Lemma 8. Take $u=1.20$, $z=.70$, $x=.66$ and $\ell=u+x-1=.86$. Use $a=\lceil u\log_2 N\rceil$ prefix bits, so $P=2^a$ and $Q=D/P\le N^z$. For each first-layer row take $L=\lceil N^\ell\rceil$ frequency and rotation samples. Lemma 7 and the same overflow cap $2NL$ give
$$
 \mathbb E_{M_1,\mathrm{coins},t}\varepsilon_t^2
 \le\widetilde O(2^{.594a}/L)=\widetilde O(N^{-.1472}),
 \qquad \varepsilon_t=\|h(t)-\widetilde h(t)\|/\sqrt N,
$$
since $NL/P=\Omega(N^x)$ and the retained selectors have $q\ge N^{-11}$. Panels of at most $\lceil N^x\rceil$ records give $\widetilde O(P+NL/N^x)=\widetilde O(N^u)$ products of shape $(1,x,z)$. As $z/(1+z)<x<z$, the [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular exponent theorem]] gives combined exponent
$$
 u+1+z+\frac{((1+z)x-z)^2}{4xz}<2.997.
$$
The fixed rational block construction of Theorem 25 absorbs logarithmic overhead in this slack. The other operations of Lemma 8, including basis changes and computing the actual first layer, cost $\widetilde O(NPQ+NLQ)=\widetilde O(N^3)$.

The preliminary approximation is independent of $M_2$ and the readout given the selectors. Jensen's inequality gives mean screening radius $\widetilde O(N^{-.1472/4})$. Sample $R$ candidates with replacement as in Lemma 9. Its pair-density bound gives conditional squared error
$$
 \widetilde O\!\left(\frac{q^{4p+5}}R(D^{-1}+N^{-.0368})\right)+\nu.
$$
Since $1.866+.0368>1.90$, averaging over selectors and combining the branches proves the bound. The precision and printing arguments of Lemmas 8 and 9 apply unchanged, including sampling at small widths. $\square$

# RELATION TO MOTIVATION

[[MECHANISTIC_TO_ORDER_K|Order $k$]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. $A_{{\rm win},d}$ with $d\ge2$ is the candidate obstruction in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]]: about $\frac2\pi(Nq)|T|\ln N$ of its windows are active, and enumerating them needs a dense product per pattern. For $d=2$ this theorem removes the obstruction from order two on, so $A_{{\rm win},2}$ has starting order $k_A\le2$ in Conjecture 3. Order one for $A_{{\rm win},2}$ and the architectures with $d\ge3$ remain open.

The estimator uses the matrix multiplication exponent through [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent theorem]]. By Theorem 24(b), forward-pass forms with polynomially bounded coefficients on $A_{{\rm win},d}$ need about $N^{k+1}$ passes for order $k$, so on $A_{{\rm win},2}$ estimators separate from forward-pass forms at every order $k\ge2$.

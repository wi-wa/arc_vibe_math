# STATEMENT

**Lemma 28.** This proves a positive case of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] by removing the outside probability hypothesis of [[WITNESS_RESAMPLING]]. It includes observations with arbitrary mixtures of site-specific atoms and continuous parts. The construction first detects rare local outcomes by measuring how shifts affect the probabilities of intervals at different scales. All the tests are implemented by samples in the available budget.

Write \(b=\lceil\log_2(N+1)\rceil^2\), \(\widetilde O\) for bounds allowing fixed powers of \(b\), and \(\nu=O_C(N^{-C})\) for every fixed \(C\).


Use the work and transfer conventions of [[LOCAL_MAXIMA_AND_SELECTORS]] for the case without live square products. Given the model, suppose the stochastic inference reduces to
\[
  T=t_0(X_0)+\sum_{i=1}^N f_i(Z_i),\qquad
  F=\Phi\left(X_0,T,\sum_i g_i(T,Z_i)\right),\qquad 0\le F\le2.       \tag{1}
\]
Here the \(Z_i\) are independent fixed-dimensional Gaussian blocks and \(X_0\) is independent external randomness with efficient individual sampling. The final sum can be a tuple, including additional unparameterised sums. Suppose that each \(g_i(t,z)\) is polynomial in \(t\) on intervals with model-dependent fixed rational breakpoints, using a common half-open convention. The degree, number of breakpoints per site, and tuple lengths can be polynomial in \(b\). The coefficient functions of \(z\) and the \(f_i\) can be arbitrary semialgebraic functions meeting the list and height bounds of [[GAUSSIAN_CHARTS]]. All site data and breakpoints have polynomial-bit descriptions and can be prepared within the \(\widetilde O(N^2)\) preprocessing bound. The ordinary operations and external sampling permit the polynomial-bit accuracy transfer to (1) as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. In particular one uses continuity of the original operations in \(T\) when transferring errors across the fixed breakpoints.

Then the architecture admits advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for all integers \(k\ge1\).

For example, \(T\) can use the activated values of several saturated tests with different model-dependent levels at every site, together with arbitrary other polynomial and maximum operations on the same local normal block. A second group of sums can use
\[
             g_i(t,z)=a_i(z)(t-b_i)_++c_i(z)(d_i-t)_+^2
\]
and other piecewise polynomials with model thresholds. The coefficients \(a_i,c_i\) can use those same normal coordinates. The scalar \(T\) can itself be discrete after negligible approximation.

We give the finite construction first. All estimates are conditional on the model. A single ideal sample suffices for accuracy transfer from the finite product law to the original inference.

# PROOF

## Finite product law and interval tree

Let \(L\in[N^{k+1},2N^{k+1})\) be a power of two. Use a common modulus \(Q\) from [[EXACT_FINITE_BOX_BANKS]] allowing all lengths up to \(16L\). A bank refers to independent affine seeds per site and uniform component, giving exactly pairwise independent columns on the grid \(\{0,\ldots,Q-1\}/Q\).

At site \(i\), use a label \(a\) among \(\operatorname{poly}(b)\) possibilities, supplied by an interval of one grid uniform. Conditional on the label, an independent fixed-dimensional grid uniform \(U_i\) gives the observation \(f_{ia}(U_i)\) and all the local coefficients as polynomials. Label probabilities \(p_{ia}\) are integer multiples of \(1/Q\). Ignore labels of zero probability. This form follows from [[GAUSSIAN_CHARTS]] by taking the label to be its box, rounding cumulative box volumes to grid points and substituting an affine map from a new unit cube into that box. The new polynomials are dyadic. The grid approximation couples to the continuous chart with negligible error as in [[EXACT_FINITE_BOX_BANKS]]. Denote this first finite product law by \(\pi\). All finite observation values have a known common denominator \(2^{C_0}Q^{D_0}\) with polynomial-bit length.

Partition a dyadic interval containing all possible finite \(T\) by repeated bisection. At a node \(v\) with interval \(I_v\), let \(S_v\) consist of sites with an interior breakpoint there. Include all sites at the root. Stop at empty sets. If there is exactly one distinct interior breakpoint split at that point, making both children leaves. Thus every nonempty non-root node is a dyadic interval of a width \(r\) from a list \(\mathcal R\) of length \(\operatorname{poly}(b)\). This uses the polynomial-bit separation bound on distinct rational breakpoints. The initial range and the least width in \(\mathcal R\) can be fixed with logarithms of absolute value \(\operatorname{poly}(b)\) before choosing \(Q\). Indeed use the coefficient size bounds on the entire chart cubes and a fixed external truncation. Take \(Q\) so large that rounding any site cube coordinate to its grid changes \(f_{ia}\) by at most \(2^{-4b}\min\mathcal R\), using the coefficient derivative bounds. An empty width list needs no replacement procedure. The depth and all arithmetic bit lengths are polynomial in \(b\). Sorting the breakpoint records by interval at each depth constructs the tree within \(\widetilde O(N)\). At each depth
\[
                    \sum_v |S_v|=\widetilde O(N).                       \tag{2}
\]

## Shift measurements

We give a way to control translated probabilities even when the support of a sum has more than polynomially many separated pieces. Write \(\tau=1/N\). For a finite law \(P\) on the line and \(r>0\), put
\[
 V(s)=P((s-r,s]),\qquad
 H_{P,r}(s)=(\sqrt{V(s)}-\sqrt{\tau})_+,\qquad
 d_{P,r}(h)=\|H_{P,r}(\cdot-h)-H_{P,r}\|_{L^2(ds/r)} .
\]
The profile \(H_{P,r}\) has norm at most one. The shift distance satisfies the triangle inequality under addition. For \(P_h\) the translate of \(P\) by \(h\), one has
\[
 d_{P,r}(h)^2
 \le \int(\sqrt{V(s-h)}-\sqrt{V(s)})^2\,ds/r
 \le \sum_x(\sqrt{P_h(x)}-\sqrt{P(x)})^2.                           \tag{3}
\]
The second inequality is contraction of squared Hellinger distance after adding an independent uniform on \([0,r)\). It follows by applying Cauchy to the two square-root mass lists in each sliding interval and integrating. Also
\[
              d_{P,r}(h)^2\le 2\min(1,|h|/r),                       \tag{4}
\]
by bounding the first integrand by \(|V(s-h)-V(s)|\) and integrating the difference of the interval indicators for each atom.

Take \(\delta=1/32\). If \(d_{P,r}(h)\le\delta\), then \(P_h\) splits into three subprobabilities \(G,B,D\) with the properties below.

* \(G\) couples within distance \(r\) to a subprobability of \(P\) of the same mass.
* \(B\) has mass at most \(1/2\).
* \(D\) assigns at most \(C\tau\) to any interval of length \(r\), for an absolute \(C\).

To see this, work first with the two distributions after adding the independent uniform, with densities \(V/r\) and \(W/r\) for \(W=V(\cdot-h)\). Write \(\widetilde V=(\sqrt V-\sqrt\tau)_+^2\) and similarly for \(W\). Couple their common part \(\min(\widetilde V,\widetilde W)/r\) at the same position. This projects to the claimed coupling of \(G\) by recovering each original summand conditionally on that position. The surplus \((\widetilde W-\min(\widetilde V,\widetilde W))/r\) has mass at most \(2\delta\) by Cauchy. The rest \((W-\widetilde W)/r\) on \(W>256\tau\) has mass at most \(1/8\) since \(W-\widetilde W\le 2\sqrt{W\tau}\). These two surpluses project to \(B\). Elsewhere the remaining density is bounded by \(256\tau/r\). The projected measure \(D\) of any length-\(r\) interval is bounded by this density integrated over that interval enlarged on one side by \(r\).

Consequently if \(Y_j\sim P_j\) are independent for \(1\le j\le m\), \(d_{P_j,r}(h)\le\delta\) for all \(j\), and \(Z\) is independent of them, then for every interval \(I\) of length \(r\)
\[
 \Pr\left(Z+\sum_jY_j+h\in I\right)
 \le m\Pr\left(Z+\sum_jY_j\in I^+\right)+Cm\tau+2^{-m},              \tag{5}
\]
where \(I^+\) enlarges \(I\) by \(r\) on each side, with endpoints included. Apply the three-part decomposition independently to each \(Y_j+h\). If any index has type \(G\), allocate the entire shift \(h\) to that index and use its coupling, upper bounding the other summands by their full laws. Sum these bounds over the indices. A type \(D\) index gives the second bound by the same allocation. The probability that all have type \(B\) is at most \(2^{-m}\).

## A sparse list of exceptional local labels

Randomly partition the \(N\) sites into \(m_0\) blocks with independent uniform assignments, where \(m_0\) is a power of two in \([2b,4b)\). Write \(p(i)\) for the block of \(i\). Under \(\pi\) let \(P_j\) be the law of the sum of the \(f_i\) in block \(j\). Use the distance
\[
                d_i(h)^2=\sum_{j\ne p(i)}\sum_{r\in\mathcal R}d_{P_j,r}(h)^2 .
\]
It is the norm of the shift difference of a vector of profiles in a direct sum of Hilbert spaces. Denote by \(A_i,A_i'\) independent copies of the scalar observation \(f_i\) under \(\pi\). We claim
\[
       \mathbb E_{\rm partition}\sum_i\mathbb E\, d_i(A_i-A_i')^2
                         \le \operatorname{poly}(b).                  \tag{6}
\]
For a site outside block \(j\), (3) and the triangle inequality bound the expectation for each \(r\) by four times the mutual information
\[
                      I(A_i\mathbin{;}A_i+Y_j),\qquad Y_j\sim P_j .
\]
Indeed compare each of the two translated laws with the mixture over \(A_i\), and use squared Hellinger distance at most relative entropy, which follows from \(-\log t\ge 1-t\) applied to the square-root likelihood ratio. Conditional on all other assignments, moving \(i\) into block \(j\) gives exactly this mutual information with the new block total. Its probability of being outside relative to inside is \(m_0-1\). For each fixed assignment the sum over sites inside a block of their mutual informations with the total is at most the entropy of that total, by independence and subadditivity of conditional entropy. Each total has entropy \(\operatorname{poly}(b)\) by the common denominator and bit bounds. Sum over blocks and widths to obtain (6).

Here is why whole polynomial labels can be tested. For two labels \(a,a'\) of one site let
\[
       e_{iaa'}=\mathbb E d_i(f_{ia}(U)-f_{ia'}(U'))^2
\]
for independent grid points. Then
\[
 \sup_{u,u'\ {\rm grid}} d_i(f_{ia}(u)-f_{ia'}(u'))^2
                      \le \operatorname{poly}(b)e_{iaa'}+\nu .       \tag{7}
\]
First take continuous uniform arguments. A real polynomial \(p\) of degree \(D\) on a fixed-dimensional unit cube has interval image of length \(w\). If \(w>0\), its law dominates at least \(1/\operatorname{poly}(D+1)\) times the uniform law on a subinterval \(J\) of length at least \(w/C\), for a dimension constant \(C\). Indeed, join a point of minimum to one of maximum by coordinate edges. One edge has value difference at least \(w/d\) in dimension \(d\). Markov's polynomial derivative inequality applied after subtracting the minimum bounds all partial derivatives by \(2(D+1)^2w\). On a set of the remaining coordinates of volume at least \(1/\operatorname{poly}(D+1)\) near that edge, the parallel line images therefore contain a common subinterval of length at least \(w/(2d)\). The derivative upper bound on each such line gives the density lower bound there, for example by the one-dimensional Lipschitz image measure bound applied to the preimage of each measurable set.

For any translation distance \(d_i\), the squared distance for shifts of absolute value at most \(|J|/2\) is bounded by a constant times the mean squared distance of two independent uniform points of \(J\). In fact average the triangle inequality through a third point in \(J\), and translate the first point through the overlap of \(J\) with its shift, of length at least \(|J|/2\). Larger shifts up to \(w\) are sums of boundedly many such shifts. Thus the squared diameter in this distance of the polynomial image is bounded by \(\operatorname{poly}(D+1)\) times the mean squared distance of independent polynomial values. When \(w=0\) that diameter vanishes. For two different labels, triangle through a point drawn from the other label bounds each within-label mean by four times the cross-label mean. Another triangle bound gives (7) in the continuous case. By (4) and our choice of grid the finite and continuous means differ by \(\nu\), while the grid image lies in the continuous image. This proves (7).

In the next section we show how to compute nonnegative bounds \(D_{iaa'}\) in \(\widetilde O(N^2)\) work and printing, except on overflow or negligible failure, with
\[
  \sup_{u,u'\ {\rm grid}}d_i(f_{ia}(u)-f_{ia'}(u'))^2
            \le D_{iaa'}\le \operatorname{poly}(b)(e_{iaa'}+1/N).    \tag{8}
\]
Choose a reference label \(a_i^*\) minimising \(\sum_a p_{ia}D_{iaa_i^*}\), and let \(\xi_i=f_{ia_i^*}(0)\), \(d_{ia}^*=D_{iaa_i^*}\). Averaging over a possible reference with probabilities \(p_{ia'}\), (6) and (8) show that a deterministic polynomial-in-\(b\) cap on
\[
                            \sum_{i,a} p_{ia}d_{ia}^*                 \tag{9}
\]
can be chosen so that exceeding it has probability at most \(1/16\) outside the other failure events. Signal overflow if this cap fails.

Set \(\eta=b^{-6}\). Mark as exceptional all labels with \(d_{ia}^*>\eta\). The sum of exceptional probabilities \(\varepsilon_i\) over the sites is polynomial in \(b\) by (9). If \(\varepsilon_i>1/8\), mark the entire site exceptional and put \(\varepsilon_i=1\). This preserves that sum bound.

The eventual finite product law \(\pi'\) is as follows. Independently flag each site with probability \(\varepsilon_i\). At a flagged site sample its original label conditionally on being exceptional and keep the draw explicitly. At an unflagged site sample the ordinary label conditionally on being ordinary, rounding its conditional cumulative probabilities to the \(1/Q\) grid. Use the independent grid polynomial arguments in both cases. The law \(\pi'\) differs from \(\pi\) by total variation \(\nu\), uniformly over all such lists. The unflagged-site law is now exactly available to a bank. Let \(s_i\) be the expectation of \(d_{ia}^*\) under this rounded ordinary label law. Then \(s_i\le\eta\) and \(\sum s_i=\operatorname{poly}(b)\) by (9) and the lower bound on ordinary probability.

In each block split the sites which are not always exceptional into a polynomial number of colours, with
\[
                         \sum_{i\ {\rm in\ colour}} s_i\le2\eta .
\]
For example assign colours by the integer part of the preceding cumulative mass divided by \(\eta\), using separate colours per block. A colour is thus contained in a single block. Any subset of it satisfies the same mass bound.

## Computing the measurements

We give details to make the test (8) effective for laws of large support. Use a polynomial number of independent banks of length at least \(N^2\) and at most \(2L\) for the first law \(\pi\) to estimate the probability of any interval of each block sum and of the whole \(T\). Block sums can be computed separately in \(\widetilde O(N^2)\) total by [[EXACT_FINITE_BOX_BANKS]], and external draws are taken independently per column. For a given interval, each bank frequency has mean \(v\), variance at most \(v/N^2\). A median gives estimates satisfying
\[
              |\widehat v-v|\le 3\sqrt v/N,\qquad
              |\sqrt{\widehat v}-\sqrt v|\le 3/N                    \tag{10}
\]
simultaneously with failure probability \(\nu\). Indeed the first bound fails for one bank with probability at most \(1/9\) by Chebyshev, or never for zero mass. The second follows by dividing by \(\sqrt v\) if positive. There are only \(2^{\operatorname{poly}(b)}\) possible intervals as far as the finite supports are concerned, so polynomially many independent repetitions suffice by a binomial tail bound. Store sorted totals for binary searches.

For a proposed shift \(h\) from a difference of two grid observations and a pair \(P=P_j,r\in\mathcal R\), use \(V,W\) of the measurement proof. Sample \(s\) from density \((V+W)/(2r)\), by a fair choice of shift zero or \(h\), a sample from \(P\) and an independent uniform on \([0,r)\). All relevant values are rational on a common lattice, refining the observation denominator to accommodate the dyadic widths. All functions evaluated are constant on the interiors of its cells. Thus it suffices to sample the cell of the last uniform exactly and evaluate at its midpoint. Put
\[
 Z(s)=\frac{((\sqrt V-\sqrt\tau)_+-(\sqrt W-\sqrt\tau)_+)^2}{V+W}
\]
with zero at vanishing denominator. This lies in \([0,1]\) and \(2\mathbb E Z=d_{P,r}(h)^2\). Use the estimates (10) in \(Z\). The square root of the resulting ratio differs by at most \(C/\sqrt N\) from \(\sqrt Z\). Indeed when \(V+W<\tau/2\) both numerators are zero for large \(N\). Otherwise the vector \((\sqrt V,\sqrt W)\) has norm at least \(1/\sqrt{2N}\), its perturbation has norm at most \(6/N\), and both the absolute numerator before squaring and the denominator before squaring are Lipschitz in that vector. These computations may use polynomial-bit approximations to square roots with an additional error at most \(1/N^2\), returning zero on very small estimated denominator. Thus each of the true and computed ratios is at most twice the other plus \(C'/N\).

Take \(N\) independent such samples. For bounded independent \(Z\in[0,1]\) their average lies between \(\mathbb EZ/2-O(b/N)\) and \(2\mathbb EZ+O(b/N)\) except with probability \(\nu\). This follows by the exponential moment bound \(\mathbb E e^{tZ}\le1+(e^t-1)\mathbb EZ\) at fixed positive and negative \(t\). The computed averages therefore estimate each squared distance in both directions to a constant factor and additive \(O(b/N)\). Use a common independent array of \(N\) samples of each \(P_j\) for all the requested shifts, with shifts chosen before this array. These arrays cost only \(\widetilde O(N^2)\) by direct independent site sampling. Reuse across queries is valid by a union bound.

For each pair of labels take a sufficiently large polynomial-in-\(b\) number of independent grid pairs, before the distance measurements above. For the true \(d_i^2\) their empirical mean lies between \(e_{iaa'}/2-\nu\) and \(2e_{iaa'}+\nu\) except with probability \(\nu\). This follows from (7) by scaling the same exponential bound, since the ratio of the supremum to the mean is polynomial when the mean exceeds the negligible additive tolerance there. For smaller mean (7) itself suffices. Sum the computed squared distances over blocks and widths and average these pair estimates. Multiplying the result plus \(C\operatorname{poly}(b)/N\) by a sufficiently large fixed polynomial in \(b\) gives (8). Use dyadic upward approximations of polynomial bit length throughout for the reported bounds. There are \(\widetilde O(N)\) requested shifts and \(\widetilde O(N^2)\) searches. The accuracy estimates hold on the ideal histories before overflow tests. The test procedures and the cap (9) are uniformly printable using sorting and scans.

## Typical shifts of an ordinary group

Let \(S\) be any subset of a colour in block \(p\), and let \(u,u'\) be independent vectors on \(S\) from the ordinary bank law. Write
\[
              h=\sum_{i\in S}(f_i(u_i)-f_i(u_i')) .
\]
For \(i\in S\) the distance \(d_i\) uses the same vector of profiles, denoted \(\mathcal H\). Its shift by the ordinary aggregate is a random vector \(R\) in the direct sum of the Hilbert spaces above. The quantity
\[
                    D=\|R-R'\|=d_i(h)
\]
satisfies \(\mathbb E D^2\le4\sum_{i\in S}s_i\). Indeed twice the Hilbert variance of \(R\) is \(\mathbb E D^2\). The sum over coordinates of expected squared changes under independent replacement bounds twice the variance by the conditional expectation martingale, since each increment variance is at most half the corresponding expected squared change by Jensen. A replacement at \(i\) changes \(R\) by norm at most \(\sqrt{d_{ia}^*}+\sqrt{d_{ia'}^*}\) by translation invariance and (8), going through \(\xi_i\). This gives the estimate.

Also
\[
                              \Pr(D>\delta)=\nu.                     \tag{11}
\]
For details expose the independent arguments of \(D\) one at a time. Each scalar conditional-mean increment has absolute value at most \(2\sqrt\eta\) since both labels are ordinary. Its conditional variance is at most \(2s_i\) by comparing two independent replacements as above, with each site used twice. The total of these variance bounds is at most \(8\eta\). For \(t=1/(2\sqrt\eta)\), each increment \(B\) obeys \(\mathbb E[e^{tB}\mid\text{past}]\le\exp(2t^2\mathbb E[B^2\mid\text{past}])\), by Taylor on \([-1,1]\). Multiplication and Markov's inequality give (11) since \(\mathbb ED=O(\sqrt\eta)\) and \(1/\sqrt\eta=b^3\).

For all but \(\nu\) of the ordinary vectors \(u\), the probability over an independent \(u'\) that \(D>\delta\) is at most \(\nu\), by taking square roots of the bound in (11). For such a typical \(u\), a node interval \(I_v\) of width \(r\), and any additional restrictions on the outside flag pattern, the outside probability satisfies
\[
 \Pr_{\pi'}\left(
     \text{all sites in }S\text{ ordinary},\
     T_{\overline S}+\sum_{i\in S}f_i(u_i)\in I_v,\
     \text{outside restrictions}\right)
       \le C_1m_0\big(\Pr_\pi(T\in I_v^+)+\tau\big)+\nu.               \tag{12}
\]
Here \(T_{\overline S}\) includes \(t_0(X_0)\) and all the terms outside \(S\), and the flag variables of \(S\) are drawn separately from \(u\). Drop the extra restrictions for an upper bound. Replace the law outside \(S\) by \(\pi\), at cost \(\nu\). For typical \(u'\) relative to \(u\), apply (5) to the \(m_0-1\) other blocks, taking all of block \(p\) outside \(S\), the external term and the \(u'\) sum as offset. Average in \(u'\), including the small failure probability. Multiplication by the probability of ordinary flags on \(S\) converts the enlarged-interval probability to a subprobability of the original product law up to \(\nu\) from the ordinary-label rounding. This proves (12). In particular this comparison requires no lower bound on the probability of an entirely ordinary group.

From (10) compute upper bounds \(p_v\le1\) for the right side of (12), clipping at one, for example a sufficiently large constant times \(m_0(\widehat{\Pr}(T\in I_v^+)+1/N)\) before clipping. They satisfy
\[
                                \sum_v p_v=\operatorname{poly}(b).   \tag{13}
\]
Indeed enlarged dyadic intervals at any fixed depth have bounded overlap, and (2) bounds the number of retained nodes. The additive \(1/N\) absorbs all measurement errors and negligible terms. A deterministic cap of the order shown may be applied to (13).

## Grouping with flagged sites

The flags are independent Bernoulli variables of total mean \(\operatorname{poly}(b)\). Draw them explicitly as a sparse list in each root column, with independent seeds per column. The tree occupancy method of [[REUSING_CATEGORY_COUNTS]] costs \(\widetilde O(N)\) preparation and \(\operatorname{poly}(b)\) per column outside a negligible exception. The argument there applies with minimum positive probability \(1/Q\), by increasing the polynomial bit precision of the tree products. Use a deterministic polynomial-in-\(b\) cap \(H_0\) on the total number of flags, with probability \(\nu\) of excess by the exponential bound for independent indicators. Draw the flagged values individually from the indicated exceptional conditional laws.

Prepare \(b\) independent random assignments of the sites to buckets, each uniform on a power of two at least \(4H_0^2\) and less than \(8H_0^2\), with independent assignments per site. Select for each column the first assignment that puts all its flags in distinct buckets. For any list of size at most \(H_0\), one assignment fails with probability at most \(1/8\) by the pair collision bound. A column with too many flags or no successful assignment is called invalid. Averaged over these assignments its probability of invalidity is \(\nu\).

Condition now on the assignments. A selected assignment depends only on the flags, which will be held fixed through the entire path of a column. For each assignment, split each \(S_v\) by colour and bucket, omitting the always-flagged sites. A resulting nonempty nominal set is denoted \(S\), of size \(n\). Under the selected assignment at most one site of this set is flagged. At a given non-root node visit all its nominal sets for the selected assignment in fixed colour and bucket order, before choosing a child. Each visit will replace only the unflagged coordinates in the set, and will keep \(T\) within \(I_v\). Leaf nodes require no visits. Let \(D_*\ge2\) be a deterministic polynomial-in-\(b\) upper bound on the number of visit rounds on any path, padding levels and colour and bucket orders as necessary. Across nodes and assignments
\[
                         \sum_S n=\widetilde O(N)                     \tag{14}
\]
by (2). In any one round the contexts of possible visits, including assignment, current node and flag choice, are disjoint events in the state space. The root is used for initial samples only.

For each nominal set \(S\) at \(v\) use the following independent bank, whose sites all have their ordinary law. Divide its columns into consecutive slices. A slice indexed by \(0\) handles no flag in \(S\), and a slice indexed by \(i\in S\) handles the single flag \(i\), called a hole. Give the slices lengths rounded up to powers of two from
\[
    M_0\ge\max(2,Nn,Lp_v),\qquad M_i\ge\max(2,L\varepsilon_i).         \tag{15}
\]
Throughout use the smallest power meeting the bound. It is convenient to ensure \(\sum_{i\in S}\varepsilon_i\le1/2\) by additionally splitting colours using cumulative exceptional probability in bands of width \(1/4\). This uses polynomially many colours by the sum bound and \(\varepsilon_i\le1/8\). Then the pooled bank, padded to a power of two, has length at most \(16L\) for large \(N\). A slice for an impossible flag can be omitted. Subtract the ordinary contribution of \(i\) from the totals of its slice, evaluating that single site from the bank seeds at each of those indices. Within each applicable slice the remaining coordinates have their required product law. All distinct columns of the pooled bank are pairwise independent, including across slices. Use separate independent pooled banks at different nominal sets. The sum of their padded lengths is \(\widetilde O(L)\) by (13), (14), the total exceptional probability bound and polynomially many assignment and depth choices. In particular the basic sum evaluation costs \(\widetilde O(L)\), since the pooled length is at least \(n^2\).

Prepare a root bank of \(L\) columns on all nominal sites with their ordinary law, independently of the other banks, flags, flagged values and external draws. Together these give pairwise independent root states of law \(\pi'\). The flagged values replace the corresponding ordinary ones in (1). For the root and all non-root banks store totals of \(f\) and the two child records of [[WITNESS_RESAMPLING]]. In detail, for each child store the total of \(f\) on the sites still active in that child and the polynomial coefficients of \(g\) summed over sites leaving the active set. For the root prepare these records separately per assignment, colour and bucket, which costs only a polynomial factor in \(b\). Remove the ordinary contribution at each flag in root records when using them, and similarly subtract the single hole in each non-root slice. The flagged contributions themselves can always be evaluated directly. For all other sites, the records supply the incoming total of each active set and allow summands leaving it to be accumulated as outside polynomials valid throughout the new interval. Hence the total outside any visit, and all final sums at a leaf, are available from the records. An active nominal set can also be stored explicitly as a list of its ordinary values when requested below. Such a list supplies the same child records by direct additions.

## A signed replacement that preserves the incoming law

At a visit with specified slice, write \(x=(z,u)\), with \(u\) the ordinary draws in \(S\) other than the possible hole. All flags, flagged values and outside variables belong to \(z\). One may regard the latent ordinary draws as present independently even at flagged sites. The event \(A\) of that visit specifies validity, selected assignment, flag choice in \(S\), and \(T\in I_v\). Earlier interval choices are implied by the last condition. All restrictions apart from \(T\in I_v\) are on \(z\) alone. Denote the product law by \(\pi'=\rho(dz)\lambda(du)\), the length of the selected slice by \(M\), and put
\[
               \alpha(z)=\int 1_A(z,u)d\lambda(u),\qquad a=M\alpha(z).
\]
If \(u\) is empty we may omit the visit.

Generate a polynomial number of additional independent copies of each pooled bank as pilots. As in [[WITNESS_RESAMPLING]], use the median \(h\) of pilot hit counts in the relevant slice at the given outside total, and put
\[
               H=h+6\lceil\sqrt{h+1}\rceil+30 .
\]
Except with probability \(\nu\), simultaneously on all possible visits and outside totals,
\[
                          a+1\le H\le a+C\sqrt{a+1}.                \tag{16}
\]
This follows from the variance bound \(a\) on each count, the median bound and the polynomial-bit support size. A hit is tested by the sorted inside sum in \(I_v\) minus the outside total. Keep these pilots fixed and good in what follows.

Take an independent baseline \(c=F(X')\) at \(X'\sim\pi'\) and set \(Y=F-c\). A valid root column starts with signed weight \(w=1\). Throughout, a live state has \(|w|\ge1\). At each visit take the following steps.

* If \(H\le D_*^3\), keep the old state and weight and materialise the active ordinary entries from their supplying bank, unless already explicit.
* Otherwise read the main slice count \(K\) of compatible columns and put \(q=D_*/H\). With probability \(q\) keep the old state and replace its weight by \(w(1-K/H)/q\). Materialise the old entries in this case. With the remaining probability choose one uniform compatible column in the slice and replace \(u\) by it, with weight \(wK/(H(1-q))\). If \(K=0\) in this latter case the path stops with zero.
* If the new weight \(w'\) has \(|w'|<1\), retain the path with probability \(|w'|\) and weight \(\operatorname{sign}(w')\), otherwise stop with zero. A zero weight always stops.

Use independent path coins. After the visits at a node, enter the child containing the current \(T\). At a leaf return \(wY(x)\). Invalid root columns return zero. Average the path values, add \(c\), clip and round. The only possible need for a remote bank entry in a descendant is covered by materialisation when no new bank index was accepted. A new accepted index for each active set supplies the records for both its children. This holds because the selected assignment and all flags remain fixed.

Here are the moment estimates. When exponential or second moment estimates use \(\pi'\), the restrictions to visit events are unnormalised. For a visit at which replacement is attempted, the conditional expectation of the signed weighted next test function \(g\), over the coins with bank fixed, is
\[
 w\left[g(z,u)+\frac1H\sum_{j=1}^M1_A(z,u_j)
                         \big(g(z,u_j)-g(z,u)\big)\right].           \tag{17}
\]
For skipped visits it is \(wg(z,u)\). Averaging (17) over the fresh bank preserves the measure \(1_A\pi'\), by integrating over the old \(u\) and using that \(H\) depends on the outside only. The skip rule also depends only on the outside within \(A\). Consequently the incoming expected signed weighted measure at every visit is exactly \(1_A\pi'\). This holds by induction over visits and splitting by the next context, even when the variables being replaced at successive visits are disjoint. The expected path value is \(\int 1_{\rm valid}Y\,d\pi'\).

For moment bounds use that \(\mathbb E K=a\), \(\operatorname{Var}K\le a\) by pairwise independence. On the attempted region,
\[
   \mathbb E|1-K/H|\le C/\sqrt H,\qquad
   \mathbb E(1-K/H)^2\le C/H,\qquad q\le D_*^{-2}.                     \tag{18}
\]
The first absolute weighted incoming measure is bounded by \(C_2 1_A\pi'\) at each visit. Indeed the expected old-state multiplier in absolute value is at most \(C/\sqrt H\) and the integrated multiplier for the replacement is \(a/H\le1\), by the calculation of (17) on its replacement term. The final retention preserves first absolute moments. Thus each round costs at most a factor \(1+C/D_*\), on skipped and attempted regions combined.

The squared weighted incoming measure is at most \(C_3(D_*+1)1_A\pi'\). For the old state the expected squared multiplier before retention is at most \(C/(Hq)=C/D_*\). For the replacement integrated over the old inside state, the squared multiplier of the restricted product measure is
\[
                       \frac{a(1+(M-1)\alpha)}{H^2(1-q)}
                              \le \frac1{1-q} .
\]
Indeed the test function on the chosen index is multiplied by \(K^2\), producing \(K\) times its sum over hits, and pairwise independence gives the displayed formula. Retention raises the squared measure by at most the first absolute weighted measure. Each round thus multiplies a square bound by at most \(1+C/D_*\) and adds a constant. This proves the stated bound. The same proof starts with \(1_A\pi'\) immediately after any visit and weight one for the remaining rounds. All future states then remain within \(A\), because the flags do not change and intervals are nested. In particular
\[
   \mathbb E[\text{path value}^2]\le C_3(D_*+1)\int Y^2\,d\pi',        \tag{19}
\]
with the corresponding restricted version for a continuation started in \(A\).

We will also need a bound uniform in a single initial state. For a fixed state and \(|w|\ge1\), the expected new squared weight before retention is at most \((1+C/D_*)w^2\) by (18) and \(\mathbb E K^2\le a^2+a\). The retention increase on the old branch is at most \(q\). On the replacement branch it is at most \(\mathbb E|1-K/H|\), since for \(r'=|w|K/(H(1-q))<1\) we have \(r'(1-r')\le1-K/H\). Thus even after retention the conditional expectation is at most \((1+C'/D_*)w^2\). Iteration from unit weight gives an absolute constant upper bound on the expected squared continuation value from every fixed state, since \(|Y|\le2\). This estimate will handle the exceptional inputs of (12).

## Total cost of materialisation

The probability of requesting materialisation at a visit is at most \(D_*^3/H\) given the incoming state. Since \(|w|\ge1\) on live paths, the first absolute measure bound and (16) bound the expected number of entries from a slice per root column by
\[
         C_2D_*^3 n
           \int_{\rm applicable}\frac{\alpha(z)}{H(z)}\,d\rho(z)
           \le \frac{C_2D_*^3 n}{M}\Pr_\rho(\text{applicable flags}).
\]
For a no-hole slice this is bounded by \(C_2D_*^3/N\). For hole \(i\) it is bounded by \(C_2D_*^3 n/L\) by the factor \(\varepsilon_i\) and (15). Summing uses (14) for the no-hole slices and \(\sum_S n^2=\widetilde O(N^2)\) for the holes. Thus the expected materialisation cost per root column is \(\operatorname{poly}(b)\). Handling explicit states through all remaining rounds adds only a polynomial-in-\(b\) factor.

## Variance of the shared-bank estimator

Condition on all main visit banks. The root paths are pairwise independent given the model, preprocessing, pilots, assignments and \(c\), since their remaining randomness consists of pairwise independent root samples and separate per-path coins. The average conditional variance in the mean of \(L\) columns is at most (19) divided by \(L\).

For variance of the conditional mean, reveal the main visit banks in reverse round order. For a given visit let \(B_+(x)\) be the expected continuation value from \(x\) immediately after it with weight one, conditional on later banks. This is fixed on exposure of the current bank. All operations on weights preserve linearity of expected values by (17). The unexposed earlier rounds give the exact incoming expected signed measure \(1_A\pi'\). Consequently the increment in the martingale of conditional means from a pooled bank is a sum over its slices of the expressions
\[
    \sum_{j=1}^M\int
       \frac{\alpha(z)}{H(z)}
       1_{\{H>D_*^3\}}1_A(z,u_j)
       \big(B_+(z,u_j)-G(z)\big)\,d\rho(z),                          \tag{20}
\]
centred by their pre-exposure expectations. Here \(G(z)=\mathbb E[B_+(z,u)\mid z,A]\) under \(\lambda\), with value zero if \(\alpha=0\). Formula (20) follows by integrating (17) against the incoming measure. Skipped visits contribute no increment. Different slices use disjoint pairwise independent columns of the pooled bank. Thus their conditional variances add.

Put \(\beta(u)=\int 1_A(z,u)\,d\rho(z)\). Cauchy in the outside variable, using \(\alpha/H\le1/M\), bounds the conditional variance per slice by
\[
                  \frac1M\int 1_A(z,u)\beta(u)
                               (B_+(z,u)-G(z))^2\,d\pi'.             \tag{21}
\]
For a hole \(i\), \(\beta(u)\le\varepsilon_i\) for all \(u\) by the flag restriction. For no hole, (12) gives \(\beta(u)\le p_v\) except on \(\lambda\)-mass \(\nu\). On that exception use \(\beta\le1\) and the uniform continuation second moment bound, also for \(G\) by Jensen, after averaging later banks. This part costs \(\nu\). In all remaining cases \(\beta/M\le1/L\) by (15). By Jensen and the continuation version of (19), the expectation of (21) is therefore at most
\[
                        \frac{C(D_*+1)}L\int 1_A Y^2\,d\pi'+\nu .
\]
Summing disjoint visit contexts in each round and then the orthogonal increments across all banks shows that the variance of the conditional mean is bounded by \(\operatorname{poly}(b)\int Y^2\,d\pi'/L+\nu\).

This proves the same bound for the full estimator before clipping, centred at \(c+\int 1_{\rm valid}Y\,d\pi'\). Its displacement from \(\int F\,d\pi'\) is at most \(2\Pr_{\pi'}(\text{invalid})\), whose squared expectation over assignments is negligible. Averaging in \(c\) uses \(\mathbb E_c\int Y^2\,d\pi'=2\operatorname{Var}_{\pi'}(F)\). The finite-law change from \(\pi\) to \(\pi'\) costs \(\nu\). Thus outside failed precomputations and pilots the mean squared error averaged over the random assignments is
\[
                           \widetilde O(\operatorname{Var}_\pi(F)/L)+\nu .
\]

## Printing, overflow and transfer

All polynomial-in-\(b\) capacities in the proof can be fixed in advance. All probabilities used for the finite banks, flags and conditional exceptional labels are rational with polynomial-bit descriptions. The sparse occupancy tree products for flags may be rounded at a sufficiently fine dyadic precision, as above. All other rational choices use rejection from a binary interval with \(b^2\) attempts, coupled to exact choices except with probability \(\nu\). The signed path weight is a product of polynomially many polynomial-bit rationals. Round each path contribution separately with error \(2^{-b}\) before averaging. Sorting, scans, searches in sorted banks and addressed reads cover all record operations. Group nominal sets by powers of two rounding the site count and the pooled bank length as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. For counts \(n,M_{\rm pool}\) allocate \(\widetilde O(\min(N/n,L/M_{\rm pool}))\) slots by (14) and the pooled length bound. The unused padding then fits the same \(\widetilde O(L)\) cost. Slices are contiguous, so subtracting one site at each applicable bank column, and storing the two child records with that correction, cost \(\widetilde O(L)\) even with all pilots. Explicit site lists and their destinations are routed by scans and sorting at every round. The measurement banks are handled with the same common modulus and precision. All bounds cover printing time.

For the overflow policy use the ideal histories before any capacity checks. On preprocessing failures outside overflows, count the squared error of the clipped output by a constant, since the probability is \(\nu\). If a deterministic preprocessing cap fails, declare overflow and, for the purpose of the ideal squared error comparison alone, assign that history the exact target mean. The cap (9) loses at most \(1/16\) probability and (13) can be capped without further loss except \(\nu\). For the remaining histories the proved estimates give the stated ideal squared error after clipping. Use a single capacity for the direct entries over all paths and rounds, a sufficiently large constant times their expected bound. The fast sum sparse records can likewise be capped as in [[EXACT_FINITE_BOX_BANKS]]. Markov's inequality with these constants and the negligible comparison exceptions give probability at least \(1/2\) of a full trial without overflow for every model and passing modulus at large \(N\). The ideal moment estimates apply before these tests. Use the first non-overflow trial among \(b\) independent trials, with bounded fallback. Conditioning costs at most a factor two in squared error and the probability of total failure is \(\nu\).

Finally the original one-sample chart coupling, parameter continuity, polynomial-bit ordinary arithmetic and normalisation transfer of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] change the target mean and the averaged conditional variance only negligibly. The \(\widetilde O(L)\) budget is within \(\widetilde O(N^k t_I)\) for a live vector. Regularity absorbs the negligible errors. Scalar-only cases, bounded fallback for small budgets and finitely many widths are handled as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. This proves the theorem.

The reduction relies on a single scalar sum with a fixed family of later breakpoints. A breakpoint depending on the very local draw that is being reused would change which sites are active after a replacement. It is outside the theorem as stated.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

# STATEMENT

**Lemma 27.** This note gives another positive case of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. An initial sum of arbitrary local observations, including maxima, can be used in a second sum with the *same* draws. The method uses an unbiased signed correction when replacing the draws within a group of sites. No density approximation for a sum of complicated observations is required.

Write \(b\) for the ambient precision, \(\widetilde O\) for bounds allowing fixed powers of \(b\), and \(\nu=O_C(N^{-C})\) for all fixed \(C\).

# PROOF

## A finite sampling lemma

Condition on a model and common modulus as in [[EXACT_FINITE_BOX_BANKS]]. Let \(X=(X_0,X_1,\ldots,X_N)\) have product law \(\pi\), with local site draws \(X_i\), \(i\ge1\), independently uniform on fixed-dimensional grids of that lemma, and an independent small external variable \(X_0\). All randomness of this finite model has polynomial bit length per site. Write
\[
 t(x)=t_0(x_0)+\sum_{i=1}^N f_i(x_i),\qquad
 F(x)=\Phi\left(x_0,t(x),\sum_i g_i(t(x),x_i)\right),\qquad 0\le F\le2.
\]
The sums in \(g\) can be tuples of length \(\operatorname{poly}(b)\) and include additional unparameterised reductions. Assume the following.

* Each \(g_i(t,x_i)\) is polynomial in \(t\), of degree \(\operatorname{poly}(b)\), on each interval of a site-specific partition of the line by \(\operatorname{poly}(b)\) fixed breakpoints. Use half-open intervals with a common tie rule. The coefficient functions of \(x_i\), jointly with \(f_i\), are lists permitted by [[EXACT_FINITE_BOX_BANKS]]. Site lists, \(t_0,X_0,\Phi\) and individual evaluations use \(\operatorname{poly}(b)\) work and printing per record. All sums, breakpoints and evaluations use polynomial-bit rational arithmetic with common polynomial-bit denominators as needed for the sums. External draws can be coupled to exact ones with negligible exception using fair bits.
* There is a binary tree partitioning the range of \(t\) into intervals \(I_v\), with depth \(D=\operatorname{poly}(b)\). At a node \(v\), take \(S_v\) to consist of the sites with an interior breakpoint in \(I_v\). Also include all sites at the root. Split until all leaf sets are empty. Write \(n_v=|S_v|\). At each depth \(\sum_v n_v=\widetilde O(N)\) by disjointness of interiors. The tree and its site lists are constructible in \(\widetilde O(N^2)\) work and printing. Discard all subtrees under empty sets.
* For each nonempty set at a non-root node \(v\), write \(x=(z,u)\) with \(u=x_{S_v}\), \(z=x_{\overline{S_v}}\) including \(x_0\), and set
\[
 A_v=\{t(x)\in I_v\},\qquad
 \beta_v=\sup_u\Pr_{z\sim\pi_{\overline{S_v}}}\big((z,u)\in A_v\big).
\]
There are computable upper bounds \(p_v\ge\beta_v\) with \(\sum_v p_v=\operatorname{poly}(b)\). The computation of all bounds fits the same tree preparation budget. Clip the bounds at one.

For any fixed \(k\ge1\) let \(L\) be a power of two in \([N^{k+1},2N^{k+1})\). There is a uniformly printable estimator of \(\mu=\int F\,d\pi\) using \(\widetilde O(L)\) work and fair bits and having conditional mean squared error
\[
             \widetilde O(\operatorname{Var}_\pi(F)/L)+\nu.
\]
The proof also works if fixed lists have different multiplicities of sites or \(S_v\) is any nested choice containing the sites with interior breakpoints, provided the same size and preparation bounds hold.

## Banks and counts

Generate a root bank of \(L\) pairwise independent draws of \(X\), using independent \(X_0\)'s. Throughout the proof use the exact ideal laws, ignoring any caps on work or rejection attempts. Independently compute \(c=F(X')\) on one new draw, and work conditionally on \(c\) with \(Y=F-c\).

For each nonempty non-root \(v\) prepare an independent bank of \(M_v\) pairwise independent draws \(u_j\) of \(X_{S_v}\), where \(M_v\) is the next power of two at least
\[
                   \max(2,Nn_v,Lp_v).
\]
Use a common modulus permitting all bank lengths. Write \(M=M_v\), \(\lambda=\pi_{S_v}\), \(\rho=\pi_{\overline{S_v}}\) when the node is clear. Given \(z\), one can count compatible indices \(j\) satisfying \((z,u_j)\in A_v\) by binary search on sorted bank totals \(\sum_{i\in S_v}f_i((u_j)_i)\), and retrieve a uniform compatible index when the count is positive.

Write \(\alpha(z)=\int 1_{A_v}(z,u)\,d\lambda(u)\), \(a(z)=M\alpha(z)\). Prepare separate independent pilot banks, each of the same size and internal pairwise independence, to obtain an integer \(H(z)\) such that simultaneously at all nodes and all \(z\), except for probability \(\nu\),
\[
                 a(z)+1\le H(z)\le a(z)+C\sqrt{a(z)+1}.                   \tag{1}
\]
Indeed, each pilot count has mean \(a\) and variance at most \(a\). The count equals zero almost surely for \(a=0\). For \(a>0\) the count is within \(3\sqrt a\) of \(a\) with probability at least \(8/9\). The chance that the median of \(r\) independent counts violates this is at most \(2^r9^{-r/2}\). Take \(r\) odd and sufficiently large polynomial in \(b\), since there are at most \(2^{\operatorname{poly}(b)}\) possible outside totals by the bit bound. The median \(h\) determines \(H=h+6\lceil\sqrt{h+1}\rceil+30\), satisfying (1) on that event. For example \(a\le h+3\sqrt a\) implies \(\sqrt a\le\sqrt h+3\). Condition on any fixed pilots satisfying (1) in the estimates below.

All banks can be built in \(\widetilde O(L)\) since
\[
         N^2\le L,\qquad n_v^2\le M_v,\qquad \sum_v M_v=\widetilde O(L).
\]
Besides totals for each bank, prepare the following data from each parent bank, including the root bank, for each of its two children \(v\). Store the totals of \(f\) restricted to \(S_v\), and the summed polynomial coefficients of \(g_i(t,x_i)\) for \(i\in S_{\mathrm{parent}}\setminus S_v\) on \(I_v\). Each such site has no interior breakpoint there. These are additional basic sums in [[EXACT_FINITE_BOX_BANKS]]. Thus while following a path only the outside total of \(f\), the outside polynomial coefficients valid on the interval, \(x_0\), and an index in the parent bank are needed. The actual draws within the current set can also be retrieved individually from the parent bank seeds.

## One path

Begin with one root index and weight \(w=1\). Follow the child containing the current value \(t\). At all times the current full state \(x\) is a witness to \(A_v\) at the entered node \(v\), and \(w\ge1\). At a leaf add \(wY(x)\) to the output of the path and stop. At a nonempty non-root node, read the count \(K\) of compatible indices in its main bank and the integer \(H\) from the pilots at the current outside \(z\).

1. With independent probability \(1/H\) add the signed term \(w(H-K)Y(x)\) to the path output. Use direct materialisation of the \(n_v\) site draws in the old witness to compute this value. This coin has no effect on the continuation.
2. Stop if \(K=0\). Otherwise replace the inside \(u\) by one uniform compatible bank draw \(u_j\), keeping \(z\) fixed. Set \(r=wK/H\). If \(r\ge1\), continue with \(w=r\). If \(r<1\), continue with probability \(r\) and \(w=1\), and stop otherwise. Use the child containing the updated \(t\).

The replacement stays in the current interval, so previously accumulated outside coefficients remain valid. The path output is the sum of all terms actually added. Give each root index independent auxiliary coins. Average the \(L\) path outputs, add \(c\), clip and round.

## Arrival measures and path costs

For clarity all state measures below are unnormalised. At a non-root node \(v\), the expected measure of incoming states weighted by \(w\) equals
\[
                     \omega_v(z)1_{A_v}(x)\,d\pi(x),\qquad 0\le\omega_v\le1.           \tag{2}
\]
Initially this holds with \(\omega=1\). For a test function \(h\), expected continued weight times \(h\) on the replacement, given the incoming state and weight and averaging the bank and coins, is
\[
              w\,\frac{M}{H(z)}\int 1_{A_v}(z,u)h(z,u)\,d\lambda(u).
\]
Integrating (2) yields the same measure with \(\omega_v\) multiplied by \(\theta_v(z)=a(z)/H(z)\le1\). Splitting by the next child proves (2), since its outside contains the current outside. The residual term has mean \(w(1-\theta_v(z))Y(x)\) at the old state. Integrating it against the incoming law exactly compensates the lost integral of \(Y\). Inductively the expected total path output equals \(\int Y\,d\pi\).

The unweighted arrival measure is dominated by (2) since all active weights are at least one. Thus the expected number of directly materialised site entries for one root index is at most
\[
                 \sum_v n_v\int \frac{\alpha(z)}{H(z)}\,d\rho(z)
                    \le \sum_v \frac{n_v}{M_v}=\widetilde O(1).
\]
Here there are at most \(\widetilde O(N)\) nonempty nodes and \(M_v\ge Nn_v\). The remaining work per index uses \(\operatorname{poly}(b)\) operations.

## Single-path second moments

At depth \(d\) the incoming measure weighted by \(w^2\) is dominated by \((d+1)1_{A_v}\pi\). Indeed, before the step that raises small weights to one by random retention, the expected squared continued weight times a nonnegative \(h\), given the old state and weight, is
\[
        w^2\frac{M(1+(M-1)\alpha(z))}{H(z)^2}
                           \int 1_{A_v}(z,u)h(z,u)\,d\lambda(u).
\]
To see this, multiply the sum of \(h\) over compatible indices by \(K\) and use pairwise independence. Integrating over the incoming \(u\) under the inductive bound brings a factor \(\alpha(z)\). The resulting multiplier is at most \(a(1+a)/H^2\le1\). The retention step increases the squared measure by at most the first-moment continued measure, since \(r-r^2\le r\) for \(r<1\). This proves the bound.

The conditional second moment of a residual term is bounded by
\[
       w^2Y(x)^2\frac{(H-a)^2+\operatorname{Var}K}{H}
                   \le C' w^2Y(x)^2
\]
by (1). By disjointness of the intervals at each depth and Cauchy on the at most \(D+1\) terms in a path, the path second moment is at most
\[
                    C''(D+1)^3\int Y^2\,d\pi .                           \tag{3}
\]
The same argument holds starting just after a replacement at any node \(v\), with weight one and initial measure \(1_{A_v}\pi\), replacing the integral on the right by \(\int 1_{A_v}Y^2\,d\pi\).

## Variance due to shared banks

Conditional on all main non-root banks the root paths are pairwise independent. Hence the average of the conditional variances contributes at most (3) divided by \(L\) to the variance of the estimator before clipping. To bound variance of its conditional mean, expose the main non-root banks in decreasing depth order.

With banks fixed, the expected continuation value at node \(v\), divided by the incoming weight, is a function \(B_v(x)\) of \(x\) on \(A_v\). At a leaf it is \(Y(x)\). Otherwise, let \(B_+(x)\) denote the corresponding value at the child containing \(t(x)\). The recursion is
\[
     B_v(x)=Y(x)+\frac1{H(z)}
             \sum_{j=1}^M 1_{A_v}(z,u_j)\big(B_+(z,u_j)-Y(x)\big).
\]
This follows by induction since retention preserves the expected weight at each chosen state.

In the martingale of conditional means at the step revealing \(v\), the previously exposed subtrees fix \(B_+\), and the unexposed ancestors are averaged. Thus (2) applies to the incoming measure. Banks of other branches have no effect on arrival at \(v\). Writing
\[
       G_v(z)=\mathbb E_\pi[Y\mid z,A_v]
\]
with value zero at \(\alpha=0\), the increment is the centring by pre-exposure conditional expectation of
\[
       \sum_{j=1}^M
        \int\frac{\omega_v(z)\alpha(z)}{H(z)}
        1_{A_v}(z,u_j)\big(B_+(z,u_j)-G_v(z)\big)\,d\rho(z).                 \tag{4}
\]
The integrands as functions of \(u_j\) have pairwise independent arguments. Since \(\omega_v\alpha/H\le1/M\) and the outside mass compatible with each fixed \(u_j\) is at most \(\beta_v\), Cauchy bounds the conditional variance of (4) by
\[
                   \frac{\beta_v}{M_v}\int 1_{A_v}(B_+-G_v)^2\,d\pi .
\]
After averaging the previously exposed banks, Jensen and the subtree version of (3) bound the integral by \(O((D+1)^3)\int 1_{A_v}Y^2\,d\pi\). Since \(\beta_v/M_v\le1/L\), orthogonality of martingale increments and disjointness of \(A_v\) within each depth give a total of at most \(\operatorname{poly}(b)\int Y^2\,d\pi/L\). This proves the desired variance estimate for fixed good pilots and \(c\) after incorporating (3). Averaging the independent \(c\) uses \(\mathbb E_c\int Y^2\,d\pi=2\operatorname{Var}_\pi(F)\). Clipping only decreases squared error and bounds the contribution of exceptional pilots by \(\nu\).

## Uniform implementation

Use the exact ideal banks with the coupling of [[EXACT_FINITE_BOX_BANKS]]. Group by powers of two rounding the site count and the bank length. At each type one needs at most \(\widetilde O(\min(N/n,L/M))\) slots for \(n\) sites and bank length \(M\), with upward rounding and a harmless constant. Thus all padded sums, including pilots, fit \(\widetilde O(L)\) by the argument of [[ADAPTIVE_SCALAR_REDUCTIONS]]. At each path depth issue parallel binary searches via addressed reads by sorting. Pool direct entries over all paths in arrays capped at a sufficiently large constant times the proved \(\widetilde O(L)\) bound. Assign their destinations and parent indices by scans and use addressed reads of the seeds and site lists to recover the old draws. Signal overflow at any failed cap. The caps on direct entries and on all sparse terms of the fast sums can be chosen so that the total chance of overflow is at most \(1/2\) by Markov and the negligible comparison exceptions.

The rational weights are products of \(\operatorname{poly}(b)\) factors of polynomial bit length. Individual path terms and their sum have polynomial bit length. Round each path to a dyadic grid of error at most \(2^{-b}\) before summing over root indices. Uniform choices and rational Bernoulli draws are by integer rejection with \(b^2\) attempts, leading to negligible comparison failure over all polynomially many draws. All operations admit the prescribed work and printing bounds. Use the first non-overflow trial among \(b\) independent full trials as in [[FAST_SUMS_ON_BOXES]], with bounded fallback. This costs at most a constant factor in squared error plus \(\nu\). One can condition on a common passing modulus across trials. This proves the lemma.

## Application to real inference

For example suppose the first parameter is
\[
                 T=G+\frac1N\sum_i h_i(Z_i),
\]
where \(G\) is an independent scalar standard Gaussian and the \(Z_i\)'s are independent fixed-dimensional Gaussian blocks. The functions \(h_i\) can be arbitrary fixed-format local expressions of ordinary operations, with values bounded by \(\operatorname{poly}(b)\) on the truncated input boxes. Use \(T\) in a second tuple of reductions with the same \(Z_i\), ordinary local operations and fixed model breakpoints in \(T\), with polynomial coefficients in \(T\) given by local semialgebraic functions of \(Z_i\) of bounded format and polynomial height in bits. Coefficients can include maxima of local random quantities. Assume the fixed partitions and coefficient lists are efficiently obtained, with all coefficient values of at most \(2^{\operatorname{poly}(b)}\) on the boxes. The ordinary operations as a whole obey the bounds of [[LOCAL_MAXIMA_AND_SELECTORS]]. For dyadic or rational breakpoints of polynomial bit length and the stated height bounds, [[GAUSSIAN_CHARTS]] and [[EXACT_FINITE_BOX_BANKS]] give the finite model with joint local charts, at arbitrarily high polynomial-bit accuracy. Here one uses boundedly many distinct local coefficient functions per site, or assumes jointly available lists. Differences in the scalar argument transfer through the original continuous operations, even when the polynomial pieces used by two nearby values differ.

For a deterministic range of length \(\operatorname{poly}(b)\) containing every finite \(T\), bisect intervals with interior breakpoints until each has at most one distinct interior breakpoint, then split there. Distinct rational breakpoints have separation at least \(2^{-\operatorname{poly}(b)}\), so the depth is \(\operatorname{poly}(b)\). Sorting site records by interval at each depth constructs the tree and site lists in \(\widetilde O(N)\). The finite Gaussian \(G\) couples to a true one to error \(2^{-b}\) except with probability \(O(2^{-b})\), by taking sufficient precision. For every \(v\) and every fixed shift, the chance that it lies in a translate of \(I_v\) is at most \(|I_v|+O(2^{-b})\). This gives the required upper bounds with sum \(\operatorname{poly}(b)\) by disjointness at each depth. More generally the range length times the outside density bound can be \(\operatorname{poly}(b)\) after a common rescaling.

In this application enforce the deterministic range by clamping the finite *external* Gaussian and taking the local bounds on the whole chart image. The same conclusion follows when the local bounds hold only with negligible exceptional probability and \(T\) can leave the range. Extend the outermost intervals to infinity only in the evaluation rule, and instead put separate tail leaves outside the range on which the finite output is defined to be zero. At the first splits isolating these tails use \(p_v=1\) for the constantly many intermediate nodes and include all sites there. The new tail leaves require no records from the parent other than the total. This changes the one-sample coupling by a negligible amount.

Under the transfer conditions of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] the finite mean and the averaged conditional variance differ negligibly from their targets. The live-vector time lower bound and regularity thus give an advice-free pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for each \(k\ge1\) for this class of reductions without live square products. The finite lemma also applies to other sources of the outside probability bounds. General reuse with moving local breakpoints or high-dimensional feedback remains open by this method.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

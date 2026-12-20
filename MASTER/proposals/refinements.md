# Work exponents and erasures after training

[Master](../../MASTER.md) · **Proposed refinements**

## Work versus passes

Write $\theta_k$ for an exponent of total work at fixed order $k$. A live dense product costs at least $\Omega(N^2)$, so work $\widetilde O(N^{\theta_k+\delta})$ fits $\widetilde O(N^{\theta_k-2+\delta})$ passes for $\theta_k\ge2$. Take $N$ large at fixed $k$ before comparing leading coefficients as $k\to\infty$.

**At initialization.** In each connected graph of rank $r\le k$, remove leaves and suppress degree-two vertices. A cycle can be evaluated directly. Otherwise split each vertex of degree $d\ge3$ into a path of $d-2$ cubic vertices joined by equality constraints. There are $\sum_v(d_v-2)=2r-2$ resulting vertices. At pathwidth $w\ge2$ the [contraction argument](graph-bounds.md#faster-closed-wick-contractions) gives the work exponent $w+1/(4(w-1))$ up to arbitrary slack. The proposed improvement to the Gaussian ordering moves selected vertices across each cut while keeping the new crossing edges covered. The outstanding estimate is $\operatorname{pw}(G)\le0.129334 n_3+o(n)$ for a subcubic graph on $n$ vertices with $n_3$ of degree three. It would give $\theta_k\le0.258668k+o(k)$.

**After training.** Pairing two cubic stars at shared observations leaves a graph with mixed degrees. Here the proposed bound is $\operatorname{pw}(G)\le\sum_{d\ge3}\beta_d n_d+o(n)$, with $n_d$ counting vertices of degree $d$ and
$$
 (\beta_3,\beta_4,\beta_5,\beta_6)=(0.130648,0.2476,0.332,0.407),\qquad
 d\beta_d=1+(d-2)\beta_{d-1}+\beta_{d-2}\quad(d\ge7).
$$
The alternating path estimate and the cost of restoring the paired factors both need verification. The claimed consequence is a work exponent of $0.261296k+o(k)$ for these contractions. Neither asymptotic estimate is used in [Theorem 22(c)](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md).

## Prescribed erasures

Use the [scalar-free trained model](trained-estimator.md) with a fixed step count and eventual $|c_N|\le c_*$ when training occurs. After training, zero prescribed entries of each normalized model matrix. Use one deterministic mask per matrix, transpose it with the matrix and leave fresh matrices intact. Require $\widetilde O(N^2)$ mask printing time, the retained words and site data at the precision needed for the deterministic seed, a live dense product and the regularity bound on the **masked** noise $V_N$.

Suppose every row and column loses at most $N^{1-\gamma}$ entries for fixed $\gamma>0$. The proposed estimator uses no advice and has deterministic value at the stated budgets. It targets error $\widetilde O(V_N N^{-k-1})$ with polylogarithmic passes at $k=0$ and $\widetilde O(N^{k/2-1/8+\alpha})$ passes for fixed $k\ge1$ and $\alpha>0$.

Correcting only the variance could leave a shift larger than the final fluctuation. The proposed proof corrects conditional means and variances along the full sequence of private queries. It then truncates the expansion in retained entries, controlling the total log likelihood before bounding individual terms. This requires separate estimates for the posterior, the independent Gaussian projection and evaluation on the trained weights. The mixed-degree contraction bound above does not establish these estimates.

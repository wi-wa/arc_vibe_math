# STATEMENT

**Lemma 40.** For [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] consider the hypotheses of [[MOVING_SITE_PARTITIONS]]. Drop its last bullet completely, so the assignments of sites to classes can have arbitrary complexity. Retain the other assumptions including the simulation cost. Add the following bound in the independent simulation for each class $J$, each query time $s$ and every fixed list of nonnegative integers $d_t$, where $t<s$.
$$
 \left|\sum_{i\in J} u_{s,i}\prod_{t<s}{\rm He}_{d_t}(y_{t,i})\right|
       \le \widetilde O\big(\sqrt{|J|/n}\big).                    \tag{1}
$$
The bound is required except on negligible probability, with constants allowed to depend on the list. Here $\mathrm{He}_j$ are probabilists' Hermite polynomials. For the empty product this repeats the sum condition already assumed.

Under these assumptions the program is [[MECHANISTIC_TO_ORDER_K|mechanistic at every positive order]]. This applies in particular to the affine ramps example in [[MOVING_SITE_PARTITIONS]] with **any** fixed dimension $d$, with no advice. Arbitrarily many fixed uses of each model matrix, including transposed uses, are allowed.

# PROOF

## Proof

Use the overlap, cutoff, coefficient and variance decomposition arguments of [[MOVING_SITE_PARTITIONS]]. The only issue is the time for the terms with $x_\pi\le1$, where
$$
          x_\pi=\sum_{a\in\pi}(\deg a-2)_+ .
$$
We give a stronger variance bound. Call a vertex marked if it is a leaf or has at least one incoming edge and at most one outgoing edge. Directions refer to queries even for transpose uses. For an exact partition $\tau$ use the marked vertices for $L_\tau$ in (2) of [[MOVING_SITE_PARTITIONS]]. The estimate there remains valid.

Indeed, in a nonsingleton block of the inclusion-exclusion formula the collision saving $m^{1-l}$ for a class of size $m$ and a block of $l\ge2$ vertices covers $m^{-1/2}$ per marked vertex in the block. For singleton blocks with a marked vertex the leaf argument there handles an outgoing leaf. If there are heads and no tail, the latest incident response gives a centered Hermite factor as before. With heads and one tail at time $s$, the same centering works if some head time is at least $s$, since $u_s$ is determined before $y_s$. If all head times are earlier, use (1). This verifies the estimate in all cases.

Each marked vertex of $\pi$ contains a marked vertex of every refinement $\tau$. A leaf stays a leaf, and a part containing one of the heads of a vertex with at most one tail still has at most one tail. Thus the variance argument for the inverted coefficient gives
$$
            \mathbb E|b_\pi W(H_\pi)|^2
              \le \widetilde O\big(V_* n^{-(e-v+z)}\big)+\nu ,     \tag{2}
$$
where $z$ is the number of marked vertices of $\pi$. In fact squaring the coefficient bound cancels the class-size factor of each marked vertex in the squared Wick norm bound, and each remaining factor is at most $n$.

For $x_\pi\le1$ each nonempty connected component contributes at least one to $e-v+z$. If the total is just one, there are at most two edges. Here are the details.

* In a tree there are at least two leaves. With exactly two marks it is a path, and no interior vertex can receive an edge. In particular there is no edge joining interior vertices.
* Every other component is a cycle, possibly with a path attached at a single vertex. This follows by summing the degrees, allowing loops and parallel edges with multiplicity. On a bare cycle every vertex with a head is marked. If there is just one mark it receives every edge, hence there are at most two.
* On a cycle with a path, the end leaf is marked. If this is the only mark, every cycle edge must lead to the attachment vertex, since all other cycle vertices have degree two. The attachment has degree three and, to stay unmarked, at least two outgoing edges. Therefore the cycle is a single loop. The first edge on the path points away from the attachment, and must go directly to the leaf.

When $e-v+z\ge2$ and $x_\pi\le1$ use $n^{k-1}$ samples of this term, with the single-configuration cost $\widetilde O(n^3)$ from [[MOVING_VERTEX_WEIGHTS]]. When $e-v+z=1$ use $n^k$ samples. At most two edges in the latter case give exact single-configuration cost $\widetilde O(n^2)$, by direct tree messages or a sum over at most two labels in a component with a cycle, including the Wick corrections. Both choices give mean squared error $\widetilde O(V_N/n^{k+1})+\nu$ by (2) and $V_*=O(V_N)$ from the original argument. Terms of larger excess use that argument unchanged. Hence all costs and printing times fit $\widetilde O(n^{k+2})$ without ordering any configurations.

## The affine ramp example

For completeness verify (1) for inputs $x\odot w$ in the example of [[MOVING_SITE_PARTITIONS]]. Divide out the common scale, giving $x\odot w^*$ with $|w^*_i|\le2$. Condition on the past, including the classes, before drawing the separate standard normal vector $x$. The products of earlier Hermite factors are bounded by polylogarithms on a good event of negligible failure probability. Each required sum with the unnormalized new vector is consequently a centered Gaussian with standard deviation $\widetilde O(\sqrt{|J|})$ or zero. All its projections onto earlier unit directions in this orientation are bounded by polylogarithms except on negligible probability. The subtracted projections in Gram–Schmidt contribute at most $\widetilde O(\sqrt{|J|})$ by Cauchy–Schwarz on $J$, even if their directions depend on earlier responses. The normalizing denominator is at least $\sqrt n/3$ on the good event proved in the example. This proves (1). The other hypotheses there, including the negligible failure probability for too many nonplateau sites, do not use the dimension restriction. More generally this argument works whenever there are only polylogarithmically many known classes, conditional symmetry as in that theorem, and fresh factors with the same bounds.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

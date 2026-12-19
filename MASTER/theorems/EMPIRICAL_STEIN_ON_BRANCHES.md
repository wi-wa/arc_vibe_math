# STATEMENT

**Lemma 52.** Use $b,n,h,\nu,\mu,P_n$ from [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. This lemma handles near linear dependencies among observed vectors, including vectors computed using earlier maximum masks. It is used in the study of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]].


On the uniform event of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]], consider scalar site functions $X_1,\ldots,X_m$ given by a fixed-format binary tree of tests on $z\in\mathbb R^d$. Each $X_j$ is available at a stage of the tree, with a specified polynomial on each branch by then. Later decisions do not change its formula. One may use a fixed schedule on every path by including ignored tests. Let $A_j:\mathbb R^d\to\mathbb R^{d_j}$ be arbitrary linear maps in fixed dimensions. Write $B_R$ for the open Euclidean ball of radius $R$. Take $R=\operatorname{poly}(b)$ at least $2b$, containing all sample points in $B_{R-1}$, and the enlarged radius $R'$ of [[CONTROLLED_CHOICES_ON_POLYNOMIAL_BRANCHES]]. Require the following estimates.

* On $B_{R'}$, $|X_j|\le\widetilde O(1)$, including the chosen values at sample points. For the actual pieces, writing $\partial_v$ for the derivative of the indicated polynomial in direction $v$,
$$
            \int_{B_{R'}}|\partial_v X_j(z)|\,dz
                          \le\widetilde O(\|A_j v\|).               \tag{1}
$$
On **every** candidate polynomial for $X_j$ throughout $B_{R'}$, require
$$
                |\partial_v X_j|\le\widetilde O(n\|A_j v\|).        \tag{2}
$$
* For each decision $a$ before $X_j$ is available, its default set $D_a$ satisfies
$$
                  V_v(D_a;B_{R'})\le\widetilde O(\|A_j v\|).        \tag{3}
$$
Here the variation has the meaning in [[CONTROLLED_CHOICES_ON_POLYNOMIAL_BRANCHES]]. The default set outside the region reached in the original tree can be chosen freely. All estimates hold in every direction $v$ with the indicated uniform constants. It also suffices to consider $v$ in a common linear subspace, with $A_j$ defined there.

Then for arbitrary vectors $u_j$ in the allowed direction space,
$$
 \left|\sum_j P_n\big[(z\cdot u_j) X_j\big]\right|
     \le\widetilde O\left(\sum_j\|A_j u_j\|
            + h \left\|\sum_j u_j X_j\right\|_{2,P_n}\right).        \tag{4}
$$
The last norm uses the Euclidean norm of the vector **after summing** at each site. This is uniform with no restriction on the relative or absolute sizes of the $u_j$. The functions, tree and maps may themselves be chosen from the data subject to the stated conditions, taking sufficiently large fixed formats for the uniform event.

# PROOF

## Proof

By scaling take the quantity inside the tilde bound on the right to be at most one. Write
$$
              U(z)=\sum_j u_j X_j(z),\qquad M=\|U\|_{2,P_n},
              \qquad L=\sqrt n\,M .
$$
For $M=0$ the empirical expression vanishes. Otherwise $|U|\le L$ at every sample point. Consequently by (2) of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]] the set $\{|U|>L\}$ has $\mu$-probability $\widetilde O(1/n)$.

At each decision take the list of all $u_j$ whose $X_j$ has not yet been supplied. Use (3) and the scaling to bound the variations in the hypothesis of [[CONTROLLED_CHOICES_ON_POLYNOMIAL_BRANCHES]]. As polynomials on the leaves use the coordinates of $U/L$ and **all** the $X_j$ divided by a common polylogarithmic bound for their original values. Apply that result. Let $\widetilde X_j$ be the polynomial on the resulting prefix region where $X_j$ is supplied, and $\widetilde U=\sum_j u_j\widetilde X_j$. The following hold on $B_R$.
* The new values have bounds $\widetilde O(1)$ for the $\widetilde X_j$ and $\widetilde O(L)$ for $\widetilde U$.
* The Gaussian measure of the set of changed choices is $\widetilde O(1/n)$.
* The variations in direction $u_j$ of all prefix regions supplying $\widetilde X_j$ are $\widetilde O(1)$.

Where bounds on values hold only almost everywhere, put all values equal to zero on the violating set. This is a fixed-format null set and can be included in the change set. The empirical mass of the change set is $\widetilde O(1/n)$ by (2) there.

Take a fixed-format Lipschitz function $\zeta$ equal to one on $B_{R-1}$, zero outside $B_{R-1/2}$, and linear in the radial distance between. Then
$$
       |P_n(z\cdot U)-\mu(\zeta z\cdot\widetilde U)|
                         \le\widetilde O(hM).                       \tag{5}
$$
Indeed the changes at sample points cost at most $\widetilde O(L/n)$, and the empirical $L^2$ norm of $\zeta z\cdot\widetilde U$ is $\widetilde O(M)$ by the same count. Apply (3) of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]] with supremum bound $\widetilde O(L)$.

Integrate $\mu(\zeta z\cdot\widetilde U)$ by parts, one $j$ at a time in direction $u_j$, on the prefix regions supplying $\widetilde X_j$. The boundary cost is $\widetilde O(1)$ by the variation bound for these regions and the bound on values of $\widetilde X_j$. Indeed on almost every such line the polynomial on an interval of the region has both limiting values bounded by the same bound, by continuity and Fubini. The Gaussian density is bounded and the cutoff vanishes near the ball boundary. Measure-zero changes have no effect here. For the interior terms where the choices are unchanged, use (1) with the bounded density. On the change set use (2) with Gaussian mass $\widetilde O(1/n)$. Together these cost at most $\widetilde O(1)$ by the scaling. Finally the derivatives on the common cutoff combine to give $\mu(\nabla\zeta\cdot\widetilde U)$, bounded by $\nu L$ by the Gaussian tail, and $L\le n$. This proves (4) under the scaling and hence in general. If the right side vanishes, $M=0$ applies directly.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

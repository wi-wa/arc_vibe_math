# STATEMENT

**Lemma 51.** This is a deterministic lemma for the Gaussian estimates in [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. The variables are in a fixed Euclidean space $\mathbb R^d$, with standard Gaussian measure $\mu$. Use $b,h,\nu$ and fixed format as in [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. We write $B_R$ for the open ball of radius $R$ centered at zero. Constants and powers in tilde bounds may depend on all fixed formats and dimensions.

For a semialgebraic set $E$ let
$$
            V_v(E;B_R)
$$
be the integral of the number of changes of its indicator on lines in direction $v$ inside $B_R$, with Lebesgue measure on the perpendicular space, multiplied by $|v|$. Count changes between interval interiors, so sets of measure zero are immaterial. Set $V_0=0$. Use the same notation for total variation of a function, ignoring changes on null sets and using the usual one-sided limits. We only use bounded fixed-format functions on the balls. In each section their variations are bounded by a constant times the bound on values, using the partition into monotonicity intervals of a univariate semialgebraic function of fixed format. This partition follows also by quantifier elimination applied to local monotonicity, with the polynomial root bound in one variable.


Take a fixed finite rooted binary decision tree. At each internal node $a$ the default decision is a fixed-format set $D_a$ in $\mathbb R^d$, selecting one child inside and the other outside. Each node carries a finite list $L_a$ of vectors in $\mathbb R^d$, with the list at a descendant contained in that at its ancestor. At leaf $\eta$ there are polynomials $p_{\eta j}$ of fixed degrees, with a fixed number of indices $j$ and arbitrary real coefficients. Write $\eta(x)$ for the default leaf. Fix a sufficiently large radius $R=\operatorname{poly}(b)$ with $R\ge 2b$. A fixed additive enlargement of $R$ is allowed below.

Assume that for $R'=R+C_0$ with $C_0$ a sufficiently large fixed constant,
$$
 \sum_{a}\sum_{v\in L_a} V_v(D_a;B_{R'})\le\widetilde O(1),\qquad
 \mu\{x\in B_{R'}:\max_j|p_{\eta(x)j}(x)|>1\}
                        \le\widetilde O(1/n).                       \tag{1}
$$
Then there is a modified fixed-format tree on the same nodes with reached regions $E_a$, satisfying
$$
 \begin{split}
       &\sum_{a\ \mathrm{internal}}\sum_{c\ \mathrm{child\ of}\ a}
            \sum_{v\in L_a} V_v(E_c;B_R)\le\widetilde O(1),\\
       &\mu\{x\in B_R:\text{the leaf changes}\}\le\widetilde O(1/n),\\
       &|p_{\eta j}(x)|\le\widetilde O(1)
                  \quad(x\in E_\eta\cap B_R\text{ almost everywhere}).
 \end{split}                                                       \tag{2}
$$
The constants do not depend on the magnitudes of the vectors or polynomial coefficients. Only the regions reached in the modified procedure are measured in (2).

# PROOF

## Feasible leaves

Say a leaf is feasible at a point with allowance $A$ if all its polynomial values there have absolute value at most $A$. Say a node is feasible if at least one of its descendants, including the node itself in the leaf case, is feasible.

On a unit ball of fixed dimension, a polynomial bounded in absolute value by $A$ on a subset of fixed positive measure has all coefficients $O(A)$. Otherwise normalize the maximum coefficient to one and take a convergent subsequence. The limit has a zero set of fixed positive measure by uniform convergence, impossible for a nonzero polynomial by line slicing. Thus the same polynomial is bounded by $A\operatorname{poly}(b)$ on $B_{R'}$. The statement includes polynomials on the unit interval $[-1,1]$ extended to $[-R',R']$. It follows from (1) by pigeonholing on the unit ball that the root is feasible throughout $B_{R'}$ with a polylogarithmic allowance. In fact a single leaf works for this assertion.

Proceed downwards. At an internal node suppose the region $E$ reached is fixed-format, feasible there almost everywhere on a current ball with allowance $A=\operatorname{poly}(b)$, and its variations for the listed vectors are $\widetilde O(1)$. This holds at the root. At entry to the node keep the default decision wherever its child is feasible with this allowance, and switch to the other child where necessary. Outside the ball or on null exceptions choices can be arbitrary fixed-format choices. The Gaussian measure in the ball of the points of $E$ with a different choice from the default is $\widetilde O(1/n)$ assuming that the same estimate has been proved for each preceding node. Indeed outside the earlier changes the default leaf is available at every point except on the bad set of (1). This new decision ensures feasibility on both child regions but may have high variation along some of the specified directions. We give a modification preserving feasibility with a larger allowance and controlling the variations.

## Coordinates for the variation bound

Write $L=L_a$ at this node. Diagonalize $\sum_{v\in L} vv^\top$ in an orthonormal basis $w_1,\ldots,w_d$, with eigenvalues $s_i^2$ for $s_i\ge0$. The sum of variations over $L$ and $\sum_i s_i V_{w_i}$ bound each other up to constants depending only on the fixed list length and dimension. Indeed $|w_i^\top v|\le s_i$ and for $s_i>0$,
$$
                s_i w_i=\sum_{v\in L} v(w_i^\top v)/s_i .
$$
Use homogeneity and subadditivity in the direction, which follow from the total variation formula as a supremum against directional derivatives of smooth compactly supported test functions of absolute value at most one. That formula follows by one-dimensional integration by parts on lines and Fubini, approximating the signs of the resulting finite signed measure by such test functions. Equivalently, directional distributional derivatives are measures obtained by integrating the one-dimensional derivatives over perpendicular coordinates, with total variations given by the same integral of the section variations.

Let $D$ be the default decision set. Work separately within each of $P=E\cap D$ and $P=E\setminus D$. Thus $P$ has $\sum_i s_i V_{w_i}(P)\le\widetilde O(1)$ on the ball, and the default decision is constant on $P$. Let $F\subset P$ be the subset where the current choice differs from the default. We will keep both selected children feasible on their respective regions. We process $w_i$ one at a time, shrinking the current ball radius by one per step. At each step we obtain $s_i V_{w_i}(F)\le\widetilde O(1)$ while maintaining the estimates already obtained.

## One modification

Use $w_i$ for the current coordinate, writing $x=y+t w_i$. If the old radius is $R_1$, throughout the projection of $B_{R_1-1}$ the interval $-1\le t\le1$ lies inside $B_{R_1}$. Define
$$
   p(y)=\tfrac12\int_{-1}^1\mathbf1_P(y+t w_i)\,dt,\qquad
   q(y)=\tfrac12\int_{-1}^1\mathbf1_F(y+t w_i)\,dt .
$$
These are fixed-format functions. The sections have boundedly many intervals, and listing endpoints and summing lengths has a fixed-format description by real quantifier elimination. Choose a continuous piecewise linear ramp $W$ equal to zero up to $1/2$, one from $3/4$ onwards and linear in between. Choose a similar ramp $T$ with endpoints $1/4,3/4$. Form on $B_{R_1-1}$
$$
 f(x)=(1-W(p(y)))\mathbf1_F(x)+
        \mathbf1_P(x)\,W(p(y)) T\left(\frac{q(y)}{\max(1/2,p(y))}\right).
                                                                    \tag{3}
$$
The new set will be $\{f>\tau\}$ with $1/4<\tau<3/4$.

Whenever a point of $P$ switches from membership in $F$ to nonmembership, we must have $p>1/2$ and $q/p<3/4$. Thus on at least a fixed positive fraction of the central interval the old choice was already the default on $P$. In the other direction $q/p>1/4$, and the old choice was already the alternative on a fixed positive fraction. In either case the selected child has a single feasible descendant on a fixed positive fraction by pigeonholing. Apply the polynomial bound on a line to this leaf. Thus feasibility is preserved with allowance multiplied by a fixed polynomial in $b$, up to null sets by Fubini.

The Gaussian mass of the new set on the smaller ball is at most a constant times that of $F$ on the old ball. Indeed a newly added fiber needs $q\ge1/8$, so the central interval has a fixed positive conditional Gaussian mass of $F$. The Gaussian measure is a product in these orthogonal coordinates.

On a line parallel to $w_i$ where $P$ is constant almost everywhere throughout the old ball, $f$ is constant almost everywhere on the new section. This is immediate when $P$ is absent, and when it is present follows from $p=1$. On every other such line the variation of $f$ is bounded by a fixed constant by fixed format, while the variation of $\mathbf1_P$ on the old section is at least one. Hence
$$
              s_i V_{w_i}(f;B_{R_1-1})\le\widetilde O(1).
$$
For a previously processed $w_j$, (3) is a bounded Lipschitz function of $\mathbf1_P,\mathbf1_F,p,q$ with a fixed Lipschitz bound on their ranges. Variations of the last two in direction $w_j$ on the smaller ball are bounded by $O(R_1)$ times the variations of $\mathbf1_P,\mathbf1_F$ respectively on the old ball. To see this, project to $y$, paying at most $2R_1$ in the length of the unused $t$ coordinate. On each line of $y$ in direction $w_j$ use the triangle inequality for variation of the integral, then integrate in the other variables. The whole cylinder with $|t|\le1$ over the projected smaller ball lies in the old ball. This gives $s_j V_{w_j}(f;B_{R_1-1})\le\widetilde O(1)$.

On a line the integral over $\tau\in[0,1]$ of the variation of $\mathbf1[f>\tau]$ is the variation of $f$, by splitting into monotone pieces and adding the jumps. Integrate over lines and sum with the weights $s_j$ over the processed axes including $i$. Some $\tau\in(1/4,3/4)$ gives the required estimates simultaneously, by nonnegativity and averaging. All operations preserve fixed format with a possible increase in its constants. This proves the modification step.

After the $d$ steps the two sets of changes within the default regions have all required variations. Taking their unions and differences with the default regions gives the same bounds for the two child regions. Their Gaussian changes are still $\widetilde O(1/n)$ and their allowances are still polylogarithmic. Proceed through the tree, using the nested lists for the entry condition on variations at each node. Choosing $C_0$ larger than $d$ times the depth suffices. This proves (2).

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

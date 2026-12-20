# STATEMENT

**Lemma 53.** This lemma for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] gives bounds even for nearly dependent queries, with comparisons in their site inputs. There is no quantitative condition on the angle made by a new query with previous ones. Use the notation of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. Use $\langle v,w\rangle=n^{-1}v^\top w$ and $\|v\|_2^2=\langle v,v\rangle$. All lists have fixed length. "Outside probability $\nu$" means the failure probability is $O_D(n^{-D})$ for every fixed $D$.

Use independent Gaussian matrices with iid $N(0,1/n)$ entries. Query them by adaptive vector inputs $x_t$, with answers $Y_t$, allowing reuse in either orientation. Write $r\parallel t$ for the same matrix and same orientation, $r\perp t$ for the same matrix and opposite orientation. Include initial columns of iid standard normals independent of the matrices. The inputs use only the preceding information. It suffices to treat fixed schedules.

Under the site assumptions in “Handling comparisons”, the answers admit the simultaneous representation (2) there. Outside the exceptional events specified there, every input and answer has maximum coordinate $\widetilde O(1)$. The final section extends this bound to a fixed number of subsequent continuous queries.

# PROOF

## Selecting polynomial branches

The variables are in a fixed Euclidean space $\mathbb R^d$, with standard Gaussian measure $\mu$. Use $b,h,\nu$ and fixed format as in [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. We write $B_R$ for the open ball of radius $R$ centered at zero. Constants and powers in tilde bounds may depend on all fixed formats and dimensions.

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

### Feasible leaves

Say a leaf is feasible at a point with allowance $A$ if all its polynomial values there have absolute value at most $A$. Say a node is feasible if at least one of its descendants, including the node itself in the leaf case, is feasible.

On a unit ball of fixed dimension, a polynomial bounded in absolute value by $A$ on a subset of fixed positive measure has all coefficients $O(A)$. Otherwise normalize the maximum coefficient to one and take a convergent subsequence. The limit has a zero set of fixed positive measure by uniform convergence, impossible for a nonzero polynomial by line slicing. Thus the same polynomial is bounded by $A\operatorname{poly}(b)$ on $B_{R'}$. The statement includes polynomials on the unit interval $[-1,1]$ extended to $[-R',R']$. It follows from (1) by pigeonholing on the unit ball that the root is feasible throughout $B_{R'}$ with a polylogarithmic allowance. In fact a single leaf works for this assertion.

Proceed downwards. At an internal node suppose the region $E$ reached is fixed-format, feasible there almost everywhere on a current ball with allowance $A=\operatorname{poly}(b)$, and its variations for the listed vectors are $\widetilde O(1)$. This holds at the root. At entry to the node keep the default decision wherever its child is feasible with this allowance, and switch to the other child where necessary. Outside the ball or on null exceptions choices can be arbitrary fixed-format choices. The Gaussian measure in the ball of the points of $E$ with a different choice from the default is $\widetilde O(1/n)$ assuming that the same estimate has been proved for each preceding node. Indeed outside the earlier changes the default leaf is available at every point except on the bad set of (1). This new decision ensures feasibility on both child regions but may have high variation along some of the specified directions. We give a modification preserving feasibility with a larger allowance and controlling the variations.

### Coordinates for the variation bound

Write $L=L_a$ at this node. Diagonalize $\sum_{v\in L} vv^\top$ in an orthonormal basis $w_1,\ldots,w_d$, with eigenvalues $s_i^2$ for $s_i\ge0$. The sum of variations over $L$ and $\sum_i s_i V_{w_i}$ bound each other up to constants depending only on the fixed list length and dimension. Indeed $|w_i^\top v|\le s_i$ and for $s_i>0$,
$$
                s_i w_i=\sum_{v\in L} v(w_i^\top v)/s_i .
$$
Use homogeneity and subadditivity in the direction, which follow from the total variation formula as a supremum against directional derivatives of smooth compactly supported test functions of absolute value at most one. That formula follows by one-dimensional integration by parts on lines and Fubini, approximating the signs of the resulting finite signed measure by such test functions. Equivalently, directional distributional derivatives are measures obtained by integrating the one-dimensional derivatives over perpendicular coordinates, with total variations given by the same integral of the section variations.

Let $D$ be the default decision set. Work separately within each of $P=E\cap D$ and $P=E\setminus D$. Thus $P$ has $\sum_i s_i V_{w_i}(P)\le\widetilde O(1)$ on the ball, and the default decision is constant on $P$. Let $F\subset P$ be the subset where the current choice differs from the default. We will keep both selected children feasible on their respective regions. We process $w_i$ one at a time, shrinking the current ball radius by one per step. At each step we obtain $s_i V_{w_i}(F)\le\widetilde O(1)$ while maintaining the estimates already obtained.

### One modification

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

## Stein estimates on branches

Use $b,n,h,\nu,\mu,P_n$ from [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. This lemma handles near linear dependencies among observed vectors, including vectors computed using earlier maximum masks. It is used in the study of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]].

On the uniform event of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]], consider scalar site functions $X_1,\ldots,X_m$ given by a fixed-format binary tree of tests on $z\in\mathbb R^d$. Each $X_j$ is available at a stage of the tree, with a specified polynomial on each branch by then. Later decisions do not change its formula. One may use a fixed schedule on every path by including ignored tests. Let $A_j:\mathbb R^d\to\mathbb R^{d_j}$ be arbitrary linear maps in fixed dimensions. Write $B_R$ for the open Euclidean ball of radius $R$. Take $R=\operatorname{poly}(b)$ at least $2b$, containing all sample points in $B_{R-1}$, and the enlarged radius $R'$ of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Selecting polynomial branches|Selecting polynomial branches]]. Require the following estimates.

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
Here the variation has the meaning in [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Selecting polynomial branches|Selecting polynomial branches]]. The default set outside the region reached in the original tree can be chosen freely. All estimates hold in every direction $v$ with the indicated uniform constants. It also suffices to consider $v$ in a common linear subspace, with $A_j$ defined there.

Then for arbitrary vectors $u_j$ in the allowed direction space,
$$
 \left|\sum_j P_n\big[(z\cdot u_j) X_j\big]\right|
     \le\widetilde O\left(\sum_j\|A_j u_j\|
            + h \left\|\sum_j u_j X_j\right\|_{2,P_n}\right).        \tag{4}
$$
The last norm uses the Euclidean norm of the vector **after summing** at each site. This is uniform with no restriction on the relative or absolute sizes of the $u_j$. The functions, tree and maps may themselves be chosen from the data subject to the stated conditions, taking sufficiently large fixed formats for the uniform event.

By scaling take the quantity inside the tilde bound on the right to be at most one. Write
$$
              U(z)=\sum_j u_j X_j(z),\qquad M=\|U\|_{2,P_n},
              \qquad L=\sqrt n\,M .
$$
For $M=0$ the empirical expression vanishes. Otherwise $|U|\le L$ at every sample point. Consequently by (2) of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]] the set $\{|U|>L\}$ has $\mu$-probability $\widetilde O(1/n)$.

At each decision take the list of all $u_j$ whose $X_j$ has not yet been supplied. Use (3) and the scaling to bound the variations in the hypothesis of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Selecting polynomial branches|Selecting polynomial branches]]. As polynomials on the leaves use the coordinates of $U/L$ and **all** the $X_j$ divided by a common polylogarithmic bound for their original values. Apply that result. Let $\widetilde X_j$ be the polynomial on the resulting prefix region where $X_j$ is supplied, and $\widetilde U=\sum_j u_j\widetilde X_j$. The following hold on $B_R$.
* The new values have bounds $\widetilde O(1)$ for the $\widetilde X_j$ and $\widetilde O(L)$ for $\widetilde U$.
* The Gaussian measure of the set of changed choices is $\widetilde O(1/n)$.
* The variations in direction $u_j$ of all prefix regions supplying $\widetilde X_j$ are $\widetilde O(1)$.

Where bounds on values hold only almost everywhere, put all values equal to zero on the violating set. This is a fixed-format null set and can be included in the change set. The empirical mass of the change set is $\widetilde O(1/n)$ by (2) of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS|Lemma 50]].

Take a fixed-format Lipschitz function $\zeta$ equal to one on $B_{R-1}$, zero outside $B_{R-1/2}$, and linear in the radial distance between. Then
$$
       |P_n(z\cdot U)-\mu(\zeta z\cdot\widetilde U)|
                         \le\widetilde O(hM).                       \tag{5}
$$
Indeed the changes at sample points cost at most $\widetilde O(L/n)$, and the empirical $L^2$ norm of $\zeta z\cdot\widetilde U$ is $\widetilde O(M)$ by the same count. Apply (3) of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]] with supremum bound $\widetilde O(L)$.

Integrate $\mu(\zeta z\cdot\widetilde U)$ by parts, one $j$ at a time in direction $u_j$, on the prefix regions supplying $\widetilde X_j$. The boundary cost is $\widetilde O(1)$ by the variation bound for these regions and the bound on values of $\widetilde X_j$. Indeed on almost every such line the polynomial on an interval of the region has both limiting values bounded by the same bound, by continuity and Fubini. The Gaussian density is bounded and the cutoff vanishes near the ball boundary. Measure-zero changes have no effect here. For the interior terms where the choices are unchanged, use (1) with the bounded density. On the change set use (2) with Gaussian mass $\widetilde O(1/n)$. Together these cost at most $\widetilde O(1)$ by the scaling. Finally the derivatives on the common cutoff combine to give $\mu(\nabla\zeta\cdot\widetilde U)$, bounded by $\nu L$ by the Gaussian tail, and $L\le n$. This proves (4) under the scaling and hence in general. If the right side vanishes, $M=0$ applies directly.

## Handling comparisons

### Exposure and representation

At a query, retain its input if linearly independent of previous inputs in its orientation, writing $H_t$ for its empirical unit Gram–Schmidt residual if retained. Write
$$
              x_t=\sum_{r\le t,\ r\parallel t}\alpha_{tr}H_r .
$$
In sums a reference to $H_r$, $\alpha_{tr}$ or an innovation indexed by $r$ restricts $r$ to retained calls. Otherwise put $\alpha_{tr}=0$ when unavailable. Retention has no effect on indexing the actual $x_t$ or $Y_t$.

For a retained call expose also the answer $R_t$ to $H_t$. Conditional Gaussian sampling gives
$$
       R_t=g_t^\perp+\sum_{l<t,\ l\perp t}H_l\langle H_t,R_l\rangle ,
       \qquad
       g_t^\perp=g_t^0-\sum_{l<t,\ l\perp t}H_l\langle g_t^0,H_l\rangle,
                                                                    \tag{1}
$$
with $g_t^0$ a fresh independent standard Gaussian column. Indeed the unknown block after projection off both observed spans is still independent Gaussian in orthonormal bases, and all components along previous opposite inputs are determined by transposition. Complete with independent unused columns for skipped calls. These are the original columns of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]], after the initial ones. Each coefficient $\langle g_t^0,H_l\rangle$ above is $\widetilde O(h)$ outside probability $\nu$ by conditional Gaussian tails, where $h=n^{-1/2}$.

The representation sought for all calls simultaneously is
$$
 \begin{split}
 g_t &=g_t^\perp+\sum_{l<t,\ l\perp t}H_l s_{tl},\\
 Y_t &=\sum_{r\le t,\ r\parallel t}\alpha_{tr}g_r
                         +\sum_{r<t,\ r\perp t} b_{tr}x_r,\qquad
 |b_{tr}|\le\widetilde O(1),\qquad |s_{tl}|\le\widetilde O(h).
 \end{split}                                                       \tag{2}
$$
The second sum in $Y_t$ includes skipped calls. Keep all unused Gaussian columns unchanged. These formulas need only hold as identities on the realized data. The scalars sought may depend on the full list, with no computational requirement.

### Hypothesis and conclusion

For a prefix up to and including the input $x_T$, suppose we have (2) through $T-1$ with any fixed powers of $b$ in the bounds. Use the corresponding site columns $z$ of initial normals and $g_r$ (unchanged $g_r^0$ from $T$ on). For $t\le T$ define $A_t$ on directions $u$ supported on the innovation columns by
$$
                   (A_t u)_r=\sum_{q\le r,\ q\parallel r}
                                  \alpha_{rq}u_q,\qquad r<t .       \tag{3}
$$

Require that for each such prefix the inputs $x_t$ through $T$ can be given on the sites by functions $X_t(z)$ satisfying the hypotheses of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]] with maps (3). The stage supplying $X_t$ is before the decisions using answer $t$. Allow initial and global scalar data in the coefficients. Bounds in these hypotheses may depend on the fixed powers in (2) and the size of the site ball, chosen sufficiently large depending on those powers. It suffices that these hypotheses hold along the induction below on the event used in the application.

Then (2) holds outside probability $\nu$ and the exceptions of the hypotheses. All $x_t,Y_t$ have maximum coordinates $\widetilde O(1)$ there. In particular $|\alpha_{tr}|\le\widetilde O(1)$.

### Simultaneous linear system

For a prefix through $T$ the conditions of equality in (2) are equivalent to
$$
 \langle g_l^\perp,x_t\rangle =
       \sum_{r<t,\ r\perp t} b_{tr}\alpha_{rl}
       +\sum_{l<r\le t,\ r\parallel t}\alpha_{tr}s_{rl},
 \qquad t\le T,\quad l<t,\ l\perp t,\quad l\text{ retained}.         \tag{4}
$$
Indeed for $l<r$ opposite, $\langle H_r,R_l\rangle=\langle H_r,g_l^\perp\rangle$ by orthogonality of $H_r$ to the earlier inputs used in the prediction for $R_l$. Also $g_l^\perp$ kills the inputs opposite to $l$ before $l$. Substitute (1) in $Y_t=\sum_r\alpha_{tr}R_r$ and collect coefficients of the $H_l$.

Assume the result through $T-1$, starting with the empty system. With those shifts form $z$ as above. These changes of columns fit (1) of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]] by the projection tail bound. We use the empirical estimates uniformly, so no predictability of the chosen scalars $s$ is required.

Take any dual test $\theta_{tl}$ on (4). For each $t$ put $u_{t,l}=\theta_{tl}$ at the indicated indices. For each retained $l$ also fill in $u_{t,l}$ at retained $t<l$ opposite to $l$, so that
$$
               \sum_{t\le T,\ t\parallel r}\alpha_{tr}u_{t,l}=0
                    \quad(r<l,\ r\perp l,\ r\text{ retained}).
$$
This is possible by triangular solution on the retained principal block with nonzero pivots. All other entries vanish. These extra entries may be arbitrarily large. They have no effect on $A_t u_t$ for their own $t$. Hence $\sum_t\|A_t u_t\|$ is at most the sum of absolute coefficients on the $b$ variables in the test, since an earlier row $r<t$ contributes precisely $\sum_{l<t}\alpha_{rl}\theta_{tl}$ when $r\perp t$ and zero otherwise.

Put $U_l=\sum_t u_{t,l}x_t$. The vector is orthogonal to all preceding $H_r$ opposite to $l$, by construction, and belongs to the span of the $H_r$ opposite to $l$. Thus
$$
  \left(\sum_l\|U_l\|_2^2\right)^{1/2}
      =\left(\sum_{l<r\le T,\ l\perp r}
                \left|\sum_{t\ge r}\alpha_{tr}\theta_{tl}\right|^2
        \right)^{1/2}
$$
where $l,r$ are retained and undefined test entries are zero. The right side is the Euclidean norm of the coefficients on the $s$ variables. Moreover
$$
             \sum_{t,l}\theta_{tl}\langle g_l^\perp,x_t\rangle
                         =\sum_l\langle g_l,U_l\rangle.
$$
Indeed the added entries contribute zero against $g_l^\perp$, and $U_l$ is orthogonal to the shift along the preceding opposite span.

Apply (4) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]]. It bounds the absolute test of the left side of (4) here by a fixed polylogarithm times the sum of absolute $b$ coefficients plus $h$ times the sum of absolute $s$ coefficients, with the same polylogarithm. This holds for every test. Separation from the compact convex linear image of the corresponding box is therefore impossible. This supplies a solution of (4), allowing **all** preceding $b,s$ to change. The empirical inputs and answers themselves never change.

The input bound in the hypothesis gives the maximum and $\alpha$ bounds. Each shifted column has polylogarithmic maximum by the site box estimate, so (2) gives the answer bound as well. This completes the induction. All powers used in the uniform events and all formats can be fixed successively in advance, since each induction step starts from preceding fixed powers and the number of steps is fixed.

## Continuous queries after comparisons

Take a fixed prefix of calls satisfying the hypotheses of “Handling comparisons”. Assume the same site hypotheses through the end of the prefix after (2) there is obtained, for every fixed sufficiently large polylogarithmic ball, including all further site outputs of this prefix that are used later. For such a final output use the map (3) there with all prefix rows. Assume polynomial coefficients on branches bounded by $n^{O(1)}$. Take a common fixed-format tree. Write $h=n^{-1/2}$.

Append a fixed number of adaptive calls, still to the independent original normalized Gaussian matrices. Between these calls allow tame site functions of previously available site values and of globally frozen scalars with polylogarithmic bounds. A tame function here has polynomial growth and polynomial Lipschitz bounds on boxes, with fixed bounds, as in [[EMPIRICAL_STABILITY]]. This includes Gaussian integrations of tame functions with fixed numbers of Gaussian arguments. Scalar averages of site values are allowed and bounded along the induction.

Except on probability $\nu$ and the exceptions of the hypotheses, all further inputs, outputs and site values have polylogarithmically bounded maxima. No conditioning assumption on the pivots for the appended queries is needed.

### Site representatives

Use (1) of “Handling comparisons” throughout. Take the columns $g_l$ supplied by (2) there for the prefix, and keep the original $g_l^0$ unchanged thereafter. We prove by induction that all the new calls satisfy (2) to error $\widetilde O(h)$ in empirical $L^2$ in the answer formula, with those columns and possibly new bounded $b_{tr}$ for the additional rows. Indeed for the new $g_t$ one can take $s_{tl}=\langle g_t^0,H_l\rangle$, which has the required bound. The representation of the prefix is left unchanged.

Freeze the actual global scalars, the actual $\alpha$'s and these $b_{tr}$ as found. Form site functions using (2) **without** the errors throughout and inserting the resulting site values into the tame functions. All functions thus formed on polylogarithmic boxes are bounded by polylogarithms.
On the actual sites these give empirical $L^2$ errors $\widetilde O(h)$ by induction. In fact such an error implies a polylogarithmic maximum error by multiplying by $\sqrt n$, so the tame functions cost only polylogarithmic factors by the local Lipschitz bounds. Each new actual input therefore has polylogarithmic empirical $L^2$ norm and so do its expansion coefficients. This explains these bounds at each step before proving the new answer formula.

Let $X$ be the site representative of the next input $x_t$, and take the map $A_t$ of (3) there. On any fixed sufficiently large ball of polylogarithmic radius $R$, in innovation directions $v$,
$$
                      V_v(X;B_R)\le\widetilde O(\|A_t v\|).          \tag{1}
$$
Indeed for any preceding input or used site output of the prefix this follows from (1) and (3) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]] and the bound on prefix values. Use the interior derivative and the bounded jump size on the sections, with the variation of each decision controlling the number of changes. Each preceding raw noise term $\sum_q\alpha_{rq}g_q$ has directional derivative $(A_t v)_r$. The remaining operations act by polylogarithmically Lipschitz maps on these bounded values, hence preserve the bound on total variation by the triangle inequality on sections.

For each earlier retained $l$ we have
$$
       \langle g_l,x_t\rangle
          =\mathbb E_\mu [\zeta(z)z_l X(z)]+\widetilde O(h),         \tag{2}
$$
where $z_l$ denotes the corresponding innovation coordinate and $\zeta$ is the ball cutoff of [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]]. Choose the ball with all sample points in $B_{R-1}$. First use the error on the input. For the empirical comparison apply the fixed-function corollary of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]], summing over the fixed-format prefix regions. On each region the prefix supplied values are polynomials with polynomially bounded coefficients.
Clip their values to fixed sufficiently large polylogarithmic bounds before the subsequent tame functions, harmless on their actual regions. On the boxes this gives polynomial Lipschitz bounds in all site coordinates and all frozen coefficients and polylogarithmic bounds on values, as needed. All uniform estimates are available for (2) even if the prefix representation depends on the realization.

### Prediction in the opposite span

Restrict now to innovation directions supported on earlier retained $l\perp t$. Call the vector of left sides of (2) $w$. Integration by parts on lines using (1), as in [[ADAPTIVE_QUERIES_WITH_COMPARISONS#Stein estimates on branches|Stein estimates on branches]], gives
$$
              |v^\top w|\le\widetilde O(\|A_t v\|+h|v|).
$$
The cutoff term is at most $\nu|v|$ by the tail bound, using $R\ge 2b$. In the restricted map $A_t$, only rows $r<t$ opposite to $t$ can contribute. By separation from a sum of two Euclidean balls, one mapped by the transpose of that restricted map, there exist $|b_{tr}|\le\widetilde O(1)$ such that
$$
              w_l=\sum_{r<t,\ r\perp t} b_{tr}\alpha_{rl}
                                      +\widetilde O(h)
                 \qquad(l<t,\ l\perp t,\ l\text{ retained}).
$$
Replacing $g_l$ by $g_l^\perp$ costs $\widetilde O(h)$ by the bounded input norm. Also all terms $\alpha_{tr}s_{rl}$ are of that order. This proves (4) of “Handling comparisons” to error $\widetilde O(h)$ for the new $t$. The error is in coefficients on orthonormal $H_l$ and gives exactly the required empirical $L^2$ accuracy in the new answer formula. This completes the induction.

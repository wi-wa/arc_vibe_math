# STATEMENT

**Lemma 53.** This lemma for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] gives bounds even for nearly dependent queries, with comparisons in their site inputs. There is no quantitative condition on the angle made by a new query with previous ones. Use the notation of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]]. Use $\langle v,w\rangle=n^{-1}v^\top w$ and $\|v\|_2^2=\langle v,v\rangle$. All lists have fixed length. "Outside probability $\nu$" means the failure probability is $O_D(n^{-D})$ for every fixed $D$.

Use independent Gaussian matrices with iid $N(0,1/n)$ entries. Query them by adaptive vector inputs $x_t$, with answers $Y_t$, allowing reuse in either orientation. Write $r\parallel t$ for the same matrix and same orientation, $r\perp t$ for the same matrix and opposite orientation. Include initial columns of iid standard normals independent of the matrices. The inputs use only the preceding information. It suffices to treat fixed schedules.

# PROOF

## Exposure and representation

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

## Hypothesis and conclusion

For a prefix up to and including the input $x_T$, suppose we have (2) through $T-1$ with any fixed powers of $b$ in the bounds. Use the corresponding site columns $z$ of initial normals and $g_r$ (unchanged $g_r^0$ from $T$ on). For $t\le T$ define $A_t$ on directions $u$ supported on the innovation columns by
$$
                   (A_t u)_r=\sum_{q\le r,\ q\parallel r}
                                  \alpha_{rq}u_q,\qquad r<t .       \tag{3}
$$

Require that for each such prefix the inputs $x_t$ through $T$ can be given on the sites by functions $X_t(z)$ satisfying the hypotheses of [[EMPIRICAL_STEIN_ON_BRANCHES]] with maps (3). The stage supplying $X_t$ is before the decisions using answer $t$. Allow initial and global scalar data in the coefficients. Bounds in these hypotheses may depend on the fixed powers in (2) and the size of the site ball, chosen sufficiently large depending on those powers. It suffices that these hypotheses hold along the induction below on the event used in the application.

Then (2) holds outside probability $\nu$ and the exceptions of the hypotheses. All $x_t,Y_t$ have maximum coordinates $\widetilde O(1)$ there. In particular $|\alpha_{tr}|\le\widetilde O(1)$.

## Simultaneous linear system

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

Apply (4) of [[EMPIRICAL_STEIN_ON_BRANCHES]]. It bounds the absolute test of the left side of (4) here by a fixed polylogarithm times the sum of absolute $b$ coefficients plus $h$ times the sum of absolute $s$ coefficients, with the same polylogarithm. This holds for every test. Separation from the compact convex linear image of the corresponding box is therefore impossible. This supplies a solution of (4), allowing **all** preceding $b,s$ to change. The empirical inputs and answers themselves never change.

The input bound in the hypothesis gives the maximum and $\alpha$ bounds. Each shifted column has polylogarithmic maximum by the site box estimate, so (2) gives the answer bound as well. This completes the induction. All powers used in the uniform events and all formats can be fixed successively in advance, since each induction step starts from preceding fixed powers and the number of steps is fixed.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

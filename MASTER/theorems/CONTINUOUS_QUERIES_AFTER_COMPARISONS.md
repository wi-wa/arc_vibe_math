# STATEMENT

Use [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] with a fixed prefix of calls satisfying its hypotheses. Assume the same site hypotheses through the end of the prefix after (2) there is obtained, for every fixed sufficiently large polylogarithmic ball, including all further site outputs of this prefix that are used later. For such a final output use the map (3) there with all prefix rows. Assume polynomial coefficients on branches bounded by $n^{O(1)}$. Take a common fixed-format tree. Write $h=n^{-1/2}$.

Append a fixed number of adaptive calls, still to the independent original normalized Gaussian matrices. Between these calls allow tame site functions of previously available site values and of globally frozen scalars with polylogarithmic bounds. A tame function here has polynomial growth and polynomial Lipschitz bounds on boxes, with fixed bounds, as in [[EMPIRICAL_STABILITY]]. This includes Gaussian integrations of tame functions with fixed numbers of Gaussian arguments. Scalar averages of site values are allowed and bounded along the induction.

**Lemma 54.** Except on probability $\nu$ and the exceptions of the hypotheses, all further inputs, outputs and site values have polylogarithmically bounded maxima. No conditioning assumption on the pivots for the appended queries is needed.

# PROOF

## Site representatives

Use (1) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] throughout. Take the columns $g_l$ supplied by (2) there for the prefix, and keep the original $g_l^0$ unchanged thereafter. We prove by induction that all the new calls satisfy (2) to error $\widetilde O(h)$ in empirical $L^2$ in the answer formula, with those columns and possibly new bounded $b_{tr}$ for the additional rows. Indeed for the new $g_t$ one can take $s_{tl}=\langle g_t^0,H_l\rangle$, which has the required bound. The representation of the prefix is left unchanged.

Freeze the actual global scalars, the actual $\alpha$'s and these $b_{tr}$ as found. Form site functions using (2) **without** the errors throughout and inserting the resulting site values into the tame functions. All functions thus formed on polylogarithmic boxes are bounded by polylogarithms.
On the actual sites these give empirical $L^2$ errors $\widetilde O(h)$ by induction. In fact such an error implies a polylogarithmic maximum error by multiplying by $\sqrt n$, so the tame functions cost only polylogarithmic factors by the local Lipschitz bounds. Each new actual input therefore has polylogarithmic empirical $L^2$ norm and so do its expansion coefficients. This explains these bounds at each step before proving the new answer formula.

Let $X$ be the site representative of the next input $x_t$, and take the map $A_t$ of (3) there. On any fixed sufficiently large ball of polylogarithmic radius $R$, in innovation directions $v$,
$$
                      V_v(X;B_R)\le\widetilde O(\|A_t v\|).          \tag{1}
$$
Indeed for any preceding input or used site output of the prefix this follows from (1) and (3) of [[EMPIRICAL_STEIN_ON_BRANCHES]] and the bound on prefix values. Use the interior derivative and the bounded jump size on the sections, with the variation of each decision controlling the number of changes. Each preceding raw noise term $\sum_q\alpha_{rq}g_q$ has directional derivative $(A_t v)_r$. The remaining operations act by polylogarithmically Lipschitz maps on these bounded values, hence preserve the bound on total variation by the triangle inequality on sections.

For each earlier retained $l$ we have
$$
       \langle g_l,x_t\rangle
          =\mathbb E_\mu [\zeta(z)z_l X(z)]+\widetilde O(h),         \tag{2}
$$
where $z_l$ denotes the corresponding innovation coordinate and $\zeta$ is the ball cutoff of [[EMPIRICAL_STEIN_ON_BRANCHES]]. Choose the ball with all sample points in $B_{R-1}$. First use the error on the input. For the empirical comparison apply the fixed-function corollary of [[EMPIRICAL_LAWS_WITH_PREDICTABLE_SHIFTS]], summing over the fixed-format prefix regions. On each region the prefix supplied values are polynomials with polynomially bounded coefficients.
Clip their values to fixed sufficiently large polylogarithmic bounds before the subsequent tame functions, harmless on their actual regions. On the boxes this gives polynomial Lipschitz bounds in all site coordinates and all frozen coefficients and polylogarithmic bounds on values, as needed. All uniform estimates are available for (2) even if the prefix representation depends on the realization.

## Prediction in the opposite span

Restrict now to innovation directions supported on earlier retained $l\perp t$. Call the vector of left sides of (2) $w$. Integration by parts on lines using (1), as in [[EMPIRICAL_STEIN_ON_BRANCHES]], gives
$$
              |v^\top w|\le\widetilde O(\|A_t v\|+h|v|).
$$
The cutoff term is at most $\nu|v|$ by the tail bound, using $R\ge 2b$. In the restricted map $A_t$, only rows $r<t$ opposite to $t$ can contribute. By separation from a sum of two Euclidean balls, one mapped by the transpose of that restricted map, there exist $|b_{tr}|\le\widetilde O(1)$ such that
$$
              w_l=\sum_{r<t,\ r\perp t} b_{tr}\alpha_{rl}
                                      +\widetilde O(h)
                 \qquad(l<t,\ l\perp t,\ l\text{ retained}).
$$
Replacing $g_l$ by $g_l^\perp$ costs $\widetilde O(h)$ by the bounded input norm. Also all terms $\alpha_{tr}s_{rl}$ are of that order. This proves (4) of [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] to error $\widetilde O(h)$ for the new $t$. The error is in coefficients on orthonormal $H_l$ and gives exactly the required empirical $L^2$ accuracy in the new answer formula. This completes the induction.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

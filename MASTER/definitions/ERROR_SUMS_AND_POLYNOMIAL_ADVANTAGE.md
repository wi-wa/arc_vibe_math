# Error sums and polynomial advantage

A [[EXPLAINER|pair]] for $A$ has a **bounded error sum** if

$$
\sup_N\sum_{m\ge1}a_{N,m}<\infty.
$$

It has a **sublogarithmic error sum** if there are $K$ and $\delta>0$ such that for all $N$ and all $M\ge1$,

$$
\sum_{m=1}^M a_{N,m}\le K(1+\ln M)^{1-\delta}.
$$

It has **polynomial advantage up to $N^r$** if for some $c,\gamma>0$ and $K$, for every $N$ and $1\le m\le N^r$,

$$
G_{N,m}\ge\frac{c\min(N,m)^\gamma}{(1+\ln N)^K}.
$$

For a [[ANALYSER_AND_UNIVERSAL_PAIR|universal pair]] the first two conditions use $a_m(C)$ and common constants for all staged processes.

# RELATION TO MOTIVATION

Sampling has error $V_N/m$, giving logarithmic partial sums. [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC]] asks for bounded sums. A sublogarithmic sum improves the logarithmic exponent. Polynomial advantage compares individual budgets. [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] and [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]] obtain this by batching, motivating the stronger [[MECHANISTIC_TO_ORDER_K|order criterion]].

[[REPLICATION_ACROSS_BUDGETS|Theorem 41]] compares successive budget levels without using the target mean in the test. For a positive noise scale, a relative sum bound means that the same right side is multiplied by $V_N$ throughout.

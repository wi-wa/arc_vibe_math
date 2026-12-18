# STATEMENT

**Theorem 11.** Let $A\in\mathcal A^\circ_{\rm wide}$ and let $v$ be a vector computed in inference in exact arithmetic on the discrete inputs ([[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]]). Either there is $c>0$ such that with probability tending to one at least $cN$ entries have absolute value at least $c$, or $\Pr(v=0)\to1$.

# PROOF

A scalar output cannot feed another instruction. Up to $v$ the program uses Gaussian vectors, continuous entrywise maps of polynomial growth and normalised matrix calls $M,M^\top$. First take real matrices of entry variance $1/N$.

Keep a list $g^1,\ldots,g^a$ containing original vector draws and retained responses. Represent every vector by $v_i=\psi(g_i^1,\ldots,g_i^a)$ for a continuous function of polynomial growth independent of $N$. At $Mu$ compare the representing function of $u$ with retained input functions for this matrix and orientation, ignoring newer variables in older functions. If in their linear span as functions on $\mathbb R^a$, use the identical combination of responses. Otherwise retain the query and append its answer. Treat transpose queries separately. These finitely many identities hold on arbitrary numerical inputs.

Inductively the empirical coordinate law converges in probability against every fixed continuous polynomial-growth test to a full-support law with all moments finite. For initial draws this is the law of large numbers. At a retained forward query let $U,V$ contain the earlier forward and transpose inputs, $Y=MU,Z=M^\top V$ and $P_U,P_V$ be span projections. The normalised Gram matrices for $U,V,[U,u]$ converge to positive definite limits because independent continuous functions remain independent under full support. Work on the high-probability invertibility event, interpreting empty terms as zero.

Conditional on past reveals, with $u_\perp=(I-P_U)u$ and fresh standard Gaussian $\xi$,

$$
Mu=Y(U^\top U)^{-1}U^\top u+
V(V^\top V)^{-1}Z^\top u_\perp+
\frac{\|u_\perp\|}{\sqrt N}(I-P_V)\xi
$$

in law. The blocks $MP_U$ and $P_VM(I-P_U)$ are determined, leaving an independent projected Gaussian block. Each next query is fixed by history. This also covers interleaved matrices and transpose calls after swapping sides.

The first two coefficient vectors converge to constants by empirical moments. The Schur complement of the augmented Gram matrix makes the last scale converge to a positive constant. Coefficients of $P_V\xi$ in $V$ have conditional covariance $(V^\top V)^{-1}$ and vanish in probability. Appending $\xi$ gives the product limit by conditional averaging, since the conditional variance of a test average is bounded by $O(1/N)$ times a tight empirical polynomial moment. Uniform continuity on compact sets and truncation with higher moments justify replacing coefficients by their limits. The new coordinate is a continuous function of the previous ones plus independent nondegenerate Gaussian noise, preserving full support.

If $\psi$ vanishes identically, the identities already give exact zero on discrete inputs. Otherwise a bounded continuous test supported where $|\psi|>2a_0$ has positive limiting average for some $a_0>0$. With high probability a fixed fraction of coordinates exceed $2a_0$ in magnitude. Couple the draws to $\gamma_b$ as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Fixed-depth operations amplify maximum error by $N^{O(1)}$, so every coordinate differs by less than $a_0$ with high probability. Choose $c$ smaller than both $a_0$ and that fraction.

# RELATION TO MOTIVATION

A sharp selection needs a small nonzero window scale. The result excludes a uniformly small nonzero vector but leaves open isolating individual small coordinates. See [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] and [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]].

Below the critical rate of [[CLASSES|Definition 19]], training keeps the dichotomy for losses without a maximum ([[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]]). One step at the critical rate makes a small vector with a common random factor ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]).

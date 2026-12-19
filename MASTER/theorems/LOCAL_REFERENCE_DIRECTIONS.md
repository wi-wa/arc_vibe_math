# STATEMENT

**Lemma 44.** This criterion for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] uses centered site estimates with independent reference inputs. A direction can be a function of responses at many earlier calls with no new factor independent of those responses. Use the notation and preparation conventions of [[DENSE_FEEDBACK_WITH_SITE_DATA]], including public data $\Theta$, independent standard Gaussian matrices $G$ of dimension $n'=n+O(1)$, $n=N$, clipped output $F$, independent simulation, $\nu$ and $\widetilde O$.

# PROOF

## Criterion

Use the queries of [[ADAPTIVE_GAUSSIAN_QUERIES]], ignoring the independent padding as in (4) of [[PERMUTATION_AVERAGED_QUERIES]]. Assume the following conditions.

* The transfers to $\Theta,G$ and from $m_F$ and $V$ to the target and variance are as in [[DENSE_FEEDBACK_WITH_SITE_DATA]], with $t_I=\Omega(n^2)$. For order zero require public preparation in $\widetilde O(n^2)$. The smoothing estimate (2) of [[PERMUTATION_AVERAGED_QUERIES]] holds.
* Given the public data the independent simulation takes $\widetilde O(n)$ work. For any fixed accuracy exponent we have the finite transcript implementation of [[DENSE_FEEDBACK_WITH_SITE_DATA]] to that accuracy, with external scalars, allowing a separate independent output draw, and independent site blocks $X_i$. Block $i$ includes the independent response coordinates $y_{t,i}$ for every query $t$. For each potential transcript $a$ there are local versions $U_{t,i}(X_i,a)$ of $\sqrt n\,u_{t,i}$ bounded by $\operatorname{poly}(b)$. On actual draws the stated approximation includes directions and responses. Exceptional probabilities may be $\nu$ or any required fixed inverse power.
* There are reference functions $h_{t,i}(X_i)$, depending also on the public data but independent of the transcript and external draws. They are bounded by $\operatorname{poly}(b)$, have negligible mean, and use no response at or after $t$. For all potential transcripts and all local draws,
$$
          |U_{t,i}(X_i,a)-h_{t,i}(X_i)|\le p_i,\qquad
                  \sum_i p_i^2\le \operatorname{poly}(b).             \tag{1}
$$
The profile can depend on public data. These conditions are required on good public data with exceptional probability $\nu$ or any required fixed inverse power. All fixed moments at one site of the joint list of $h_{t,i},y_{t,i}$ can be supplied to negligible error in $\operatorname{poly}(b)$ work. Reference functions can employ guard bits beyond the precision of the transcript.
* In the exact independent simulation the direction overlaps obey (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]]. This follows, for instance, if the exact counterparts of (1) hold on actual draws except with probability $\nu$, with the same independent centered reference site law and truncation to Gaussian boxes. Indeed apply concentration for bounded independent variables to $\sum_i h_{t,i}\widehat h_{t,i}$ in two independent runs given $\Theta$, and bound the cross terms by Cauchy–Schwarz.

All costs include printing, and the comparisons of implementations hold for the independently rounded public data as in [[DENSE_FEEDBACK_WITH_SITE_DATA]].

**Theorem.** Under these conditions there are pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every integer $k\ge0$, with the stated preparation budget at that order. The result preserves advice-freeness of preparation.

## Proof

Use the Hermite cutoff and coefficient identity of [[DENSE_FEEDBACK_WITH_SITE_DATA]]. Use its notation for an assignment of the $e>0$ occurrences, an exact partition $\tau$ of the endpoints and site marks $g_{ia}$ in its (5), writing $a$ in a vertex subscript for a vertex of $\tau$. Let $g^0_{ia}$ be the mark with every tail replaced by $h_{t,i}$, and put $\mu^0_{ia}=\mathbb E g^0_{ia}$. These means only depend on the public data. Use a fixed common dyadic approximation for all samples. At every site, even with all transcript values fixed,
$$
                     |g_{ia}-g^0_{ia}|\le \operatorname{poly}(b)p_i .
$$
Here product and Hermite evaluation can use exact dyadic arithmetic on the separate factors. The response factors use local seed coordinates directly. A negligible numerical error in this inequality is harmless.

Apply [[CENTERED_SITE_MARKS]] to $g^0$ as centered types, and to $g-g^0$ as uncentered types, using the same scalar and frequency. The second part of each estimated factor is bounded by a constant times its local bound, by (8) and (10) there, including flagged sites. By multilinearity on distinct labels the resulting estimate has the prescribed expectations with multiplier $F-F'$ from (6) of [[DENSE_FEEDBACK_WITH_SITE_DATA]]. For each vertex its unary vector is
$$
                   w_a=\mu^0_a+q_a,\qquad \|q_a\|_2\le\operatorname{poly}(b).
                                                                    \tag{2}
$$
Both vectors on the right and the scalar from the panel calculation are bounded by $\operatorname{poly}(b)$ entrywise.

For a leaf or for the vertex with a specified latest assigned head, $\mu^0_a$ is negligible. At an outgoing leaf this is centering of $h$, and at an incoming leaf it is the zero mean of the Hermite polynomial. At the specified vertex the Hermite in the latest independent response has positive degree and the remaining factors are independent of it. Put the whole $w_a$ in the second term at such vertices. Expand (2) at every other vertex. Call a vertex marked if we use the second term.

Apply inclusion-exclusion for distinctness. In each resulting unrestricted graph mark a merged vertex if it contains any mark. A marked weight has squared norm at most $\operatorname{poly}(b)$, and an unmarked weight is **the same vector in all samples**, depending only on public data. Every leaf is marked, since merging two or more vertices cannot produce a leaf before Wick contractions. There is at least one mark. With $v$ vertices and $z$ marks, put $s=e-v+z$. Consequently
$$
     s\ge 1+\lfloor x/2\rfloor,\qquad
     x=\sum_a(\deg a-2)_+=2(e-v)+l ,
$$
where $l$ counts leaves. Indeed $z\ge\max(1,l)$. The squared norm estimate (8) of [[DENSE_FEEDBACK_WITH_SITE_DATA]] is $\widetilde O(V_*n^{-s})$ up to any required error. This gives $V_*=O(V_N)$ by the same cutoff and total variance argument there, including when $k=0$.

Omit terms with $s>k$. Use $n^{k+1-s}$ samples of every term with $s\le k$, and $n^{k+1}$ independent simulations of the constant term. For $s\ge2$ each sample costs $\widetilde O(n^{s+1})$. At $s=1$ we show that Wick evaluations need only a common $\widetilde O(n^3)$ preparation and $\widetilde O(n^2)$ per sample. This case arises only for $k\ge1$.

If $s=1$, then $x=2-2z+l\le 2-z$. Thus $z\le2$ and $x\le1$. Expand Wick pairings as in [[MOVING_VERTEX_WEIGHTS]], with unary vectors multiplied upon identification. In the ordinary graphs, trees cost $O(n^2)$ per sample and cycles with all but one weight fixed can be evaluated by precomputing the diagonal of the product around the cycle, excluding that weight. This costs $O(n^3)$ once and $O(n)$ for each inner product.
* For $z=2$ there is no excess, both marks are leaves, and they remain leaves or isolated whenever they occur in reduced graphs. Indeed deleting paired incidences and identifying a marked degree-one label with a label of degree at most two leaves degree at most one. Thus cycles have fixed weights.
* For $z=1$ at most one vertex is variable. If it started on a graph of excess zero the cycle calculation suffices. With excess one it started at the unique leaf. A pairing that identifies a marked leaf with a degree-three vertex can raise its degree to two, but then consumes the only excess, leaving none. This follows by removing the paired incidences one end at a time as in [[MOVING_VERTEX_WEIGHTS]]. Otherwise, while excess one persists, the mark can only be at a leaf or an isolated vertex. Thus in a cycle with an attached path only the path can have variable weights. Its message is an arbitrary vector at the attachment, handled by the precomputed diagonal. Deleting loops and combining parallel edges can only lower degrees.

This proves the required cost. All common preparation is on identical rounded public data and the same completed matrices, independently of the coefficient simulations. The error calculation, rounding, clipping and budget conventions of [[DENSE_FEEDBACK_WITH_SITE_DATA]] now apply, including at order zero where only the constant term is computed. This proves the theorem.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

# STATEMENT

**Lemma 36.** This is a circuit lemma for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. Use the sum $W(H)$, matrix names, ordering of indices and vertex weights of [[WICK_SUMS_ON_GRAPHS]]. The matrices stay fixed while the vertex weights vary over a list of configurations. We work over the rationals with polylogarithmic bit dyadics. Tildes allow fixed polylogarithms of $n$ in circuit cost and printing time. Fix the graph, with no isolated vertices, and put
$$
                     x(H)=\sum_a(\deg a-2)_+
$$
using multiplicities and counting loops twice.

# PROOF

## Bounds

For $s=1+\lfloor x(H)/2\rfloor$, a single exact evaluation of $W(H)$ costs
$\widetilde O(n^{\max(3,s+1)})$.

If $s=1$, consider $q\ge1$ configurations, with weights supplied in the chosen order. Let $U$ bound the total number of changes of individual weight coordinates from one configuration to the next, summed over vertices. Then, for any fixed $\epsilon>0$, all $q$ evaluations together cost
$$
               \widetilde O\left(q n^2+
                       (n+U)n^{5/4+\epsilon}\right).                \tag{1}
$$
The sizes $q,U$ have fixed polynomial bounds. The circuit uses a prescribed upper bound on $U$ and may signal failure if that bound is exceeded. It can first put configurations in order by supplied keys within the same bound.

## Graph reduction

Expand the Wick products in the first display of [[WICK_SUMS_ON_GRAPHS]]. Each partial pairing of edges of matching matrix name contributes with sign $(-1)^{\#\text{pairs}}$. Identify the two entries in each pair, deleting the paired edges and identifying their endpoints in the corresponding positions. Multiply the unary weights on each resulting class, and sum the weights of resulting isolated vertices separately. This is an identity of polynomials, including at nongeneric matrix values.

By the contraction argument of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]], these operations do not increase $x(H)$. In detail, each time two distinct vertices are identified at one end of a pair, their combined remaining degree has lost at least two incidences from that end. The two incidences used at the other end are disjoint even for loops. One can first remove and account for the two incidences at each end in turn, including when the two vertices were already identified. The inequality is
$$
            (d_1+d_2-4)_+\le(d_1-2)_++(d_2-2)_+.
$$
Absorb loops into the unary factors, and combine parallel edges on the same two vertices by pointwise multiplication, transposing when necessary. Degrees can only decrease. The resulting simple graph has unary weights with at most $U$ coordinate changes in all, since all updated classes are disjoint and the edge matrices are fixed.

In each connected component the cycle rank $r$ (edge count minus vertex count plus one) is at most $s$. To evaluate a single configuration, for $r>2$ fix one endpoint of each of $r-2$ non-tree edges, in at most $n^{r-2}$ settings. The remaining cycle rank is at most two. Eliminate vertices of degree at most two by summing their labels at every setting of their neighbours, charging at most $O(n^3)$ per vertex. Such a vertex always exists, since minimum degree three in a simple graph gives cycle rank at least three. Combining parallel factors and absorbing unary terms keeps the graph simple, and each elimination preserves or decreases cycle rank. This proves the single-configuration bound.

## The case $s=1$

Here $x(H)\le1$, also in the reduced graph. Tree contributions cost $O(n^2)$ per configuration by messages from the leaves. The remaining components are simple cycles, possibly with one path attached to just one vertex. Indeed a graph of this excess has at most one degree-three vertex and none of higher degree. For each cycle number its vertices in cyclic order starting at $0$, which is the attachment point if present. Apply the tree calculation to the path for each configuration, producing a vector of weights for vertex $0$. No bound on changes of this vector is needed.

Write $D_i$ for a diagonal matrix of the unary weights at vertex $i$ of the cycle, $M_i$ for the edge matrix from $i$ to $i+1$ in cyclic order and $l$ for the cycle length. It remains to provide for each configuration the diagonal of
$$
                      K_{00}=M_0 D_1 M_1\cdots D_{l-1}M_{l-1}.
$$
Its inner product with the weights at $0$ gives the cycle contribution. For $a\ne b$ write $K_{ab}$ for the arc product starting with $M_a$ and ending with $M_{b-1}$, including the intervening diagonals but neither endpoint weight. All arcs follow the same cyclic order. Only the arc from $0$ to itself uses the whole cycle.

Collect changes to the diagonals other than $D_0$ into a consecutive list of at most $U$ events by comparing adjacent configurations, taking prefix counts and routing. Record at which cumulative count each answer is wanted, including count zero. Pad to a fixed capacity with zero changes. A change specifies its position and the difference of its new and old values. We compute the desired diagonal at every cumulative count, and then route requested values back to the configurations.

Partition the events into intervals of at most $n$, using at least one interval. At the start of each interval obtain the current weights and form all the arc products by square matrix multiplication. This costs $O_\epsilon(n^{9/4+\epsilon})$ per interval by [[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.md|the square exponent theorem]] and the fixed rational block recursion of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER]]. Use a balanced binary subdivision of the interval down to individual events.

For a subinterval of length at most $h$ keep at each nonzero vertex $a$ the set $E_a$ of labels changed there in the subinterval, padded to capacity $h$. At $0$ use $E_0=[n]$. At the start of the subinterval store the restrictions of $K_{ab}$ to $E_a\times E_b$ for $a\ne b$ and the diagonal of $K_{00}$. The left child needs only restrictions of these tables. For the right child form the changes $\Delta D_i$ accumulated over the left child. Expand each new arc product using the old diagonals and $\Delta D_i$. Besides the unchanged term, each summand has the form
$$
       K_{a i_1}\Delta D_{i_1} K_{i_1 i_2}\cdots
                      \Delta D_{i_r} K_{i_r b},
$$
for a nonempty subsequence of the interior vertices of that arc. The old tables suffice since the changed labels belong to the appropriate sets $E_{i_j}$. When $0$ is an interior vertex it need never be chosen in the subsequence. For $a=b=0$ take only the diagonal of the resulting product. A single event uses the same update to get the diagonal after the event.

All inner dimensions in this formula are at most $h$. If both endpoint dimensions are $n$, form a product of shape $n$ by $h$ times a chain of $h$ by $h$ matrices, then use $n$ dot products for the diagonal. With just one endpoint at $0$, use the same blocking at that end. Thus for $1\le h\le n$ all operations at a node cost $\widetilde O_\epsilon(n h^{5/4+\epsilon})$, by splitting into square products of side at most $h$. The bound includes constructing the changed sets and accumulated differences by sorting, scans and restriction of the stored tables. Summing over a level, then over levels, costs $\widetilde O_\epsilon(n^{9/4+\epsilon})$ per initial interval. Configurations, routing and the other components give (1).

All large loops have fixed capacities. Records with repeated addresses can be read in batches by sorting requests together with source records, propagating along equal addresses and sorting back as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Initial weights at interval boundaries can likewise be found by merging last-write records and queries. The event updates are identities between products of a fixed number of dyadic factors. One may take a common dyadic precision for the original data, carry exact scaled integers at each homogeneous product degree, and keep the corresponding bit lengths for sums. At every node the true stored tables are subproducts of a fixed number of matrices with current weights, so the bit lengths remain polylogarithmic even through the recursion. At each matrix multiplication the rational block routine can return the exact dyadics. This justifies the uniform Boolean bounds.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

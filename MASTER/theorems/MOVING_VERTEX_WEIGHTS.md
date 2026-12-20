# STATEMENT

**Lemma 36.** This is a circuit lemma for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. Use the sum $W(H)$, matrix names, ordering of indices and vertex weights of [[MOVING_VERTEX_WEIGHTS#Wick sums on graphs|Wick sums on graphs]]. The matrices stay fixed while the vertex weights vary over a list of configurations. We work over the rationals with polylogarithmic bit dyadics. Tildes allow fixed polylogarithms of $n$ in circuit cost and printing time. Fix the graph, with no isolated vertices, and put
$$
                     x(H)=\sum_a(\deg a-2)_+
$$
using multiplicities and counting loops twice.

# PROOF

## Wick sums on graphs

This contraction result for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] permits arbitrarily many edges incident to a fixed label. Directly expanding all the pairings of a Wick product can produce much harder graphs. We evaluate a sum that enforces distinctness only in selected neighbourhoods, then subtract its lower-degree Gaussian terms recursively.

Let $H$ be a fixed directed multigraph with $v$ vertices, none isolated. An edge has a matrix name, and maps the two labels of its endpoints, in the prescribed order, to an entry of that matrix. Use independent $n$ by $n$ standard Gaussian matrices $G$. At each vertex $a$ allow a deterministic function $w_a:[n]\to\mathbb R$ bounded by one. Write
$$
    W(H)=\sum_{i:V(H)\to[n]}
           \left(\prod_a w_a(i_a)\right)
           :\!\prod_{e\in E(H)}G_{e(i)}\!: .
$$
Here $e(i)$ includes the matrix name and the colons denote a single Wick product. There are no injectivity conditions. For an empty graph the value is one.

Suppose deleting $p$ specified vertices, called pins, leaves a forest after ignoring directions and loops and replacing parallel edges by one. For any fixed integer $k\ge0$ an arithmetic circuit of size $O_{H,k}(n^{k+2})$ computes $\widehat W$ with
$$
             \mathbb E|\widehat W-W(H)|^2
                        \le O_{H,k}(n^{v+p-k-1}).                  \tag{1}
$$
The circuit is deterministic given the inputs. The loops in its construction print in the displayed size up to polylogarithms. Multiplying the bound on the weights at vertex $a$ by $B_a$ multiplies the squared error bound by $\prod_a B_a^2$. The result holds conditionally for weights independent of $G$.

### A product with local restrictions

If $p\ge k+1$, take zero. The squared norm of $W(H)$ is $O_H(n^v)$ by Wick matching. Once all entries of one edge list are fixed, a matching of the edges of the other list to them determines all its vertex labels, as there are no isolates. There are at most $|E(H)|!$ matchings. The empty graph can always be evaluated exactly.

For $p\le k$, impose the following inequalities on labels.
* All pins have different labels and each pin label differs from every nonpin label.
* Adjacent distinct vertices have different labels.
* At each nonpin vertex its distinct neighbours other than itself have pairwise different labels.

Group edges into bundles indexed by their unordered pair of vertices, with all loops at a vertex forming one bundle there. For labelings satisfying the inequalities, take the Wick product separately in each bundle, and multiply these results in ordinary arithmetic. Within each bundle this is just a product of univariate Hermite polynomials, since the equalities between matrix entries inside it are prescribed. Let $L(H)$ be the weighted sum of this product over the allowed labelings.

The cost of $L(H)$ is $O_H(n^{p+2})$. Fix the pins and absorb their incident factors into constants and unary functions on the other vertices. Use unary masks excluding the pin labels. Root each tree of the remaining forest. For the subtree below a vertex $x$ send to its parent a table in the labels $i,j$ of $x$ and its parent, including the edge weight to its parent and the mask $i\ne j$. To compute the table, for each fixed $i$ the child messages are functions $f_l(a)$ of the child labels $a$. The labels must differ from one another and from $j$. Form for each nonempty subset $B$ of children the sum
$$
                           s_B=\sum_a \prod_{l\in B} f_l(a).
$$
For each $j$ replace it by $s_B-\prod_{l\in B} f_l(j)$. Inclusion-exclusion on child equalities expresses the required sum as a fixed linear combination of products of these modified sums over partitions of the children. For a root use the unmodified sums and sum its label with its unary weight. The child messages already enforce inequality with $i$. Neighbours that are pins satisfy all the required inequalities by construction. This uses $O_H(n)$ work per $i$ including all parent labels, so $O_H(n^2)$ per pin assignment. Multiply the answers for different trees.

### Exact correction identity

The product of the separate Wick factors is a sum indexed by partial pairings $P$ of edges in **different** bundles. Each pair imposes equality of the entries, and the unmatched edges are in one Wick product. This follows by multiplying the Gaussian generating exponentials, collecting the cross-covariances in their scalar exponential and differentiating. For different matrix names a pair is impossible. In a possible pair, equality imposes the two endpoint identifications in the ordered matrix positions. Omit any pairing whose identifications force equality across a required inequality.

For each remaining pairing expand the indicator of the inequalities by inclusion-exclusion. Each resulting term is a quotient by a partition $\pi$ of the vertices, generated by the identified endpoints of pairs and the extra equalities in this inclusion-exclusion. All paired edges are removed. The weights multiply on every class. Write
$$
             m=v-|\pi|,\qquad z=\#\{\text{classes with no remaining edge}\}.
$$
Sum the label on each of the $z$ isolated classes, obtaining a scalar factor $c$ of absolute value at most $n^z$, including the inclusion-exclusion sign. The term now has the form $c\,W(H')$ where $H'$ has
$$
                            v'=v-m-z
$$
vertices. The empty pairing and empty set of extra equalities give precisely $W(H)$ with coefficient one. All other terms have fewer edges or fewer vertices, since each inequality used in inclusion-exclusion is between different original vertices. Subtract these other terms from $L(H)$ to obtain $W(H)$.

### Counting pins in a correction

The decisive observation is that **an isolated singleton class must be an original pin**. Indeed a nonpin vertex $x$ in such a class had an incident edge. If a loop there is paired to an edge of a different bundle, the equality identifies $x$ with another vertex. If a nonloop is paired without identifying $x$ with another vertex, the second edge must also be incident to $x$ at the same matrix position. It must go to a different neighbour because the bundles differ. Pairing forces these two neighbours to have equal labels, contrary to a required inequality at $x$. Such a pairing was omitted before inclusion-exclusion. Adding extra equalities can only enlarge the classes.

In $H'$ pin every surviving class containing an original pin or containing at least two vertices. The other vertices form a subgraph of the original nonpin forest after ignoring multiplicities, directions and loops. The number $p'$ of chosen pins satisfies
$$
                             p'\le p+m-z .                          \tag{2}
$$
To see this, distribute one unit per original pin and $|J|-1$ units for each class $J$. Every isolated class consumes one available unit, by the observation for singletons. Every surviving class to be pinned also has at least one unit. This proves (2).

### Recursion

Use the same algorithm at the same $k$ for every correction, and subtract the approximations from $L(H)$. The recursion terminates since a nontrivial correction strictly decreases the sum of the numbers of edges and vertices. The number of calls is bounded solely in terms of $H$. By induction the squared error contributed by one correction is bounded by
$$
        O_{H,k}(n^{2z+v'+p'-k-1})\le O_{H,k}(n^{v+p-k-1}),
$$
using (2). A bounded sum of these errors gives (1), without an independence assumption. Computing and printing the products of weights and the isolated sums takes linear work up to polylogarithms at each call. The only larger work is $L(H)$ at nodes with $p\le k$, already within budget.

For polynomially bounded inputs with fixed $H,k$ the magnitudes and amplification of input errors are polynomial. Indeed there are boundedly many elimination stages, each taking polynomial-length sums and products of boundedly many factors. Dyadic arithmetic with logarithmic precision for each prescribed inverse polynomial error, or precision polynomial in $\log n$ for negligible error, preserves the cost up to polylogarithmic factors. Independent Gaussian matrix entries lie in such boxes except on negligible probability.

## Moving the weights

### Bounds

For $s=1+\lfloor x(H)/2\rfloor$, a single exact evaluation of $W(H)$ costs
$\widetilde O(n^{\max(3,s+1)})$.

If $s=1$, consider $q\ge1$ configurations, with weights supplied in the chosen order. Let $U$ bound the total number of changes of individual weight coordinates from one configuration to the next, summed over vertices. Then, for any fixed $\epsilon>0$, all $q$ evaluations together cost
$$
               \widetilde O\left(q n^2+
                       (n+U)n^{5/4+\epsilon}\right).                \tag{1}
$$
The sizes $q,U$ have fixed polynomial bounds. The circuit uses a prescribed upper bound on $U$ and may signal failure if that bound is exceeded. It can first put configurations in order by supplied keys within the same bound.

### Graph reduction

Expand the Wick products in the first display of [[MOVING_VERTEX_WEIGHTS#Wick sums on graphs|Wick sums on graphs]]. Each partial pairing of edges of matching matrix name contributes with sign $(-1)^{\#\text{pairs}}$. Identify the two entries in each pair, deleting the paired edges and identifying their endpoints in the corresponding positions. Multiply the unary weights on each resulting class, and sum the weights of resulting isolated vertices separately. This is an identity of polynomials, including at nongeneric matrix values.

By the contraction argument of [[CONTRACTING_WICK_GRAPHS|Lemma 1]], these operations do not increase $x(H)$. In detail, each time two distinct vertices are identified at one end of a pair, their combined remaining degree has lost at least two incidences from that end. The two incidences used at the other end are disjoint even for loops. One can first remove and account for the two incidences at each end in turn, including when the two vertices were already identified. The inequality is
$$
            (d_1+d_2-4)_+\le(d_1-2)_++(d_2-2)_+.
$$
Absorb loops into the unary factors, and combine parallel edges on the same two vertices by pointwise multiplication, transposing when necessary. Degrees can only decrease. The resulting simple graph has unary weights with at most $U$ coordinate changes in all, since all updated classes are disjoint and the edge matrices are fixed.

In each connected component the cycle rank $r$ (edge count minus vertex count plus one) is at most $s$. To evaluate a single configuration, for $r>2$ fix one endpoint of each of $r-2$ non-tree edges, in at most $n^{r-2}$ settings. The remaining cycle rank is at most two. Eliminate vertices of degree at most two by summing their labels at every setting of their neighbours, charging at most $O(n^3)$ per vertex. Such a vertex always exists, since minimum degree three in a simple graph gives cycle rank at least three. Combining parallel factors and absorbing unary terms keeps the graph simple, and each elimination preserves or decreases cycle rank. This proves the single-configuration bound.

### The case $s=1$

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

# STATEMENT

Let $G^{(m)}$ denote tables indexed by $[N]^2$. Use Wick products for independent standard Gaussian entries, evaluated at the given tables. A multigraph has $v$ vertices, no isolated vertices, and $e>0$ directed edges, each with a name $m_j$. Degree ignores orientation and counts a loop twice. Write $\ell$ for the number of degree-one vertices. Consider the sum

$$
\sum_{i_1,\ldots,i_v=1}^N
\prod_{a=1}^v w_a(i_a)
\mathopen{:}\prod_{j=1}^e G^{(m_j)}_{i_{s_j}i_{t_j}}\mathclose{:}.
\tag{1}
$$

The labels are unrestricted, so different vertices can have equal labels. The graph is fixed independently of $N$.

**Lemma 1.** Suppose integers $k\ge0$ and $p\ge1$ satisfy $p\ge\ell$ and $e-v+p\le k$. Then $k\ge1$. Every ordinary product obtained by Wick inversion has cycle rank at most $k$ in each connected component. The entire sum costs

$$
O\big(N^{2+\lceil k/2\rceil}\big)
$$

arithmetic operations. The algorithm uses a fixed number of stages of fixed-arity products and sums of at most $N$ terms per table entry.

# PROOF

## Incidences under Wick inversion

For a graph $D$ set $b(D)=\sum_x(\deg x-2)_+$. Initially,

$$
0\le b(D)=2(e-v)+\ell\le2k-2p+\ell\le2k-1.
\tag{2}
$$

In particular there is no such graph at order zero.

Wick inversion sums over partial matchings of the edges. Each pair is replaced by minus its covariance. This follows by differentiating $\exp(\langle t,G\rangle-\|t\|^2/2)$, or by Lemma 5.11 of [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|the ARC paper on mechanistic estimators]]. A pair of different names vanishes. For equal names, the pair identifies the two source labels and the two target labels and removes the two edges. Multiply the vertex weights at merged labels. The absence of distinctness constraints makes this identification exact.

Process the two source incidences first and the two target incidences second, keeping all as yet unprocessed incidences attached. At a step with distinct vertices of current degrees $a,b$, their merged degree is $a+b-2$ and

$$
(a+b-4)_+\le(a-2)_++(b-2)_+.
$$

At one vertex the degree just drops by two. Thus (2) continues to bound the total excess, including when the paired edges share ends or are loops. Isolated vertices give single sums. A connected component with $e'$ edges and $v'$ vertices has cycle rank $r=e'-v'+1$, so

$$
2(r-1)=2e'-2v'\le b(D)\le2k-1.
$$

Integrality gives $r\le k$.

## Elimination

After inversion the vertex weights are unary tables and the edges are binary tables. Absorb loops into vertex weights and multiply parallel tables pointwise, transposing as needed. These operations preserve connectivity and cannot increase cycle rank. Connected components can be summed separately and their answers multiplied.

In a simple connected component eliminate vertices of degree at most two for as long as possible. A leaf gives a unary table on its neighbour. For a vertex $x$ of degree two, with neighbours $y,z$, the new factor is

$$
B(i_y,i_z)=\sum_{i_x=1}^N w_x(i_x)B_{yx}(i_y,i_x)B_{xz}(i_x,i_z).
$$

Merge it with any existing edge $yz$. This takes $O(N^3)$ operations and preserves or reduces the cycle rank. A last isolated vertex gives a scalar sum.

If the remaining simple graph has minimum degree at least three it has at least four vertices, so its rank is at least three. Choose a leaf $x$ of any spanning tree. Deleting $x$ leaves a connected graph since the rest of the tree still spans. For each possible value of $i_x$, turn all incident factors into unary weights on its neighbours, include $w_x(i_x)$, contract the remaining graph and sum the $N$ results. Each branch has rank

$$
(e'-\deg x)-(v'-1)+1=r-(\deg x-1)\le r-2.
$$

Continue simplifying and eliminating after each such choice. A branch can fix at most $\lfloor(k-1)/2\rfloor$ labels, since each fixing starts at rank at least three. The graph size is fixed, so there are $O(N^{\lfloor(k-1)/2\rfloor})$ stages counted over all branches, each costing at most $O(N^3)$. This proves the exponent $3+\lfloor(k-1)/2\rfloor=2+\lceil k/2\rceil$. The number of Wick matchings is fixed as well. All loops and addresses are determined by the graph and $N$. $\square$

# RELATION TO MOTIVATION

This lemma is part of the proof of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]].

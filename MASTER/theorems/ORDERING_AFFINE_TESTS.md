# STATEMENT

**Lemma 37.** This supplies the ordering used with [[MOVING_VERTEX_WEIGHTS]]. Tildes permit fixed powers of $\log n$ in circuit cost and printing time. The data are of polylogarithmic bit lengths per entry.

Consider a list of $q$ strings on $m$ positions, for positive $m,q$ polynomially bounded in $n$. Suppose on every choice of $r\ge1$ positions the number of different projected strings is at most $\widetilde O(r^d)$ for a fixed $d\ge1$. In $\widetilde O(mq)$ cost and printing a randomized Boolean circuit orders the strings so that, except with probability negligible in $n$, the Hamming distances between successive strings have sum
$$
                   \widetilde O\big(m q^{1-1/d}\big).                \tag{1}
$$
The circuit can also report a failure if its prescribed bound is exceeded. This applies to arbitrary strings under the projection hypothesis, without a sampling or density assumption.

# PROOF

## Proof

Randomly permute the positions once and sort the strings lexicographically in that order. For each power of two $r\le m$ and each pair at distance $b$, the probability that their first $r$ positions agree is at most $(1-b/m)^r$. Hence outside a negligible event every pair agreeing on that prefix has distance at most $m(1+\log n)^2/r$, simultaneously at all these lengths by a union bound.

Charge a pair of consecutive sorted strings that agree on the first $r$ positions and differ within the first $\min(2r,m)$ positions to level $r$. At most $\min(q,\widetilde O(r^d))$ such pairs occur, since the longer prefixes form contiguous blocks and the pair must cross a boundary between them. The contribution at this level is at most
$$
     \widetilde O\left(m\min(q/r,r^{d-1})\right)
               \le\widetilde O\left(m q^{1-1/d}\right).
$$
The pairs differing already at the first position cost $\widetilde O(m)$ altogether. Summing the logarithmically many bounds proves (1). Independent random keys with $\lceil(1+\log_2 n)^2\rceil$ bits implement the initial permutation up to a negligible tie probability. Sorting networks on records containing the full strings, lexicographic comparisons and routing give the stated cost.

## Affine tests

For example, take $q$ arbitrary points of $\mathbb R^d$ and use the signs of $m$ affine tests. Weak and strict inequalities and ties are allowed. For any selection of $r$ tests there are $O_d(r^d)$ sign vectors at these points. Indeed, to account for equality, replace each affine test by two parallel tests with opposite sufficiently small shifts of the constant term. On the finite list of points this encodes its three signs by strict signs without ties. An arrangement of $a$ affine hyperplanes in $d$ dimensions has $O_d((1+a)^d)$ open full-dimensional cells. Adding one cuts at most as many old cells as the induced arrangement on the added plane has cells, giving this bound by induction on the dimension and number of planes. Constant tests are harmless. Applying (1) to the strings of computed signs therefore gives the desired ordering. The argument also covers a site label computed from polylogarithmically many such tests per site, since $r$ site labels use $\widetilde O(r)$ tests.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

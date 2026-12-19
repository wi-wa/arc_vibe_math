# STATEMENT

**Lemma 26.** The lemma [[FAST_SUMS_ON_BOXES]] has a version giving exact rational sums from exactly pairwise independent finite points, except for negligible errors and the same overflow provision. This is helpful for repeated conditioning, especially when atoms or closely spaced values would complicate comparison tests.

# PROOF

## Common modulus

Suppose all required batch lengths are at most \(L\le N^{O(1)}\). Let \(H=\operatorname{poly}(b)\) be sufficiently large, in particular \(H\ge 8b\). In \(\widetilde O(L)\) work and printing time produce a common integer \(Q\) such that
\[
     2^{H/2}\le Q<2^H,\qquad \gcd(Q,d)=1
                 \quad(1\le d\le 2L),
\]
or signal failure of negligible probability. Here and below \(\widetilde O\) hides fixed powers of \(b\) and negligible means \(O_C(N^{-C})\) for every fixed \(C\).

Take \(Hb^2\) independent \(H\)-bit nonnegative integers, checking all these conditions by integer arithmetic, and use the first passing one. To see that the success probability per attempt is \(\Omega(1/H)\), put \(M=2^{H-1}\). The central binomial coefficient is at least \(2^{2M}/(2M+1)\). Each prime \(p\le 2M\) occurs with exponent at most \(\lfloor\log_p(2M)\rfloor\) by subtracting the factorial valuations level by level. Thus \((2M)^{\pi(2M)}\ge 2^{2M}/(2M+1)\), with \(\pi\) the prime count. Discarding the primes below \(2^{H/2}\) still leaves \(\Omega(2^H/H)\) permissible values for large \(N\). Euclidean gcd tests of polynomial-bit integers have polynomial bit cost per pair. The first-success selection is by a scan.

## Ideal finite points and exact evaluation

Condition throughout on a passing modulus. Use independent uniform residues \(A_j,B_j\) and the ideal coordinates
\[
       U_{js}=\frac{(A_j s+B_j)\bmod Q}{Q},\qquad 0\le s<L .
\]
At two distinct columns the linear map from the two residues is invertible, since its determinant is a unit. Thus the two columns are exactly independent uniform grid points. Independent banks use independent seeds. Uniform residues cost polynomially many bits and operations except for a negligible failure probability by rejection from the grid of the next power of two, with \(b^2\) attempts per residue. One may couple to the unbounded-attempt ideal draws.

For any lists allowed by [[FAST_SUMS_ON_BOXES]] every sum has a common known denominator
\[
                 D_* = 2^{C_0} Q^{D_0},
\]
where \(C_0\) bounds the fractional bits of all coefficients and \(D_0\) bounds total degrees. The bound may be chosen uniformly over all lists, counting any additional dyadic weights. The exact numerators have polynomial bit lengths.

Use the fast-sums algorithm with these exact rational inputs in place of approximated affine seeds, and request additive error less than \(1/(4D_*)\). We detail the changes to the proof. In the cutoff construction each omitted end region in one variable has uniform grid probability at most its length plus \(2/Q\). The total omitted probability over polynomially many points and terms is still negligible. Every small supporting box of volume \(v\) has hit probability at most \(v+O_d(1/Q)\) at each column. Clear the additional denominator \(Q\) in the fixed-dimensional integer feasibility test. All lengths remain polynomial in \(b\). For the Fourier evaluation use exact rational frequencies before binning. The polynomial guard-bit estimates in that lemma work at the requested precision since \(\log D_*\) is polynomial in \(b\). Therefore, off overflow and outside negligible exceptions, rounding each result to the nearest multiple of \(1/D_*\) recovers every sum exactly. The cost is unchanged up to logarithmic powers. The same argument works for the affine inequalities of [[FAST_SUMS_ON_POLYTOPES]], since hitting the discarded hyperplanes or their narrow neighbourhoods has probability bounded by the corresponding slab widths plus \(O_d(1/Q)\), by slicing in a largest normal coordinate.

## Local charts

When the functions come from [[GAUSSIAN_CHARTS]], choose \(H\) after constructing the charts and fixing their degree and height bounds. A uniform continuous coordinate \(U\) couples to the grid coordinate \(\lfloor QU\rfloor/Q\). The probability of crossing any box boundary per chart is \(\operatorname{poly}(b)/Q\). Within the same box each polynomial has derivative bounded by \(2^{\operatorname{poly}(b)}\), so sufficiently large polynomial \(H\) makes the grid error smaller than any specified \(2^{-\operatorname{poly}(b)}\). The original one-site coupling therefore applies with the same accuracy after increasing the construction precision. In a single column all site draws remain independent.

The ideal finite laws in this argument are used before overflow tests. As in [[FAST_SUMS_ON_BOXES]], a bound on the ideal conditional mean squared error passes to the first successful trial up to a constant factor by conditioning, with bounded fallback on negligible total failure. Exactness on the coupled successful histories permits subsequent exact rational arithmetic and sorting without any lower bound on gaps.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

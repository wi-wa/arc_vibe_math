# STATEMENT

**Lemma 47.** This extends [[EMPIRICAL_STABILITY]] to include any fixed list of deterministic initial vectors $v$ with
$$
                   \max_i |v_i|\le \operatorname{poly}(b),\qquad
                   n^{-1}\sum_i |v_i|^p\le C_p
$$
for each required fixed moment. Only finitely many such bounds need be supplied for a fixed program and fixed requested moments. Constants and exceptional probability bounds are uniform given these bounds. In particular they work conditionally on data independent of the Gaussian inputs. All three conclusions of that lemma still hold. The perturbations in its last conclusion may vary the deterministic scalars by $o(1)$ with the deterministic vectors held fixed.

# PROOF

## Proof

Use the proof of [[EMPIRICAL_STABILITY]], replacing the arguments invoking permutation symmetry by the estimates below. Start with smooth local functions with derivatives bounded by the same growth polynomial. For vectors use Euclidean norm and for scalars scale absolute value by $\sqrt n$.

For a vector $v$ already computed and an earlier vector node $u$, let $J(v,u)$ be the $n$ by $n$ matrix propagating an additive change at the output of that node to $v$ by the chain rule with all earlier nodes and the Gaussian inputs unchanged. This is a sum over the directed paths of the corresponding matrix products of derivatives. Include the identity path if $v=u$. For a matrix multiplication node $u=Ma$ this notation does not perturb $M$ elsewhere. These Jacobians have operator norms bounded by $\operatorname{poly}(b)$ on the inductive good event of the proof, by the operator bounds there. They have crude $n^{O(1)}$ bounds in all fixed moments, by polynomial growth.

Suppose the next node is $Mv$ with $M$ a normalized square Gaussian matrix in the indicated orientation. Gaussian integration by parts gives
$$
 \mathbb E(Mv)_i
   =\frac1n\sum_{u=Ma}\mathbb E\,[a^\top J(v,u)e_i]
      +\frac1n\sum_{u=M^\top a}\mathbb E\,[a_i\,\operatorname{tr} J(v,u)] .
                                                                    \tag{1}
$$
Both sums run over earlier occurrences of this same matrix. Indeed differentiating with respect to $\sqrt n M_{ij}$ at an occurrence contributes $e_i a_j/\sqrt n$ or $e_j a_i/\sqrt n$ at that node, before propagation. Take coordinate $j$ and sum. This works also with intervening scalar reductions.

At the stage of proving maximum bounds, (1) is $\widetilde O(1)$ uniformly in $i$ by the preceding event and crude bounds off it. For site operations the same mean bound follows directly. The Lipschitz extension of a coordinate from the preceding event has a mean differing by $\nu$ from the original one. To see the crude polynomial moment bound for the extension, take a point on that event of input norm bounded by a polynomial, use the polynomial output bound there, and apply the Lipschitz estimate. Thus concentration for the extension, with a union bound over sites, proves the maximum bound at the next node. The operator-norm and scalar arguments are as before.

Next prove the constant moment bounds. In place of a uniform bound for every individual coordinate use the average
$$
                  n^{-1}\sum_i\mathbb E|v_i|^p=O_p(1)
$$
throughout. At the same time, for each of the internal matrices $J(v,u)$, bound the expected normalized sum of $p$th powers of singular values by a constant, as for the input Jacobians in [[EMPIRICAL_STABILITY]]. Indeed a path through a scalar has rank at most one and polylogarithmic operator norm on the good event. The remaining paths are products of normalized matrices and diagonal local derivatives. Use the singular-value product bound in that lemma and higher moments at earlier nodes. Sums over finitely many paths preserve the estimate. The argument for full input Jacobians, including the derivative at a direct occurrence of a Gaussian matrix, also works with the averaged coordinate bounds by Jensen.

For a matrix output the first terms of (1) are $\widetilde O(1/\sqrt n)$ by the operator bound. The absolute normalized trace in the other terms has all required moments bounded by constants, since it is bounded by the mean singular value. Hölder in expectation and averaging over $i$ therefore bound the average of $|\mathbb E(Mv)_i|^p$ by a constant. For local operations use polynomial growth. The average of the centered moments follows from Gaussian inequality (1) of [[EMPIRICAL_STABILITY]] and the full Jacobian bounds there. This proves the induction. The smoothing, concentration of empirical moments and perturbation arguments of the lemma now apply unchanged.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

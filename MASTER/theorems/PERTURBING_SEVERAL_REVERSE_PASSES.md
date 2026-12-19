# STATEMENT

**Lemma 55.** Use the scalar-free programs of [[CLASSES]], allowing maxima anywhere, with an arbitrary fixed number of training steps. Let $n=N$, $c_n=\eta n^{-\sigma}$ at the implemented rate, and suppose
$$
                  |c_n|\le \delta=n^{-a},\qquad 1/4<a<1/2.          \tag{1}
$$
Use $\nu$ and $\widetilde O$ as in [[JOINT_INITIALIZATION_QUERIES]]. Write $\|\cdot\|_p$ for the empirical $L^p$ norm with the factor $1/n$ in the average. Use the real Gaussian draws and exact arithmetic. Use the canonical maximum choices of [[GRADIENT_ARCHITECTURE]] and the rescaling of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]].


Except on probability $\nu$ all the following bounds hold.

* In each training pass the forward vector and row quantities and retained answers differ from the same pass run at initialization by $\widetilde O(\delta)$ in empirical $L^2$ and have maximum coordinates $\widetilde O(1)$. The fractions of changed decisions at each maximum are $\widetilde O(\delta)$. The empirical Gram matrices of the retained forward inputs within each orientation of each matrix in this pass have eigenvalues bounded away from zero. The forward vector comparison and maximum bounds also apply to ordinary inference.
* The rescaled vector and row adjoints differ from the corresponding quantities at initialization by $\widetilde O(\sqrt\delta)$ in empirical $L^2$ and have maximum coordinates $\widetilde O(1+\sqrt n\delta)$. Each rescaled square update uses outer products of vectors with bounded empirical $L^2$.
* The public calculation (4)–(5) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] has its required bounds. In particular the retained private pivots are bounded away from zero with slack above the caps, every public site variable has polylogarithmic maximum coordinates and bounded empirical moments to every fixed required order, and its scalar coefficients differ from the untrained population values by $\widetilde O(\delta)$.

# PROOF

## Two bounds stable under products

Use the baseline history in [[JOINT_INITIALIZATION_QUERIES]], including all the indicated programs. On its good event use the known vectors of the programs, constants, their site functions specified below, and the corresponding diagonal matrices. Each has maximum coordinates $\widetilde O(1)$. Write $K$ for any product of these diagonal matrices and the initial normalized square matrices including data and fresh ones in either orientation. Include the empty product. All lists of functions and all product lengths can be taken fixed in advance. In bounds with further products on the left one can start with a length bound larger than the total program length and reduce it by one per added factor.

Call a vector $v$ regular here if it is a sum of boundedly many $Kw$ with $w$ known, allowing arbitrary $\widetilde O(1)$ scalar multipliers. Thus $Kv$ has maximum entries $\widetilde O(1)$. Consider two kinds of errors.

1. A forward error has the form
$$
                 r=\delta v+e,\quad v\text{ regular},\qquad
        \|e\|_2\le\widetilde O(\delta^{3/2}),\quad
              \|Ke\|_\infty\le\widetilde O(1) \quad\text{for all }K.
                                                                    \tag{2}
$$
2. An adjoint error $d$ satisfies
$$
        \|d\|_2\le\widetilde O(\sqrt\delta),\quad
          \|Kd\|_\infty\le\widetilde O(1+\sqrt n\delta)
                            \quad\text{for all }K.                  \tag{3}
$$

Both classes are preserved by any fixed number of sums, multiplication by $\widetilde O(1)$ scalars, and left application of the products, using their operator norm bounds. A forward error is an adjoint error. Multiplying an adjoint error by $\delta$ gives a forward error with $v=0$, since $\sqrt n\delta^2\le1$.

There are useful sufficient conditions requiring only ordinary norms. By the entry bounds for $K$ in [[JOINT_INITIALIZATION_QUERIES]],
$$
         \|Kx\|_\infty\le
                  \widetilde O(\|x\|_\infty+\sqrt n\|x\|_1).
$$
Thus for the $e$ term of (2) with the required $L^2$ bound, it is enough to have $\|e\|_\infty\le\widetilde O(1)$ and $\|e\|_1\le\widetilde O(\delta^2)$. For (3) with the required $L^2$ bound, it is enough to have $\|d\|_\infty\le\widetilde O(1+\sqrt n\delta)$ and $\|d\|_1\le\widetilde O(\delta)$.

Every forward error has maximum coordinates $\widetilde O(1)$ and empirical $L^2$ norm $\widetilde O(\delta)$. Except on a fraction $\widetilde O(\delta)$ of sites it has size $\widetilde O(\delta)$ by (2) and Chebyshev applied to $e$. On **any** set of that mass the $L^2$ norm of the error times the indicator is $\widetilde O(\delta^{3/2})$, by (2). These observations also hold on the joint space of sites and independent private $z$ if the error is simply extended constantly to $z$.

## Training and ordinary inference

We show that all forward errors satisfy (2) and all adjoint errors satisfy (3). At each step use the corresponding baseline pass. At initialization the errors vanish. In a sum of forward fields the bounds are immediate. In a site product use the two first-order terms with known baseline diagonals. The remaining product $r_1r_2$ has $L^1$ norm $\widetilde O(\delta^2)$ by Cauchy–Schwarz, and maximum $\widetilde O(1)$.
Its $L^2$ norm is $\widetilde O(\delta^{3/2})$ by splitting off the set where the first error exceeds $\delta$ times a sufficiently large power of $b$, and using the second error's restricted bound there. This gives a valid $e$ term by the sufficient conditions.

Use the formal retained forward coordinates in **this pass alone**. Skipped forward queries are identities on the whole space by continuity, so this convention is exact at the current parameters too. At a maximum, the preceding formal coordinates have already been compared. All their changes are $\widetilde O(\delta)$ outside a fraction $\widetilde O(\delta)$ of the sites. By the tube bound in [[JOINT_INITIALIZATION_QUERIES]] applied with a sufficiently large power of $b$ in the radius, outside a further fraction of this order the segment joining the formal coordinates avoids all the nonzero candidate test boundaries so far. Thus the choices are unchanged there, including at identically zero tests. Take the linear combination of the two errors given by the baseline mask. The extra error has support on the exceptional fraction and size bounded by twice the sum of the two absolute errors by the Lipschitz bound for maximum. Its $L^2$ norm is $\widetilde O(\delta^{3/2})$ by restriction and hence its $L^1$ norm is $\widetilde O(\delta^2)$. Its maximum is polylogarithmic. This is another valid $e$ term.

The reverse pass starts with zero, ones or forward fields as rescaled adjoints. In the reverse rules the site multipliers are forward fields or maximum masks. The part using a baseline multiplier acts by a known diagonal. Suppose the current adjoint $u$ is its baseline plus an adjoint error. It has $L^2$ norm $O(1)$, maximum $\widetilde O(1+\sqrt n\delta)$ and restricted $L^2$ norm $\widetilde O(\sqrt\delta)$ on every set of mass $\widetilde O(\delta)$. The last claim follows by bounding the baseline by its maximum and the change by (3).
Multiplying $u$ by a mask change therefore gives $L^2$ norm $\widetilde O(\sqrt\delta)$ and $L^1$ norm $\widetilde O(\delta)$. Multiplying $u$ by a forward error gives the same two bounds, using the exceptional-set split for $L^2$ and Cauchy–Schwarz for $L^1$. Both have maximum $\widetilde O(1+\sqrt n\delta)$, so they satisfy (3).

Vector and row updates subtract $c_n$ times rescaled adjoints. They give forward errors by (1)–(3) and regularity of the baseline adjoints. At a matrix call in either pass the initial part preserves the appropriate error class. Each correction of the matrix acts by
$$
                   x\ \longmapsto\ -c_n a_1\, n^{-1}a_2^\top x,
$$
with $a_1,a_2$ a previous forward field and rescaled adjoint in some order. This is the update formula of [[GRADIENT_ARCHITECTURE]]. The scalar inner product is bounded by the $L^2$ estimates. Both $\delta a_j$ satisfy (2) by their baseline representations and error bounds. The full correction thus satisfies (2), which also suffices for (3). This completes the simultaneous induction. The retained forward Gram matrices inherit their bounds by the $L^2$ comparison and the baseline lemma. The very same forward induction works for ordinary inference with its fresh draws.

## Public reference calculation

Use the untrained public program of [[JOINT_INITIALIZATION_QUERIES]]. For the baseline take the untrained population formulas evaluated on its actual $c_i$ and reference private normals $z$, keeping the population scalar coefficients fixed. In particular (4) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] is exact for these fields using the initial matrices, by the public basis identities there. Every baseline empirical scalar reduction integrating over $z$ agrees with the corresponding population value to $\widetilde O(n^{-1/2})$ by the public coupling and the exponential bound for the fixed list of integrated tests. This error fits in $\widetilde O(\delta)$.

Inductively compare the public calculation with the baseline, claiming (2) for the public vectors and $\widetilde O(\delta)$ error for the scalars. A scalar difference broadcast to a vector satisfies (2). Scalar averages follow by the empirical $L^2$ bound including the baseline discrepancy just discussed. The fixed scalar operations are locally Lipschitz with fixed bounds at the population arguments, including the positive private pivots and their caps. At a public matrix call apply the preceding correction proof. It remains to justify the vector bound at a Gaussian integration.

At a site write the integrand as a function of the current public arguments and of $z$, expanding all needed local field formulas. Here the arguments include the public vectors at the site, the matrix answers available so far and the scalar coefficients. The formulas consist of the original raw forward operations, linear combinations for the input and answer expansions, products and smooth scalar operations on denominators bounded away from zero. All site maxima are the forward tests of the formal inference program. Work first with $|z|_\infty\le b$. The integrand and all its fixed-branch first and second derivatives are $\widetilde O(1)$ there. The absolute change in the integrand and in all the formal raw coordinates used is bounded by an envelope
$$
                     L_i=\operatorname{poly}(b)
                    \left(\delta+\sum_j |e_{j,i}|\right)
$$
using (2) for the public arguments, by Lipschitz continuity. Its $L^2$ norm is $\widetilde O(\delta)$, with the same exceptional and restricted bounds as for a forward error. Its maximum is $\widetilde O(1)$. The tails in $z$ contribute $\nu$ uniformly in $i$ to the integrals, by polynomial growth and the polylogarithmic bounds on public parameters.

Outside joint mass $\widetilde O(\delta)$ under the uniform site and Gaussian $z$ law, the maximum choices are unchanged by the formal-coordinate tube assertion in [[JOINT_INITIALIZATION_QUERIES]] and the exceptional bound for $L_i$. This uses the same candidate tests as in the ordinary forward argument, applied to the retained formal inference coordinates.
Take the linear term in the public arguments using the baseline choices. Its Gaussian integral is a sum of known diagonals times argument errors, since the integrated coefficients at the baseline are functions of the known $c_i$ and the population constants. These are among the fixed known vectors allowed in the first part. On the unchanged portion the Taylor remainder is at most $\operatorname{poly}(b)L_i^2$, by evaluating both endpoints with the same fixed formula. On the exceptional portion it is at most $\operatorname{poly}(b)L_i$. The joint $L^1$ and $L^2$ norms of this remainder are $\widetilde O(\delta^2)$ and $\widetilde O(\delta^{3/2})$ respectively by the same product and restriction estimates. Integrating over $z$ preserves those bounds by Jensen, and leaves polylogarithmic maximum coordinates. The integrated remainder thus satisfies (2). This argument uses no differentiation across the maximum boundaries.

The induction proves the asserted scalar and vector comparisons. The inverse-power $L^2$ errors and polylogarithmic maxima give bounded empirical moments at every fixed needed order by comparison with the baseline. The proof also applies to moments on the joint site and $z$ law by the local envelopes and Gaussian tail bounds. This proves the lemma.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

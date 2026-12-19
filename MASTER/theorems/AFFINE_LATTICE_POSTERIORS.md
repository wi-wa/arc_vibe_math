# STATEMENT

**Lemma 30.** This applies [[INVERSE_LATTICE_DECOMPOSITION]] to conditional sampling of weighted label sums. The sampled object here is the *sum vector*. Recovering all individual labels with their exact posterior law is a separate problem.

Use \(b=\lceil\log_2(N+1)\rceil^2\), \(\widetilde O\) for polynomial factors in \(b\), and \(\nu=O_C(N^{-C})\) for every fixed constant \(C\). All dimensions below are fixed.

# PROOF

## Regular product law

Let \(Y_i\) be independent random vectors in \(\mathbb Z^r\), with \(\widetilde O(N)\) indices, each having at most \(\operatorname{poly}(b)\) possible labels including a base label of value zero. Denote their values and probabilities by \(v_{ia},q_{ia}\). Assume polynomial-in-\(N\) value bounds and polynomial-bit dyadic probabilities with \(q_{i0}\ge b^{-C_0}\) for a fixed \(C_0\). Write
\[
 S=\sum_iY_i,\quad \mu=\mathbb E S,\quad \Sigma=\operatorname{Cov}(S)=LL^\top,
 \quad M=\sum_{i,a}q_{ia}v_{ia}v_{ia}^\top .
\]
Here \(L\) is the lower triangular Cholesky factor. In particular \(b^{-C_0} M\preceq\Sigma\preceq M\), by the independent-copy variance identity using the base label. Suppose for some fixed \(c>0\)
\[
       \lambda_{\min}(\Sigma)\ge N^c,\qquad
         \max_{i,a}|L^{-1}v_{ia}|\le N^{-c}.                       \tag{1}
\]
Use a fixed exponent \(C_1>30+2C_0\). Suppose that for \(\theta\in[-1/2,1/2]^r\), if any \(|\theta\cdot v_{ia}|\ge1/4\) among positive-probability labels then
\[
                 E(\theta)=\sum_{i,a} q_{ia}\|\theta\cdot v_{ia}\|_{\mathbb T}^2
                                      \ge b^{C_1}.                  \tag{2}
\]

Given a polynomial-bit rational matrix \(D\) with \(r\) columns, and a realisation \(y=DS\), one can sample \(S\) conditionally on \(DS=y\), with total variation error \(\nu\) averaged over \(y\). The work and printing costs after preprocessing are \(\operatorname{poly}(b)\) per call. Preprocessing consists of \(\operatorname{poly}(b)\) additive sums of site records computable in \(\operatorname{poly}(b)\) work per site. The statement is uniform over the matrix, and the guarantee holds for each \(y\) up to its posterior tail error as made precise below. It can also be used with extra random variables independent of this product law when choosing the matrix.

## Point probabilities near the mean

Put \(B=b^2\) and \(T=b^6\). For any integer \(x\) with \(z=L^{-1}(x-\mu)\) satisfying \(|z|\le B\),
\[
   \Pr(S=x)=(1+o(1))
       \frac{\exp(-|z|^2/2)}{(2\pi)^{r/2}\det L}.                     \tag{3}
\]
The comparison is uniform and the probability can be evaluated to relative error \(\nu\) in \(\operatorname{poly}(b)\) work from the additive records. Moreover \(\Pr(|L^{-1}(S-\mu)|>B/2)=\nu\).

For a proof define \(X_i=L^{-1}(Y_i-\mathbb EY_i)\), \(U=\sum_i X_i\), and
\(\mathcal M(w)=\mathbb E e^{w\cdot U}\) for complex vectors using bilinear products. For \(|w|\le 10(r+1)T\) one has a branch at zero of each site log moment and
\[
                   \log\mathcal M(w)=\tfrac12 w\cdot w+o(1).         \tag{4}
\]
Indeed \(|X_i|\le 2N^{-c}\), \(\sum_i\mathbb E|X_i|^2=r\), and \(\sum_i\mathbb E X_i X_i^\top=I_r\). The sum of the exponential remainders is \(O_r(T^3N^{-c})\), and the logarithm corrections are \(O_r(T^4N^{-2c})\). The real form gives the stated tail bound by exponential Markov in each signed coordinate.

Tilt the law by \(e^{\lambda\cdot U}/\mathcal M(\lambda)\), with \(\lambda=z\). The site probabilities change by factors in \([1/2,2]\) by (1). For frequency \(\theta\in[-1/2,1/2]^r\), the modulus of the tilted characteristic function of \(S\) at \(2\pi\theta\) is at most
\[
                      \exp(-c_1 b^{-C_0} E(\theta)).
\]
This follows by multiplying the site bounds from one minus the squared modulus and retaining the base-label pairs in the two-copy expectation of \(1-\cos\). If any phase before reduction is large use (2). Otherwise \(E=\theta^\top M\theta\ge\theta^\top\Sigma\theta\). In this latter case one may improve the estimate to \(\exp(-c_2\theta^\top\Sigma\theta)\), since all single phases have absolute value below \(1/4\), so every pair difference has absolute value below \(1/2\) and all pairs can be used in that same expectation.

Apply the lattice inversion formula with \(\xi=2\pi L^\top\theta\). Its central cube \([-T,T]^r\) is contained in the transformed integration region by (1). The omitted integral in \(\xi\)-coordinates is at most \(2^{-b^9}\) for large \(N\), by the preceding bounds and the polynomial upper bound on \(\det L\). Hence the tilted probability times \((2\pi)^r\det L\) equals, up to that error,
\[
            \int_{[-T,T]^r}
              \exp\big(\log\mathcal M(\lambda+i\xi)
                         -\log\mathcal M(\lambda)-i z\cdot\xi\big)\,d\xi .
                                                                     \tag{5}
\]
By (4) the integrand is \(e^{-|\xi|^2/2}\) times \(1+o(1)\) uniformly. The integral is \((2\pi)^{r/2}+o(1)\). Undoing the tilt multiplies by
\(\mathcal M(z)e^{-|z|^2}=\exp(-|z|^2/2+o(1))\). This proves (3).

For computation, store \(\mu,\Sigma\) and the coefficients through total degree \(Q=b^{10}\) of
\[
       \sum_i \log\!\left(
           \sum_{j=0}^{Q}\frac{\mathbb E[(w\cdot(Y_i-\mathbb EY_i))^j]}{j!}
                     \right) \pmod{\text{total degree }> Q}.          \tag{6}
\]
All are sums of site data before the common substitution \(w=L^{-\top}w_{\rm new}\). Fixed-dimensional polynomial arithmetic computes each summand, with polynomial-bit common denominators by the common dyadic precision and factorial bounds. One can clear denominators before summation. On the central complex box of (4), scaling each substituted argument by a scalar of modulus at most two still keeps the site exponential argument uniformly small. The site log moment is analytic and bounded by one there. Cauchy's estimate in this scalar gives truncation error \(O(2^{-Q})\) through degree \(Q\), and its coefficients are precisely those obtained by (6) and substitution.

Use the polynomial log moment in (5), Taylor expand the exponential to degree \(O_r(T^2+b^{10})\) with a sufficiently large constant, and integrate monomials. The exponent is \(O_r(T^2)\) by (4) and its exact real part is nonpositive. The Taylor and logarithm errors can thus be kept at most \(2^{-b^8}\) on the cube. Use polynomially many guard bits for the Cholesky operations, determinant and coefficients on all these fixed-dimensional boxes as in [[CONDITIONAL_POLYNOMIAL_SUMS]]. The tilted integral has a uniform positive lower bound. Undoing the tilt and computing the elementary constants to sufficient relative precision proves the required relative accuracy. All exponents have polynomial-bit magnitude bounds and logarithms of probabilities in (3) have size polynomial in \(b\).

## An affine slice

Clear denominators in \(DS=y\) and use integer normal form to obtain its full solution set
\[
                     x=x_0+Uk,\qquad k\in\mathbb Z^s
\]
with linearly independent columns of \(U\). If there are no solutions, give a bounded fallback. If the solution is unique, return it. These operations use the polynomial integer algorithms cited in [[INVERSE_LATTICE_DECOMPOSITION]]. In the metric \(\Sigma^{-1}\), reduce the columns of \(U\) by the same basis reduction as in (5) of that result. Let \(\ell_j\) be their Gram–Schmidt lengths. They satisfy \(\ell_{j+1}\ge\ell_j/\sqrt2\) and all size-reduction coefficients are bounded by \(1/2\).

Let \(k^*\) be the real minimiser of \(|L^{-1}(x_0+Uk-\mu)|^2\), computable by rational linear algebra. For any \(x\) in this slice with \(|L^{-1}(x-\mu)|\le B\),
\[
                        |k_j-k_j^*|\le C_r B/\ell_j .                 \tag{7}
\]
Indeed projection of \(U(k-k^*)\) onto the successive orthogonal directions gives \(|k_j-k_j^*+\sum_{l>j}\gamma_{jl}(k_l-k_l^*)|\le B/\ell_j\) for \(|\gamma_{jl}|\le1/2\). Apply backward substitution using \(\ell_l\ge 2^{-(l-j)/2}\ell_j\).

Split the indices at the first \(\ell_j>1\), calling it and all later ones the long indices. All long lengths are at least \(2^{-r/2}\); the other indices form a short prefix with lengths at most one. Either part may be empty. Enumerate the long integer tuples in the boxes from (7), enlarged by two at each endpoint. There are \(\operatorname{poly}(b)\). For each such tuple \(l\), compute the real short-coordinate minimiser \(k^*(l)\) and the minimal squared distance \(d(l)^2\) to the mean with the long part fixed. Put \(d_*^2=\min_l d(l)^2\), using a fallback if the list is empty or \(d_*>B/2\). All squared lengths and distances are rational and bit lengths are polynomial, so these tests can be exact. A slice containing even one point within radius \(B/2\) of the mean in this metric cannot require fallback.

Propose a uniform long tuple from the list, and independent uniform short integers in
\[
              \lfloor k_j^*(l)\rfloor+
                  [-\lceil C_r B/\ell_j\rceil-2,\,
                    \lceil C_r B/\ell_j\rceil+2]\cap\mathbb Z .
\]
Here the interval of integers is translated by the indicated floor. The numbers of choices are independent of the long tuple. The analogue of (7) for the short prefix ensures that every slice point within radius \(B\) is covered. All candidates have the same proposal probability. Reject outside this radius. For remaining candidates accept with probability
\[
                   \frac{\Pr(S=x)}
                 {2(2\pi)^{-r/2}(\det L)^{-1}e^{-d_*^2/2}}.            \tag{8}
\]
It is at most one by (3) for all large \(N\). Conditional on acceptance the law is exactly the desired conditional product sum restricted to radius \(B\).

The mean acceptance probability on any non-fallback slice is at least an inverse polynomial in \(b\). Choose a minimising long tuple, of probability at least \(b^{-O(1)}\), and short coordinates within \(2/\ell_j\) of the corresponding real minimisers. There are at least \(c/\ell_j\) such integers at each short coordinate, so the chance of all these restrictions is at least \(c_r B^{-r}\). The squared distance is then at most \(d_*^2+C_r'\) by Gram–Schmidt and the length ratios, using orthogonality to the residual at the minimiser. This is within \(B^2\), and (3) gives a constant acceptance lower bound there. This proves the claim.

Use polynomially many attempts in \(b\), with the exponent chosen to make exhaustion probability \(\nu\). Sample all bounded uniform integers by rejection from a binary interval, with \(b^2\) attempts, and use polynomial precision and fair bits for (8). The errors of these choices and evaluations are \(\nu\) even after all attempts. At fixed \(y\) the conditional sampling error is bounded by \(\nu\) plus the posterior probability of \(|L^{-1}(S-\mu)|>B/2\), since a fallback slice has no point within radius \(B/2\), and otherwise we discard only points beyond \(B\). Averaging proves the assertion.

## Application with arbitrary label weights

Suppose at each site an independent categorical choice \(a\) of probability \(p_{ia}\) gives an integer vector \(a_{ia}\in\mathbb Z^d\) bounded by \(N^C\), with \(\operatorname{poly}(b)\) choices per site. Use a most probable label as label zero. For the initial exposition assume polynomial-bit rational probabilities. Apply [[INVERSE_LATTICE_DECOMPOSITION]] to all positive-probability differences \(a_{ia}-a_{i0}\), \(a\ne0\), with these probabilities as weights. Labels of probability less than \(N^{-C'}\), for a sufficiently large fixed \(C'\ge C+2\), may first be marked exceptional. Together with the exceptional indices of the lattice theorem the total exceptional weight is at most \(N^\epsilon\) for any fixed \(\epsilon>0\), using a smaller exponent in that theorem. The nonexceptional differences are \(A v_{ia}\) in its normalised integer coordinates, with \(v_{i0}=0\). Use the theorem with a polynomial threshold \(P(b)\ge 8 b^{C_1+2}\), where \(C_1\) also takes account of the polynomial label count bound.

Independently flag site \(i\) with probability \(e_i\) equal to its total exceptional mass. On a flag use an exceptional label with the conditional probabilities. Otherwise choose among the ordinary labels with the conditional probabilities \(q_{ia}=p_{ia}/(1-e_i)\). These latter probabilities may be rounded to a common dyadic grid of sufficiently high polynomial precision before defining the product experiment. Their positive lower bound is an inverse polynomial in \(N\), so rounding them to relative error \(\nu\) while keeping the sum one changes the whole law by \(\nu\). Use that \(1-e_i\ge p_{i0}\ge b^{-C_0}\), choosing \(C_0\) with slack. Denote the flag set by \(H\). The total vector of the original labels is
\[
            T=\sum_i a_{i0}
                  +\sum_{i\in H}(a_{ia_i}-a_{i0})+A S,\qquad
             S=\sum_{i\notin H}v_{ia_i}.                              \tag{9}
\]

For all but probability \(\nu\) over the flags, the ordinary sum conditional on \(H\) satisfies (1) and (2). In rank zero it is constant and nothing is needed. To prove the assertion in positive rank, write \(M_0=\sum_{\rm ordinary}p_{ia}v_{ia}v_{ia}^\top\) and let \(M_H\) be the analogous sum of \(q_{ia}\) over unflagged sites. Before the negligible rounding, \(\mathbb E M_H=M_0\). Each site's contribution in the metric of \(M_0\) has norm at most \(N^{-c'}\) by the leverage conclusion of the lattice theorem. For any unit vector in that metric the scalar quadratic forms are independent, nonnegative, bounded by \(N^{-c'}\), with summed expectation one. The bounded-variable exponential estimate and a fixed sufficiently fine net in the fixed dimension give \(M_0/2\preceq M_H\preceq 2 M_0\) except with probability \(\nu\). Rounding with relative error \(\nu\) only requires constant slack in these bounds. The comparison of \(\Sigma\) with \(M_H\) and the lattice theorem give (1) for a possibly smaller \(c>0\).

Similarly write \(E_0(\theta)\) for the full ordinary energy with the \(p_{ia}\), and \(E_H(\theta)\) for the unflagged energy with the \(q_{ia}\). Its expected value is \(E_0\) before rounding. Each site contributes at most one, so at a fixed \(\theta\) of \(E_0\ge P(b)/2\), the lower tail below \(E_0/2\) has probability at most \(e^{-c'P(b)}\). Use a regular net of mesh \(N^{-C''}\) in the fundamental cube for a sufficiently large constant \(C''\). Both energies are Lipschitz with polynomial-in-\(N\) bounds by the polynomial vector sizes, so this mesh can incur at most unit additive error. The polynomial net size and the exponential bound show that, except with probability \(\nu\), every \(\theta\) with \(E_0>P(b)\) has \(E_H\ge b^{C_1}\). If any unflagged positive label has phase of absolute value at least \(1/4\) before taking residues, the lattice theorem forces \(E_0>P(b)\). This proves (2).

Consequently the following procedure is available. Given any initial product draw, retain the exceptional **sum** in (9), and the additive mean, covariance and log-moment records of the ordinary sites. Also retain an observation \(DT\), for a polynomial-bit rational matrix \(D\) chosen independently of the ordinary label draws conditional on the flags and exceptional data. The ordinary draws can then be forgotten. Draw \(S\) by the affine procedure above with map \(DA\) and the observed right side adjusted by the deterministic and exceptional contributions. Return (9) with this new \(S\). The joint law of the retained quantities and \(T\) is reproduced up to total variation \(\nu\). Indeed the proof applies conditional on the entire flag and exceptional configuration and any supplied independent external variables. The algorithm uses only the indicated summaries of that configuration. This statement is a resampling result conditional on the supplied summaries, and does not require access to a sample of the flags given \(DT\) alone.

All retained records are sums of site functions of just the original label, with polynomially many polynomial-bit coordinates in \(b\). The ordinary label for a flagged site need not be generated. For a batch one can sample the original labels by fixed masks and recover all the integer and cleared-denominator sums by [[EXACT_FINITE_BOX_BANKS]], approximating cumulative probabilities to a sufficiently fine grid. These marginal approximations cost \(\nu\) by total variation coupling to the product experiment. In a larger calculation the same records can be included as terminal lists of [[ALL_FIXED_BREAKPOINTS]]. The inverse decomposition costs \(\widetilde O(N^2)\) for the fixed input list; the remaining per-column work is \(\operatorname{poly}(b)\). If the supplied metadata are malformed the finite procedures can give bounded fallback on rank, size or precision failures, since the proved guarantees only require the good product histories.

The argument at this point needs polynomial-in-\(N\) integer value bounds in fixed dimension and the availability of the additive metadata for the specified list. It does not yet supply a way to recover new metadata for arbitrarily chosen subsets conditional on a previous aggregate.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

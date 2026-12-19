# STATEMENT

**Lemma 32.** We extend [[AFFINE_LATTICE_POSTERIORS]] to the rank and polylogarithmic exception bound of [[HIGH_RANK_LATTICE]]. Two additional steps keep the per-query work polylogarithmic. A bounded random correction computes a Fourier inversion coin using only a few site lookups. A table for a fixed observation matrix handles intermediate lattice spacings in the conditional Gaussian proposal.

Write \(b=\lceil\log_2(N+1)\rceil^2\), let \(\nu\) stand for an error \(O_C(N^{-C})\) for every fixed \(C\), and let \(\widetilde O\) allow polynomial factors in \(b\). We count operations on polynomial-bit data in \(b\). Individual query costs below count indexed reads. In uniformly printed circuits use batched reads by sorting with the stored arrays. In particular, \(L\ge N^2\) calls take \(\widetilde O(L)\) total work including preprocessing. We also give separate preprocessing bounds.

# PROOF

## Label sums

There are \(\widetilde O(N)\) independent sites with at most \(b^{C_0-1}\) categorical labels each for a fixed \(C_0\ge2\). Site \(i\) has integer vectors \(a_{ia}\) and polynomial-bit rational probabilities \(p_{ia}\). Assume polynomially bounded vectors in fixed dimension \(d\). More generally \(d\le b\) and after subtraction of the most probable label at each site one can use the minor bounds of [[HIGH_RANK_LATTICE]]. Denote the sum by \(T=\sum_i a_{ia_i}\). Fix a polynomial-bit rational observation matrix \(D\) with \(\operatorname{poly}(b)\) rows.

In \(\widetilde O(N^2)\) preprocessing we mark labels with total probability \(\operatorname{poly}(b)\). For an initial product draw, retain the entire list of realised marked labels and the observation \(DT\). With probability \(1-\nu\) the list has size \(\operatorname{poly}(b)\). The initial draw can be forgotten. One can then sample \(T\) with the correct joint law with the retained data up to total variation \(\nu\), at cost \(\operatorname{poly}(b)\) per call. The same procedure returns a possible full lifted sum of ordinary labels in the representation below. Conditional on the retained data the error is bounded by \(\nu\) plus a posterior tail probability on good lists. Averages of this tail probability and probabilities of bad lists are \(\nu\). The result also holds with additional variables independent of the ordinary labels given the marked configuration. Only the aggregate posterior is claimed here.

Use the most probable label as zero, and mark all nonzero labels of probability below \(N^{-C}\) for a sufficiently large fixed \(C\). These have total mass at most one. Apply [[HIGH_RANK_LATTICE]] to all other nonzero differences \(a_{ia}-a_{i0}\) with weights \(p_{ia}\), marking its discarded labels. Use threshold exponents
\[
                 D_0=60+2C_0,\qquad H_0=400+10C_0 .
\]
Choose its rank coefficient \(\kappa\) as small as needed later. The ordinary differences are \(A v_{ia}\), with \(v_{i0}=0\) and \(v_{ia}\in\mathbb Z^r\). Write \(e_i\) for the total marked mass at site \(i\). Generate flags independently with probabilities \(e_i\), and use the marked conditional distribution on flagged sites \(H\). On unflagged sites the ordinary labels have probabilities \(q_{ia}=p_{ia}/(1-e_i)\). We round the \(q_{ia}\)'s to a common dyadic grid with relative error \(\nu\) on all positive probabilities, preserving the sum and zero probabilities. This is possible by the lower bound on positive ordinary probabilities and the base probability \(p_{i0}\ge b^{1-C_0}\). One may also round \(e_i\) and the marked conditional probabilities to dyadics of sufficiently high polynomial precision, changing the total law by \(\nu\). Use relative precision on all positive entries and complements, possible for polynomial-bit rational inputs. Below we allow these roundings in the experiment. Returning to the original law changes the joint error by at most another \(\nu\) by coupling. The observed sum satisfies
\[
       T=\sum_i a_{i0}+\sum_{i\in H}(a_{ia_i}-a_{i0})+A S,\qquad
                             S=\sum_{i\notin H}Y_i                   \tag{1}
\]
where \(Y_i\) has values \(v_{ia}\) and probabilities \(q_{ia}\). We need the law of \(S\) on the affine slice determined by \(DA\) and (1). The case \(r=0\) is immediate.

## Uniform estimates after marking

Denote by \(\mu_i,\Sigma_i\) the mean and covariance of the ordinary law at each site. Define
\[
       \Sigma_0=\sum_i(1-e_i)\Sigma_i,\qquad
       M_0=\sum_{i,a\ {\rm ordinary}}p_{ia}v_{ia}v_{ia}^\top,
       \qquad E_0(\theta)=\sum_{i,a\ {\rm ordinary}}
                               p_{ia}\|\theta\cdot v_{ia}\|_{\mathbb T}^2 .
\]
For a realised \(H\) write \(\mu=\sum_{i\notin H}\mu_i,\ \Sigma=\sum_{i\notin H}\Sigma_i\), and
\(E_H(\theta)=\sum_{i\notin H,a}q_{ia}\|\theta\cdot v_{ia}\|_{\mathbb T}^2\), over ordinary labels. These means and covariances can be obtained from stored totals by subtracting flagged records. The independent-copy variance identity gives
\[
                     b^{-C_0} M_0\preceq\Sigma_0\preceq 2M_0
\]
for large \(b\), using the base-label margin to absorb rounding. Thus every \(\Sigma_i\) has norm at most \(b^{-H_0+C_0}\) relative to \(\Sigma_0\), by the leverage bound in [[HIGH_RANK_LATTICE]].

Except for flag lists of probability \(\nu\) the following properties hold.
\[
\begin{aligned}
        &|H|\le \operatorname{poly}(b),\\
        &(1-b^{-30})\Sigma_0\preceq\Sigma\preceq(1+b^{-30})\Sigma_0,\\
        &E_H(\theta)\ge b^{D_0}/4\quad\text{whenever }E_0(\theta)>b^{D_0}.
\end{aligned}                                                        \tag{2}
\]
The first bound follows by the exponential upper tail for independent indicators with expected sum \(\operatorname{poly}(b)\). For the second, in any unit direction in the nominal metric the independent nonnegative contributions have expectation summing to one and individual bound \(b^{-H_0+C_0}\). The exponential estimate for relative deviation \(b^{-30}/2\) has failure at most \(2\exp(-c b^{H_0-C_0-60})\). A \(1/4\)-net of size \(9^r\) suffices for operator norm. For the last bound use a mesh of spacing \(N^{-C'}\) on the fundamental frequency cube with \(C'\) fixed large enough for energy errors at most one. This works by the polynomial size of the \(v_{ia}\) and \(r\le b\). The net has size \(\exp(O(b^2))\). At any point with \(E_0\ge b^{D_0}-1\) the independent site contributions to \(E_H\) are bounded by one and have summed mean \((1+O(\nu))E_0\). The probability of a fall below half this mean is at most \(\exp(-c b^{D_0})\). This proves (2).

On good lists take \(\Sigma=LL^\top\) with \(L\) the lower triangular Cholesky factor. Consequences of the lattice bounds are
\[
 \begin{split}
       &\max_{i,a}|L^{-1}v_{ia}|\le h,\qquad
                  h=2 b^{-(H_0-C_0)/2},\\
       &u^\top\Sigma u\ge b^{H_0-C_0}/2\qquad(0\ne u\in\mathbb Z^r),\\
       &\det L\le N^{C''}
 \end{split}                                                         \tag{3}
\]
for a constant \(C''\). By cofactors, diagonal-product bounds and the determinant lower bound from (4) of [[HIGH_RANK_LATTICE]], all these matrices and their inverses have polynomial-bit norm bounds. Use \(|v|_0=(v^\top\Sigma_0^{-1}v)^{1/2}\), \(B=b^2\) and \(T_f=b^6\). Set \(X_i=L^{-1}(Y_i-\mu_i)\) for unflagged sites. Then \(|X_i|\le2h\) and their covariance matrices \(C_i=L^{-1}\Sigma_i L^{-\top}\) sum to \(I_r\).

## A bounded coin for point probabilities

For an integer \(x\) with \(|x-\mu|_0\le B\) let \(z=L^{-1}(x-\mu)\) and
\[
        g(x)=\frac{\exp(-|z|^2/2)}{(2\pi)^{r/2}\det L}.
\]
We will produce a real random variable \(W_x\in[0.9,1.1]\) with
\[
                  \mathbb E W_x=\Pr(S=x\mid H)/g(x)+O(\nu).            \tag{4}
\]
The mean is \(1+o(1)\) uniformly. Also \(\Pr(|S-\mu|_0>B/2\mid H)=\nu\). The variable uses only \(\operatorname{poly}(b)\) operations and site lookups.

With bilinear complex products write
\[
      R_i(w)=\log\mathbb E e^{w\cdot X_i}-\tfrac12 w^\top C_i w,\qquad
                      R(w)=\sum_{i\notin H}R_i(w).
\]
Take the branch at zero. For \(|w|\le b^8\) the site exponential arguments are uniformly small. Taylor expansion, centring and \(\mathbb E|X_i|^2=\operatorname{tr}C_i\) give
\[
                     |R_i(w)|\le C h\,|w|^3\operatorname{tr}C_i .     \tag{5}
\]
Indeed the third-order exponential remainder is bounded by the right side, and the log correction is \(O(|w|^4(\operatorname{tr}C_i)^2)\), smaller by \(\operatorname{tr}C_i\le4h^2\). Thus \(\sup|R(w)|=o(1)\) in this range. The real estimate for the log moment gives the tail bound just stated by exponential Markov in each signed coordinate of \(L^{-1}(S-\mu)\), at level \(B/(4\sqrt r)\), using (2).

Tilt by \(e^{z\cdot L^{-1}(S-\mu)}\) and normalise. Here \(|z|\le2B\) and site probabilities change by factors between \(1/2\) and 2. The tilted characteristic function at \(2\pi\theta\) has modulus at most \(\exp(-c b^{-C_0}E_H(\theta))\), by keeping base-label pairs in the two-copy estimate of one minus the squared modulus. Where \(E_0>b^{D_0}\), (2) makes this at most \(\exp(-c b^{D_0-C_0})\). Everywhere else, by (2) of [[HIGH_RANK_LATTICE]], there is an integer \(u\) with \(|(\theta-u)\cdot v_{ia}|<1/4\) for all ordinary labels. Then all pair differences have absolute phase below \(1/2\) at \(\theta-u\), so the same estimate with all pairs bounds the tilted modulus by
\(\exp(-c(\theta-u)^\top\Sigma(\theta-u))\).

The region \(\xi=2\pi L^\top\theta\in[-T_f,T_f]^r\) injects into the frequency torus by the nonzero integer norm bound (3). Outside its image, the preceding bounds make the contribution in lattice inversion negligible even after multiplication by \((2\pi)^r\det L\), since every translate is outside the indicated cube. Use representatives in the cube's inverse image for its contribution. This avoids any assumption that this ellipsoid-scale region lies in the standard frequency cube. Undoing the tilt in the inversion formula as in [[AFFINE_LATTICE_POSTERIORS]] gives
\[
    \frac{\Pr(S=x\mid H)}{g(x)}
        = \int_{[-T_f,T_f]^r}
             \operatorname{Re}\exp(R(z+i\xi))\,
                 e^{-|\xi|^2/2}\frac{d\xi}{(2\pi)^{r/2}}+O(\nu).     \tag{6}
\]
In fact the quadratic term \((z+i\xi)\cdot(z+i\xi)/2\) cancels the linear phase \(i z\cdot\xi\) and the real tilt after extracting \(g(x)\). The omitted frequency bound under the normalised tilt is multiplied by \(e^{R(z)}\) when forming the ratio, uniformly bounded.

For the random correction precompute
\[
            t_i=\operatorname{tr}(\Sigma_0^{-1}\Sigma_i),\qquad
                     \Gamma=\sum_i t_i,\qquad \pi_i=t_i/\Gamma .
\]
Omit zero \(t_i\), which have identically zero \(R_i\), and set \(R_i=0\) at flagged sites in what follows. We have \(r\le\Gamma\le 2 b^{C_0}r\) by the flag probabilities and \(\operatorname{tr}C_i\le2t_i\) by (2). In particular (5) gives \(|R_i(w)|/\pi_i\le b^{-10}\) on the stated box. The \(\pi_i\) have a common polynomial-bit denominator by dyadic site data and the fixed rational inverse, so a cumulative table allows bounded-precision sampling by binary search.

Draw \(\xi\) standard Gaussian in \(\mathbb R^r\). Outside the integration cube return 1. Inside it, draw \(n\ge1\) with probability \(2^{-n}\), then \(n\) independent indices \(i_1,\ldots,i_n\) of law \(\pi\). Use
\[
                 W_x=1+\operatorname{Re}\left(
                    \frac{2^n}{n!}\prod_{j=1}^n
                      \frac{R_{i_j}(z+i\xi)}{\pi_{i_j}}\right).       \tag{7}
\]
Its conditional expectation inside the cube is \(\operatorname{Re}e^{R(z+i\xi)}\), and its absolute deviation from one is \(o(1)\) uniformly. The omitted Gaussian tail and truncating \(n\) at \(b^2\) give errors \(\nu\). This proves (4). All logarithms in (7) are on a fixed neighbourhood of 1 for good lists. Positive \(\pi_i\) are at least \(2^{-\operatorname{poly}(b)}\), and the number of factors used is polynomial in \(b\), so guard bits polynomial in \(b\) allow error \(\nu\). One may sample continuous normals from uniform quantiles rounded with polynomially many bits, restricting the quantiles away from tails of probability \(2^{-b^2}\). The derivative of the inverse there is at most \(2^{\operatorname{poly}(b)}\), and crossing the cube boundary has negligible probability. The elementary function and Cholesky evaluations have the same bit bounds by (3) and rational minor bounds. Clip the final variable to the stated interval on malformed inputs. On good inputs there is uniform slack for rounding.

## A reusable proposal for a fixed affine map

It remains to propose on the integer solutions of \(DAx=y\), where the right hand side is supplied by (1). The nominal matrix \(\Sigma_0\) and \(DA\) are fixed across calls. We construct tables using \(b^{O(r+1)}\) work and printing, with the absolute rank coefficient in this bound independent of \(\kappa\). We can thus make this cost \(N^\delta\) for any fixed \(\delta>0\) by choosing \(\kappa\) sufficiently small. Per call, after the site records above, only \(\operatorname{poly}(b)\) operations and table reads are needed.

Use integer normal form to write the integer solutions as an affine translate \(x_0+\Lambda\) of the homogeneous kernel lattice. Infeasibility gives fallback, and a unique solution needs no proposal. The inner product below is that of \(|\cdot|_0\), and a dual lattice is taken in its real span. Our target region is \(|x-\mu|_0\le B\). We prove high acceptance whenever this affine slice contains at least one point within \(B/2\) of \(\mu\).

First restrict the lattice in very long directions. For the current homogeneous lattice, use the approximate shortest-vector procedure in (3) of [[HIGH_RANK_LATTICE]] in its dual, with factor \(4\sqrt r\). If the returned primitive vector \(w\) has length less than \(1/(3B)\), every target point \(x=x_0+v\) satisfies
\[
                    \langle w,v\rangle
                           =\operatorname{round}\langle w,\mu-x_0\rangle .
\]
The left side is integral, and the difference before rounding is below \(1/3\). Impose this equation and replace the homogeneous lattice by its kernel, iterating until the lattice vanishes or the tested length is at least \(1/(3B)\). The directions depend only on the homogeneous lattice. At query time compute the needed right sides, with a current translate \(x_0\) satisfying the previous equations, and update the translate by integer normal form. No target point is lost. If dimension becomes zero, test its sole point against the target region and use fallback if outside.

For bit bounds one can lift the successive dual vectors to the original dual lattice. At a primitive kernel restriction the dual of the restricted lattice is the orthogonal projection of the old dual onto the smaller span. This follows by extending an integral linear form on a primitive sublattice to the ambient lattice. Lift each new short vector and size-reduce against the earlier lifts, in reverse Gram–Schmidt order. Its projection is the selected short vector and its earlier coefficients have absolute value at most \(1/2\), so all such lifts have norm \(O(\sqrt r/B)\) in the original dual span. In fixed original coordinates their bit lengths are polynomial in \(b\) by rational Gram and determinant bounds. One can recompute all homogeneous kernels and complements in the initial coordinates from these integral rows. In computing affine right sides use the same lifted rows, correcting for the known previous constraints. If there is an actual target point, all the integral right sides in these original rows have polynomial bit lengths by the original translate bounds and \(|x-\mu|_0\le B\). Thus normal form calls on these systems use only polynomial bits. A size cap can give fallback otherwise.

The remaining lattice has dual minimum at least \(\alpha=1/(12\sqrt r B)\). Every orthogonal projection off a primitive prefix of a basis has dual equal to the intersection of this dual with the projected space. In positive dimension \(s\) its dual minimum is still at least \(\alpha\), so its covolume is at most \((\sqrt s/\alpha)^s\) by disjoint half-box packing in the dual. Its primal minimum is at most \(s/\alpha\) by the same packing in the primal. Construct a basis by the projected approximate shortest procedure of [[HIGH_RANK_LATTICE]] and size reduction. All Gram–Schmidt lengths are therefore at most \(4r^{3/2}/\alpha\), and the whole reduced basis has individual lengths bounded by \(b^{10}\) for large \(b\).

Use the prefix of projected lengths \(\ell_j\le b^{-6}\) up to the first failure. Call this the short prefix. In the quotient \(\Lambda_q\) orthogonal to the short prefix within the remaining span, the minimum, if the dimension is positive, is at least \(b^{-6}/(4\sqrt r)\). Its basis vectors are the projections of the later columns and have length at most \(b^{10}\). Write its basis map as \(V\). Either the prefix or the quotient can be empty. All bases, Euclidean projections in the nominal inner product, and squared lengths use rational polynomial-bit computations.

Let \(x_0\) now be the restricted translate. Decompose \(\mu-x_0\) into its orthogonal residual to the whole remaining span of length \(d_0\), its projection \(c\) in the quotient, and a short-prefix component. Subtract a nearest integer in each quotient basis coordinate of \(c\), shifting \(x_0\) by the corresponding full basis columns. The new quotient projection lies in \(V[-1/2,1/2]^s\), with \(s=\dim\Lambda_q\), so \(|c|_0\le b^{12}\). Round the quotient coefficients to a regular grid of mesh at most \(b^{-50}\), giving \(c_g\) with \(|c-c_g|_0\le b^{-35}\).

Precompute for all grid centres the following finite tables. A common list of quotient integer tuples \(l\) contains every \(Vl\) of norm at most \(b^{13}\), and only vectors of norm at most \(b^{15}\). Use the diagonalisation boxes of [[HIGH_RANK_LATTICE]] with trial radius \(b^{13}\). The count is \(b^{O(r+1)}\) by packing balls of half the minimum separation in an enlarged ball of radius \(b^{15}+1\). Enumerate this finite list by integer feasibility and lexicographic successor searches, with coordinate bisection over the polynomial-bit bounds from the basis inverse. There are at most \(b^{O(r+1)}\) grid centres. At each centre tabulate the law on the common list with weights
\[
                         w_g(l)=\exp(-|Vl-c_g|_0^2/2).
\]
The table sizes and all construction calls cost \(b^{O(r+1)}\). Approximating each weight to relative \(\nu\) is possible with polynomially many bits since every exponent has magnitude at most \(b^{32}\). A cumulative table with binary search uses \(\operatorname{poly}(b)\) indexed reads. The grid weight differs from the actual quotient weight \(w(l)=\exp(-|Vl-c|_0^2/2)\) by a factor \(1+o(1)\) uniformly on the common list. All quotient choices compatible with any target point are included. Use the singleton zero tuple and weight one in dimension zero.

Propose \(l\) from this table. Fix the corresponding long integer coordinates. In reverse order along the short prefix draw an integer \(k_j\) with weights
\[
                            \exp(-\ell_j^2(k_j-c_j)^2/2),
\]
where \(c_j\) is the centre from orthogonal projection after subtracting the already chosen later columns. The total squared distance is
\[
                    d_0^2+|Vl-c|_0^2+\sum_j\ell_j^2(k_j-c_j)^2 .      \tag{8}
\]
For every real centre the one-dimensional normalising sum is \((\sqrt{2\pi}/\ell_j)(1+O(\nu))\), uniformly, by the Fourier series of the periodised Gaussian whose nonconstant coefficients relative to the constant are \(e^{-2\pi^2 m^2/\ell_j^2}\), \(m\ne0\). In particular the product of the conditional normalisers can be replaced by the fixed \(Z=\prod_j\sqrt{2\pi}/\ell_j\) up to relative error \(\nu\). The one-dimensional proposals can be sampled up to \(\nu\) by uniform integer rejection over \(|k_j-c_j|\le b^3/\ell_j+2\), accepting by the displayed weights. The tail beyond this range is \(\nu\) and mean acceptance is at least \(c b^{-3}\). Square roots in endpoints can be replaced by upper dyadic estimates within a factor two. The centres and integer choices have polynomial bit lengths by Gram–Schmidt, size reduction, the initial data bounds and at most \(b\) triangular substitutions. Cap the rejection trials by a sufficiently large polynomial in \(b\). Bounded uniform integers and the Bernoulli weights throughout use fair bits with error \(\nu\).

Reject outside \(|x-\mu|_0\le B\), using an exact rational squared-distance test. Within the target region accept by a Bernoulli coin with parameter
\[
           \frac12\,\frac{w(l)}{w_g(l)}
              \exp\!\left(\frac{|x-\mu|_0^2-|L^{-1}(x-\mu)|^2}{2}\right)
              W_x .                                                 \tag{9}
\]
The exponents differ by \(o(1)\) on this region by (2). Hence the coin lies in \([0.3,0.7]\) for large \(b\) on good lists. Conditional on \(x\) the random correction uses independent randomness. From (4), (8) and the proposal normalisers, the accepted point probabilities are proportional to \(\Pr(S=x\mid H)\) on the slice within relative error \(\nu\), before negligible total errors from finite sampling. The normalising constant of the lattice Gaussian in the numerator is common to all candidates.

For completeness suppose there is a slice point of distance at most \(B/2\). Some included tuple has \(d_0^2+|Vl-c|_0^2\le B^2/4\). The probability under the long proposal of \(d_0^2+|Vl-c|_0^2>B^2/2\) is at most \(2 b^{O(r+1)} e^{-B^2/8}=\nu\) by comparison to that tuple. The short residual sum in (8) exceeds \(B^2/2\) with probability \(\nu\), by a union bound on the conditional one-dimensional Gaussian tails at \(B/\sqrt{2r}\). Thus the acceptance probability is bounded below by a constant. Take \(b^2\) independent attempts, using a bounded fallback on exhaustion. The total error per good slice is at most \(\nu\) plus the posterior probability of \(|S-\mu|_0>B/2\). On slices with no close point this inequality holds trivially. Averaging proves the claim using the tail from (5) and the good-list event (2). The finitely many arithmetic routines may use deterministic size caps and bounded defaults throughout.

## Retaining a sparse list

The required list of marked outcomes can be supplied as additive site records. Give each possible marked outcome a distinct positive integer identifier of polynomial magnitude. Store the count and the sums of successive powers of the realised marked identifiers through the deterministic \(\operatorname{poly}(b)\) cap in (2). If the count exceeds the cap, use fallback. Otherwise Newton identities recover the monic polynomial with exactly those distinct integers as its roots, with polynomial bit lengths. Isolate its integer roots by interval bisection at half-integers. For example, at a half-integer \(t\) the sign variations in the coefficients after translation by \(t\) count the roots above \(t\). This follows from Descartes' rule for the positive and negative arguments, since all roots are real and nonzero after translation and the two variation counts sum to at most the degree. At each depth only intervals with roots need to be kept. Thus the list is recovered in \(\operatorname{poly}(b)\) work. The observed integer sum, power sums and count can be produced by [[EXACT_FINITE_BOX_BANKS]] for a batch of original categorical draws. Rounding cumulative probabilities to the bank grid to negligible error changes the batch marginal laws negligibly.

All arrays required across queries consist of the fixed site data, the cumulative importance table, and the tables of the fixed nominal projection problem. The first two have size \(\widetilde O(N)\), and the last have size at most \(N^\delta\) for any chosen fixed \(\delta>0\) with a suitably small rank coefficient. Once the lift has been computed the same tables can be built for additional fixed observation maps at this latter cost per map, reusing the site records. The argument does not require a deterministic evaluation of the high-dimensional point probability to relative error \(\nu\), since the bounded random coin supplies that precision in expectation.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

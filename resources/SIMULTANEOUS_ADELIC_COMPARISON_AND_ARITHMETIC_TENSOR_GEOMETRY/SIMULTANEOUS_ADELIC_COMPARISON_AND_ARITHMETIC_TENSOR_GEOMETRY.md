<!-- page 1 -->

# Simultaneous adelic comparison and arithmetic tensor geometry

OpenAI · December 14, 2026 · [PDF](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf) · [LaTeX source](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build)

## Abstract

We compare geometric and local values of nonzero tensors with algebraic integer entries and indices placed in the plane. One geometric functional and one probability law per prime work for every tensor at every positive scale. The sum of the expected losses is bounded by the scale times the average logarithmic Frobenius norm at infinity. In a limit of finite rings we construct measurements on frequency intervals. When independent inputs range over the full ring in a common sector and are initially recorded only at height zero, the cost of measuring a polynomial depends on it only through the least rescaled valuation of its nonconstant coefficients.

## 1. Introduction

An integral matrix can lose rank on reduction modulo a prime. How much can it lose at all primes together? To count the depth of divisibility as well, we give each prime power a weight that depends on a positive scale $\lambda$. We use natural logarithms throughout.

Here is the comparison for an integer matrix $T$ of rank $q>0$ with nonzero Smith factors $d_1,\ldots,d_q$. Write $|p|_p=p^{-1}$ and let $\|T\|_{\mathrm F}$ be the Euclidean norm of the array of entries. For every $\lambda>0$,

$$
\sum_p \log\frac{q}{\sum_{j=1}^q |d_j|_p^\lambda}
      \ \le\ \lambda\log\|T\|_{\mathrm F}.
$$

At a given prime the denominator tends to the rank modulo $p$ as $\lambda$ tends to infinity. At finite scale each Smith factor contributes $p^{-\lambda\operatorname{ord}_p(d_j)}$. For a scalar the inequality is the product formula.

For tensors with three or more indices there is no general Smith form. In *arithmetic tensor geometry* [20] we place the indices at points in the plane and evaluate the resulting tensor. The placement specifies which indices we can manipulate together. For a matrix with its indices one unit apart, the geometric value is $\log q$ and the local value at $p$ is the logarithm of the denominator above.

We prove a simultaneous comparison for tensors with algebraic integer entries. A single geometric functional and a probability law of local functionals at each prime work for every tensor and every positive scale. The total expected loss is bounded by $\lambda$ times an archimedean height. We then use changes in value to measure the cost of recording functions of the same input at different points. For a polynomial in independent inputs we compute this cost on prescribed frequency intervals.

<!-- page 2 -->

### 1.1. Tensor functionals

A *placed tensor* over a field $k$ is a finite array with each index, or *leg*, assigned to a point of $\mathbb R^2$. Its *format* specifies the points and the positive dimensions of the legs. We use coordinate bases. Legs may be permuted, legs at a point grouped in the product basis, and one-dimensional legs inserted or removed. A scalar has no legs. Products are tensor products, with all placements retained [19, Section A1].

Equip $k$ with a real additive nonarchimedean valuation $\mathrm{val}$, possibly trivial, with $\mathrm{val}(0)=+\infty$. Locally, *integral* means of nonnegative valuation.

In the operations below $S$ is a finite nonempty set of points containing the positions of all nontrivial legs under consideration.

**Definition 1.1 (Restriction and direct sum).** Group the legs at each point of $S$, using trivial factors at missing points. A *restriction* of $T\in\bigotimes_{x\in S}V_x$ is $(\bigotimes_{x\in S}f_x)T$ for linear maps $f_x:V_x\to W_x$. It is integral if all entries of all the maps are integral. A *map at a point* acts at just that point.

The *direct sum on $S$* of a nonempty finite family of tensors uses the direct sum of the spaces at each point. Sum the images of the tensors under the coordinate inclusions. Distinct summands thus occupy disjoint blocks at *every* point of $S$.

The set of points matters. Two legs at one point can be contracted by $e_i\otimes e_j\mapsto\delta_{ij}$. At distinct points a restriction to scalars on these legs has coefficients $a_i b_j$, so it cannot perform the contraction in dimension greater than one.

For $n=(\cos\theta,\sin\theta)$ set

$$
h_S(n)=\max_{x\in S}n\cdot x,\qquad
 W(S)=\tfrac12\int_0^{2\pi} h_S(n)\,d\theta.
$$

This normalized mean width [7, Example 10 and Equation (3)] equals half the perimeter of the convex hull, counting a segment twice. Indeed, projecting its boundary onto $n$ gives total variation $2(h_S(n)+h_S(-n))$, to whose integral each edge of length $d$ contributes $4d$. Thus $W$ vanishes on a singleton and is distance on a pair. For $w>0$ put

$$
\operatorname{soft}_w(a_1,\ldots,a_m)
   =w\log\sum_{j=1}^m e^{a_j/w},\qquad
 \operatorname{soft}_0(a_1,\ldots,a_m)=\max_j a_j,
$$

with $e^{-\infty}=0$ and $\log 0=-\infty$.

**Definition 1.2 (Tensor functional).** A *tensor functional* $\Pi$ assigns a real number to each nonzero placed tensor over $k$ and $-\infty$ to each zero tensor. It obeys three rules.

(i) Values add under products, and $\Pi(c)=-\mathrm{val}(c)$ for scalars.

(ii) An integral map at a point cannot increase the value.

(iii) A direct sum on $S$ has value $\operatorname{soft}_{W(S)}$ of the summand values.

### 1.2. The simultaneous comparison

Fix an algebraic closure $\overline{\mathbb Q}$. A *geometric* tensor functional on it uses the trivial valuation and is homogeneous of degree one under positive dilation of the points. For a prime $p$ and scale $\lambda>0$, a *local* tensor functional at a place $v\mid p$ uses the valuation $-\lambda\log|\cdot|_v$, with $|p|_v=p^{-1}$. We use pointwise convergence of absolute values and of tensor functionals.

<!-- page 3 -->

For a number field $K$ and a place $v$ over $v_0$ of $\mathbb Q$ use the weights $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$, including at infinity. The archimedean size of a nonzero tensor over $K$ is

$$
h_\infty(T)=\frac{1}{[K:\mathbb Q]}
       \sum_{\sigma:K\hookrightarrow\mathbb C}\log\|\sigma T\|_{\mathrm F}.
$$

Each embedding has the same number of extensions, so enlarging $K$ leaves the average unchanged. In global statements, integral entries are algebraic integers.

Write $T;\mathbf x$ to display the list of positions of the legs of $T$. A single random choice at each prime will suffice for every scale. To scale the weight of the coefficients by a factor $\lambda$, we first divide all distances by $\lambda$ and then multiply the entire value by $\lambda$.

**Theorem 1.3 (Simultaneous adelic comparison).** There is a geometric tensor functional $H$ over $\overline{\mathbb Q}$ and, for each prime $p$, a Borel probability law on pairs $(v,P_1)$ consisting of a place $v\mid p$ of $\overline{\mathbb Q}$ and a local tensor functional at $v$ of scale one. On every number field $K$ the induced place has distribution $(n_w)_{w\mid p}$.

For each pair in the support, the formula

$$
P_\lambda(T;\mathbf x)=\lambda P_1(T;\mathbf x/\lambda)
                  \qquad(\lambda>0) \tag{1.1}
$$

gives a local tensor functional at $v$ of scale $\lambda$, continuous in $\lambda$ for pointwise convergence. For every nonzero integral placed tensor $T$ and every $\lambda>0$,

$$
P_\lambda(T)\le H(T),\qquad
 \sum_p\mathbb E_{\lambda,p}\big[H(T)-P_\lambda(T)\big]
                 \le\lambda h_\infty(T). \tag{1.2}
$$

The first inequality holds on the entire support of the law at each prime, simultaneously for all $T$ and $\lambda$. Here $\mathbb E_{\lambda,p}$ is expectation under the induced law of $(v,P_\lambda)$.

At fixed scale we also write $P$ or $P_{v,\lambda}$ for a realization in the support. For an integral scalar $c\ne0$ the loss is $-\lambda\log|c|_v$, giving equality in the sum by the product formula.

**One law for all tensors.** OpenAI [19, Theorem A.1] constructed comparison laws over each totally imaginary number field. Section 4.3 of [23] gives a common geometric functional over $\overline{\mathbb Q}$ and a height inequality using local suprema. A different local functional may approach the supremum for each tensor. We pass the laws themselves to $\overline{\mathbb Q}$. Several functionals may occur at the same place, but we can now evaluate all tensors in a construction at the same realization, even at different scales, before taking expectations.

**Rank and height.** Place the two indices of the opening matrix at distance one. Unimodular row and column maps and their inverses are integral at every prime. After projecting off zero rows and columns, which can be reinserted integrally, we have the direct sum of the $d_j$. Thus $H(T)=\log q$ and $P(T)=\log\sum_j|d_j|_p^\lambda$, proving the asserted bound. For instance, $\operatorname{diag}(1,p^m)$ with $m$ a positive integer has loss $\log(2/(1+p^{-m\lambda}))$ at $p$ even though its entries are relatively prime.

Rank also enters height inequalities in Arakelov geometry. Bost and Künnemann [5, Proposition 3.4.1] bounded the normalized Arakelov degree of a line in a tensor product of two Hermitian vector bundles by the sum of their normalized maximal slopes. Bost and Chen [4, Proposition 4.2] sharpened that bound by subtracting $\tfrac12\log q$ when a generator of the line has rank $q$. Gaudron and Rémond [13, Theorem 1.3] bounded the infimum of heights of nonzero tensors over the algebraic closure from below using the corresponding infimum for one factor and the maximal slope of the other. In Theorem 1.3 the height of a fixed integral tensor controls the total expected loss in its value at finite places.

<!-- page 4 -->

**Shared labels and transmission.** For any positive integer $q$ the *shared label* $D_S(q)=\sum_{j=1}^q\bigotimes_{x\in S}e_j$ is a direct sum of $q$ copies of $1$. Thus every tensor functional satisfies $\Pi(D_S(q))=W(S)\log q$. In particular, $\Pi(D_S(2))/\log 2$ is the mean-width diversity of $S$ defined by Bryant and Tupper [7, Example 10 and Equation (3)]. See also Zhou [36, Section 3.2, p. 56, after (16)]. For two distinct points this tensor is called a *wire*. When the two ends coincide we still use the two legs of $\sum_j e_j\otimes e_j$ at the common point. This wire has value zero, since integral maps there create it from $1$ and recover $1$ by extracting a diagonal entry. Multiplying by a wire and contracting at $x$ moves a leg of dimension $q$ from $x$ to $y$ at cost at most $\|y-x\|\log q$. Moving it back gives the same bound in the opposite direction. Hence every nonzero array has a Lipschitz continuous value in its placements.

**Bounds from entries.** A nonzero map at a point increases the value by at most the largest scalar value of its entries. Divide by an entry attaining that value to make the map integral. Ordinary addition in a common format folds the blocks of a direct sum together by integral maps. Thus the value of a sum of $m$ tensors is at most $W(S)\log m$ above the largest summand value. We call this the ordinary sum bound. Applying these observations to the coordinate expansion and projecting for the reverse bound, we obtain for any array with $N$ entries on nonempty $S$

$$
\max_j\Pi(T_j)\ \le\ \Pi(T)\
 \le\ \operatorname{soft}_{W(S)}\bigl((\Pi(T_j))_{j=1}^N\bigr)
 \le\ \max_j\Pi(T_j)+W(S)\log N . \tag{1.3}
$$

**The cost of a record.** Consider a nonzero tensor $T=\sum_x S(x)$ with summands in a common format, where $x$ runs over assignments of finitely many variables with finite alphabets. To record a function $f$ of the assignment at a point $a$, append a basis vector $[f(x)]_a$ indexed by its value. This gives

$$
T'=\sum_x S(x)\otimes[f(x)]_a,\qquad c_\Pi=\Pi(T')-\Pi(T).
$$

The cost $c_\Pi$ is nonnegative, since summing over the new index recovers $T$. If $f$ is already recorded at $a$, we can copy it there for free. If it is recorded elsewhere, a wire bounds the cost of a copy.

For integral $T,T'$, the cost at a finite place involves two evaluations at the same sample. Its deviation from the geometric cost is the difference of the two losses in (1.2). Taking the absolute value *before* averaging gives

$$
\sum_p \mathbb E_{\lambda,p}|c_{P_\lambda}-c_H|
       \le \lambda\big(h_\infty(T)+h_\infty(T')\big).
$$

If the existing records already distinguish all assignments, the two heights agree. Adding the new record then only moves entries to new coordinates. We will use this observation to measure the cost of a computation while retaining control of the norms. In Corollary 11.13 we use the same comparison of two losses to compute a geometric increment from local ones.

### 1.3. Tensor restriction and shared labels

What plays the role of rank when the legs occupy more than two points? Strassen's asymptotic spectrum grew out of the study of matrix multiplication [29, 30]. Fix a field and a finite set $S$ of at least two points. A *spectral point* is a nonnegative invariant $F$ of tensors on $S$ that preserves zero and one, adds under direct sums on $S$, multiplies under tensor products and cannot increase under restriction. Strassen's criterion says that $F(U)\le F(T)$ for every spectral point if and only if there are positive integers $m_n$ with $\log m_n=o(n)$ such that for every $n\ge1$, $U^{\otimes n}$ is a restriction of the direct sum on $S$ of $m_n$ copies of $T^{\otimes n}$. For this formulation see [34, Definition 3.1 and Theorem 3.22]. For matrices these rules force rank. Over $\overline{\mathbb Q}$ the geometric functional in Theorem 1.3 gives the spectral point $T\mapsto\exp(H(T)/W(S))$.

<!-- page 5 -->

Group the legs of a nonzero tensor by point and fix a probability vector of weights on the resulting legs. To compute the logarithm of Strassen's upper support functional [31], maximize the weighted average of the marginal entropies over distributions on the nonzero entries, then minimize over choices of bases. For complex tensors, Christandl, Vrana and Zuiddam [8, Section 3.4] constructed spectral points whose logarithms are maxima of the same average over the entanglement polytope of Walter, Doran, Gross and Christandl [33]. Take each leg in turn as the row index of a matrix. Its squared singular values in decreasing order, normalized to sum to one, give the probability vector for that leg. The polytope consists of the tuples obtained after simultaneous changes of bases and their limits. Using Hirai's duality theorem [16, Theorem 3.19], Sakabe, Doğan and Walter [25, Theorem I.1] proved that these singleton quantum functionals agree with the upper support functionals.

Which points share an index matters even for products of diagonals. Give each edge of a finite connected hypergraph on at least two vertices an independent binary label shared by its vertices. Vrana and Christandl [32, Theorem 1] showed that the largest asymptotic number of common bits per copy obtainable by complex tensor restrictions is the minimum number of edges crossing a nontrivial cut.

On each finite set of at least two points, take a positive multiple of the logarithm of a spectral point. Suppose that adjoining unused points leaves all values unchanged. On the whole plane, if each binary wire has value $\log 2$ times its Euclidean length, then a shared label on $S$ must have value $W(S)\log q$ [21, Theorems 1.1 and 5.3]. Even when a tensor carries other data, copying a $q$-valued label from a nonempty set $A$ of points where it is recorded to a further set $B$ costs at most $(W(A\cup B)-W(A))\log q$ in geometric value [20, Corollary 4.1]. Proposition 3.5 gives this bound also for the local functionals.

### 1.4. What does a polynomial reveal?

Transmission along a wire costs the same in either direction. To distinguish a high reading from a low one we want downward copying to be free. Fix a vertical unit vector $e$ and a *sector* $I$, a closed arc of positive length in the open semicircle $n\cdot e>0$. We will retain only the directions in $I$ in the width integral. Starting with just the record $\sum_{x=1}^q[x]_0$ at the origin, a copy at $he$ will then cost

$$
h_+\,\omega(I)\log q,\qquad
 d\omega(n)=(n\cdot e)\,d\theta/2,\qquad h_+=\max(h,0).
$$

More generally, take several variables in this sector, each recorded at the origin. For a copy of a function of these variables at $he$, the method of types [9] gives an upper bound with $\log q$ replaced by the Shannon entropy [27] of the function under independent uniform assignments (Proposition 3.17).

**From powers to frequencies.** Suppose a locally integral input $x$ is recorded at the origin, the *floor*. At height $h>0$ we can make a different kind of reading. Choose $u$ of valuation $s>0$ and append a leg at $he$ with entries $((ux)^i)_{i\ge0}$, using increasing finite truncations. To produce this leg, share a diagonal matrix with entries $u^i$ between the two points and contract at the floor against the powers $x^i$. Before restricting directions, the direct sum rule gives the limiting value of this matrix as

$$
h\log\sum_{i\ge0}e^{-is/h}=-h\log(1-e^{-s/h}).
$$

<!-- page 6 -->

How much of this value belongs to a given sector? How much of another reading at a different height and valuation does it cover?

For the local calculation fix a prime $p$. We take two limits in order, using nonprincipal ultrafilters. For each positive integer $b$ use a local functional of scale $\lambda_b>0$ at $p$, with $b\lambda_b$ bounded. For example, take number fields $K_N$ increasing to $\overline{\mathbb Q}$ and form the finite rings obtained by reducing their locally integral elements modulo elements of valuation at least $N$. Section 7.4 also allows formal parameters in these rings. A *fresh* ring variable ranges independently over the entire ring at each finite stage and has only its record at the floor. From the change in value we subtract the contribution of the reading at input zero, retaining any auxiliary variables. We call the resulting cost the *increment*, and its value on a fresh variable the *capacity*.

First let $N$ tend to infinity. The increasing precision makes the choice of lifts immaterial for the power reading, and the growing number of distinct residues lets the total capacity over all directions attain the diagonal bound. We show that the capacity on $I$ is the integral of the height

$$
(h-s/\rho)_+
$$

against a measure on $I\times(0,\infty)$ independent of $h,s$ (Theorem 7.12 and (7.10)). We call the continuous variable $\rho>0$ the frequency or radius. For readings of the same input in this sector at floor zero, the joint height is the pointwise maximum of the heights. A power reading starts at frequency $s/h$ and extends to infinity. To isolate a bounded interval we need heights that can also decrease. For a nonzero integral scalar $c$ of the system, reading $cx$ in place of $x$ subtracts $\mathrm{val}(c)/\rho$ from the height before clipping at the floor. On a bounded range of $1/\rho$, subtracting a sufficiently large multiple of $1/\rho$ makes any Lipschitz function of this variable nonincreasing. By lowering the floor to avoid clipping and inverting the operation on a suitable range of readings, we obtain the desired heights (Section 8).

**Windows.** Write $\rho=r/b$ and let $b$ tend to infinity. A valuation $s$ in the height formula now appears as $bs$, and the capacity measure tends on compact intervals of positive radii to $d\omega(n)\,dr/r$ (Section 10.1). A *window* at floor zero specifies a bounded measurable height $F(n,r)\ge0$, zero outside such an interval. Its capacity on a fresh ring variable is

$$
\int_I\int_0^\infty F(n,r)\,\frac{dr}{r}\,d\omega(n).
$$

Given a first window $F$, the largest additional increment of a second window $G$ on the same input in the same sector is this integral with $(G-F)_+$ in place of $F$ (Theorem 10.3).

**Polynomial inputs.** Let $Q(X)=\sum_\nu c_\nu X^\nu$ have a fixed finite set of possible exponents and coefficients $c_\nu=(c_{\nu,b})_b$ that are scalars of this system. In the example without formal parameters these are sequences of locally integral algebraic numbers. Put

$$
\beta=\min_{\nu\ne0}\lim_b b\,\mathrm{val}(c_{\nu,b}),
$$

with $\beta=+\infty$ for a constant polynomial. On independent fresh ring variables in the same sector, Theorem 13.7 computes the increment of reading $F$ on $Q$ by replacing the integrand $F(n,r)$ in the capacity formula by

$$
(F(n,r)-\beta/r)_+ .
$$

<!-- page 7 -->

Figure 1.1 illustrates the formula for a rectangular window. An infinite $\beta$ gives zero. In particular, if one nonconstant coefficient has rescaled valuation zero, the polynomial gives full capacity on every window. This holds even for a many-to-one function such as a power. The range of the fresh variables and the order of limits are important here. Over a fixed finite field different frequencies can encode the same information.

![Figure 1.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-1.1.png)

**Figure 1.1.** A window of height one on $1\le r\le8$ with $\beta=2$. The horizontal scale is logarithmic. The shaded part above the curve has area $\int_2^8(1-2/r)\,dr/r=\log 4-3/4$ in natural logarithmic units. Multiply by $\omega(I)$ for the increment.

### 1.5. How the argument fits together

The local computation of Theorem 13.7 works with a given functional at each stage. It uses convexity and the extension to formal variables from Section 2. The height inequality of Section 2.4 and the integral representatives of Section 6.7 address a separate problem. To make comparisons at several places we need a single finite tensor.

**From a global inequality to local measurements.** Section 2 takes limits of the geometric functionals and the local laws at scale one over a sequence of number fields. Dilation gives all scales. Convexity in the positions then gives a bound for the first-order loss at zero (Corollary 2.2). The placewise height estimate in [22, Section 9.2] allows different terms of lower geometric value to be removed at different places. Our polynomial version uses linear inequalities on the exponents to select whole groups of coefficients. We combine the local corrections in one tensor by simultaneous approximation (Theorem 2.11).

Section 3 turns the placement of an index into a choice of directions. Place copies of the index far away and subtract their common cost. What remains is sensitive to movement in a prescribed angular sector. This subtraction preserves the height inequality for polynomial tensors with records distinguishing the assignments (Proposition 3.21).

A computation *supplies* a reading if its increment is zero even after extending the computation with further variables and factors (Definition 4.8). For two readings with additive symmetries, Section 4 asks for the largest extra cost of the second when the first is supplied. The maximum is attained by applying the second reading directly to the input variable of the first (Proposition 4.13).

Section 5 proves that this maximum adds exactly under subdivision of the sector. Section 6 uses such subdivisions to pass readings through multiplication gates. For integral circuits over a ring free of finite rank over $\mathbb Z$, take inputs of bounded size recorded at a common floor. We construct integral values of controlled size whose reductions in every finite quotient can replace the outputs in readings up to a prescribed height. Lifting the pieces of a residue calculation can introduce a carry. The entropy bound makes the cost of recording these rare carries small (Section 6.7).

<!-- page 8 -->

**From discrete powers to intervals.** Knowing the total capacity of a power reading for every displacement determines its distribution over sectors by angular additivity and monotonicity (Theorem 7.12). Section 8 compares the capacity between successive heights to prove the maximum rule for joint readings, then constructs readings with measurable height profiles. Section 9 treats multiplication. A frequency $\rho$ in direction $n$ gives a vector $\rho n/(n\cdot e)$. To supply a reading on a product, we compare the output height times its frequency with the sum of the corresponding input quantities for every decomposition of this vector into input vectors.

Section 10 takes the limit at small radii giving windows, using the logarithmic density of Lemma 7.15. Suppose $b\lambda_b=\kappa>0$ is fixed and $q$ is a positive power of $p$. For a window with $rF(n,r)\le\kappa\log p$ at floor zero, the relation $x^q=x$ in $\mathbb F_q$ identifies radii differing by a factor $q$. Integrating the maximum along each such orbit over one period of logarithmic length $\log q$ gives the exact capacity there (Theorem 10.12).

**Computing the increment.** At each index $b$, Section 11 uses one polynomial tensor for several primes. Send powers of a perturbed input and subtract the contribution at zero. This gives a tent-shaped window in each local limit (Theorem 11.5).

For several linear forms, append the coordinate rows and maximize the sum of the heights over bases of rows, penalizing each basis by the rescaled valuation of its determinant divided by the radius. The integral of the excess over the coordinate basis bounds the joint increment, with equality for independent fresh residue labels of sufficient size (Proposition 11.11). Now take fixed algebraic integer coefficients, labels given by zero and roots of unity, and tents in a common band fitting each residue field of characteristic $p$. At scales $\lambda_b=b^{-4}$ the expected losses are summable, so the local and geometric increments approach one another almost surely. Since $b\lambda_b\to0$, the penalties for nonsingular bases vanish in the geometric limit (Corollary 11.13).

For products we fix total degrees in many tensor copies. Linear symmetries bound the increment from below by an average over the ways of distributing those degrees. This yields a harmonic mean bound for inputs from different sectors. Isolating one nonconstant monomial of least rescaled coefficient valuation then gives the exact polynomial formula in a common sector (Sections 12–13). Section 14 estimates the loss at a finite-field product when the input readings must fit into one period.

Finally, Section 15 constructs higher-order readings on finite quotients of unramified integer rings with residue field $\mathbb F_q$. For instance, return to $b\lambda_b=\kappa>0$ and take a sufficiently precise quotient. At floor zero an order-$j$ reading of constant height $h$ on $[r_0,qr_0)$, with $r_0>0$ and $qr_0h\le\kappa\log p$, records the first $j$ residue digits at height $h$. Its capacity on a shorter interval is still $j$ times the ordinary capacity. Theorem 15.5 transfers readings between inputs whose residues are related by Frobenius. Its product rule allows even two ordinary input readings to supply a second-order reading at the output. For input heights constant on fixed intervals, Section 15.9 minimizes the total input capacity under a sufficient condition from this rule.

<!-- page 9 -->

## Contents

- 1. Introduction (p. 1)

<!-- page 10 -->

- Part I. Adelic comparison and directional measurements (p. 10)

- 2. Simultaneous comparison and polynomial deformations (p. 10)

- 3. Taps and cone values (p. 23)

- 4. Probes and reading increments (p. 34)

- 5. Angular decomposition and limits of probes (p. 47)

- 6. Circuits with prescribed angular sectors (p. 56)

- Part II. From powers to windows (p. 71)

- 7. The Bose law for powers in a valued field (p. 71)

- 8. The lattice of momentum profiles (p. 82)

- 9. Multiplication of profiles (p. 90)

- 10. Windows and the logarithmic circle of a finite field (p. 96)

- 11. Realizing a window by a polynomial tensor (p. 103)

- Part III. Products, polynomials and jets (p. 115)

- 12. A lower bound for reading increments on products (p. 115)

- 13. Degrees of queries and linear symmetry (p. 122)

- 14. The deficit of multiplication over a finite field (p. 135)

- 15. Witt jets of a window (p. 140)

### Principal formulas

- Simultaneous comparison — Theorem 1.3, p. 3

- First-order loss — Corollary 2.2, p. 14

- Height inequality with Newton cuts — Theorem 2.11, p. 19

- Maximum cost of a second reading — Proposition 4.13, p. 40

- Integral shadows of circuits — Lemma 6.30, p. 67

- Capacity of a power query — Theorem 7.12, p. 78

- Capacity and defect of windows — Theorem 10.3, p. 97

- Folding windows over a finite field — Theorem 10.12, p. 102

- Realization of a tent window — Theorem 11.5, p. 104

- Joint cost of linear forms — Proposition 11.11, p. 111

- Geometric limit for linear forms — Corollary 11.13, p. 113

- Harmonic mean bound for products — Theorem 12.1, p. 115

- Exact cost for polynomials — Theorem 13.7, p. 131

- Multiplication over a finite field — Theorem 14.3, p. 136

- Witt jets and Frobenius collisions — Theorem 15.5, p. 141

- Joint cost at several orders — Corollary 15.21, p. 157

## Part I. Adelic comparison and directional measurements

## 2. Simultaneous comparison and polynomial deformations

We first prove Theorem 1.3. To understand how the loss changes with the scale, we prove that the value is convex when all the legs move simultaneously along prescribed segments. This gives the first-order loss at scale zero and, in particular, a bound on the total rank drop of the opening matrix.

We then assign valuations to indeterminates. A polynomial tensor can have many presentations, obtained by writing its coefficients as specializations of further polynomials. We want to use a different presentation at each of several places while retaining one global height estimate. The key will be to extract the value of a polynomial tensor from coefficients of its high tensor powers.

### 2.1. Passage to the algebraic closure

We use the comparison over number fields at scale one. We will take limits of the geometric functionals and the local laws along a common sequence of fields, then recover every scale by dilation.

*Proof of Theorem 1.3.* *Comparison over one field.* Let $K$ be a totally imaginary number field. Theorem A.1 of [19] supplies a geometric tensor functional $H_K$ on $K$, homogeneous of degree one in the placement, and distributions of functions $P_v$ on tensors over the completions $K_v$. We take scale one and use the Radon laws constructed in [19, Section A9], so the supports have full measure. At infinite places we use these functions only in the two inequalities quoted below. The width in that theorem is $\sqrt{2\pi}\,\mathbb E\max_{x\in S}x\cdot g$ for a standard planar Gaussian $g$. The mean radius is $\sqrt{\pi/2}$ and the direction is independent and uniform, giving precisely $W(S)$. The geometric functional there is invariant under nonzero scalar multiplication and additive on products, hence zero on nonzero scalars. Its maps at a point and direct sums obey Definition 1.2. At finite $v$ the operator norm for the maximum norm is the largest absolute value of an entry. Thus the contraction rule there is the integral rule, the scalar value is $\log|c|_v$, and the direct-sum parameter is $W(S)$. Restrict these functionals at finite places to $K$.

For a nonzero tensor $T$ over $K$, let $F_v(T)$ be the maximum norm at finite $v$ and the Frobenius norm at infinite $v$. The two inequalities of [19, Theorem A.1(3)] are

$$
P_v(T)\le H_K(T)+\log F_v(T),\qquad
 \sum_v n_v(\mathbb E P_v(T)-H_K(T))\ge0 .
$$

For integral $T$ we have $F_v(T)\le1$ at every finite place, so $P_v(T)\le H_K(T)$ there. In the second inequality move the finite terms to the right and bound the infinite terms by the first inequality. This gives

$$
\sum_{v\nmid\infty}n_v(H_K(T)-\mathbb E P_v(T))
 \le\sum_{v\mid\infty}n_v(\mathbb E P_v(T)-H_K(T))
 \le h_\infty(T).
$$

Both embeddings at a complex place give the same Frobenius norm. Choose $v\mid p$ with probability $n_v$, then draw a functional from the law at $v$. This gives the required pair laws over $K$.

<!-- page 11 -->

*Compactness and compatible limits.* The choices over different fields need not agree. Exhaust $\overline{\mathbb Q}$ by an increasing sequence of totally imaginary number fields $K_j$, for instance by including $\sqrt{-1}$ at the first step. At each fixed level the space of all tensor functionals for the trivial valuation is compact metrizable. Indeed (1.3) confines every nonzero evaluation to a compact interval, and the axioms define closed conditions in the product of these intervals. Evaluations on tensors placed at rational points already separate points by the wire bound. These evaluations are countable, so they embed the compact space in a countable product. For fixed $p$, the same reasoning applies to the space of pairs, since there are only finitely many choices of $v$ at this level.

Choose a subsequence along which $H_{K_j}|_{K_i}$ converges for every $i$. Restriction is continuous, so the limits agree on overlaps. They define a homogeneous tensor functional $H$ on $\overline{\mathbb Q}$, since each axiom uses only finitely many coefficients.

For each $p$, regard the law at level $j$ as a law on the product of the pair spaces over all $i$, using its restrictions for $i\le j$ and arbitrary fixed pairs for $i>j$. The product is compact metrizable, so its probability measures are weakly sequentially compact by Prokhorov's theorem [24, Section 1.5, Theorem 1.12]. By a further diagonal extraction we obtain limiting laws for all $p$. For any two levels the compatibility condition is closed and holds eventually with probability one. Thus the support consists of coherent families, which identify homeomorphically with pairs over $\overline{\mathbb Q}$. The local degree formula gives the announced place distribution. Indeed, for $w\mid p$ on any subfield $K\subseteq K_j$ the sum of the weights $n_v$ for $v\mid w$ on $K_j$ is $n_w$, independently of $j$.

For each nonzero integral $T$ and $\epsilon>0$, all sufficiently late laws give probability one to $P(T)\le H(T)+\epsilon$, by convergence of the geometric functionals. This condition is closed, so it holds throughout the limiting support. Letting $\epsilon$ tend to zero gives domination for every such $T$ on that same support. This avoids taking an uncountable intersection of events of probability one. The support has full measure by metrizability and separability. For the expectation bound first retain only finitely many rational primes, pass to the weak limit using continuity of the evaluations, and then use nonnegativity. This proves (1.2) at scale one.

*All scales on one probability space.* Sections H9–H10 of [19] rescale a single sample over a number field for dyadic numbers of copies. We use this change of scale for every $\lambda>0$ over $\overline{\mathbb Q}$. Define $P_\lambda$ by (1.1). Products and restrictions commute with the change of placement, and the scalar value becomes $\lambda\log|c|_v$. The direct sum rule follows from

$$
W(S/\lambda)=W(S)/\lambda,\qquad
 \lambda\operatorname{soft}_{w/\lambda}(a_j)
       =\operatorname{soft}_w(\lambda a_j)\quad(w\ge0).
$$

At each fixed scale this change is a homeomorphism of pair spaces, with inverse given by the reciprocal dilation. In particular the induced law has support equal to the image of the original support. Continuity in $\lambda>0$ follows from the wire bound. By homogeneity of $H$,

$$
H(T;\mathbf x)-P_\lambda(T;\mathbf x)
   =\lambda\bigl(H(T;\mathbf x/\lambda)-P_1(T;\mathbf x/\lambda)\bigr).
$$

Apply the scale-one inequalities at $\mathbf x/\lambda$. The archimedean size is independent of placement, giving both assertions. ∎

### 2.2. Convexity under simultaneous motion

The rescaling in (1.1) moves all legs at once. The wire bound controls each separate motion. To compare losses at different scales, we need convexity along paths where every leg has its own velocity. Consider the two ends of a $q$-wire translated by a common vector. The distance stays constant. Applying separate midpoint inequalities would average in the two configurations with just one end translated, whose distances can be arbitrarily large. The key to joint convexity is to drive the coefficients of these two configurations to zero. We use the exterior algebra argument of [21, Lemma 3.2 and Proposition 3.3] in the form of [22, Section 10.1], which gives integral maps and an induction that halves the unwanted coefficients. We give the midpoint argument for the axioms of Definition 1.2.

<!-- page 12 -->

**Lemma 2.1.** For any tensor functional and any fixed nonzero array, the value is jointly convex in the positions of its legs. Translating all the legs by the same vector leaves the value unchanged.

*Proof.* It suffices by continuity to prove the midpoint inequality. We induct on the number of moving legs, starting with none. The induction statement covers all arrays and any number of stationary legs. Select one moving leg of dimension $q>1$ whose endpoints are at distance $d>0$. A trivial leg or a stationary leg can be omitted from the count. Write $N_{ij}$, $i,j\in\{0,1\}$, for the four values of the tensor $T$ in which the selected leg is at endpoint $i$ and the other legs are in configuration $j$. Put

$$
\Delta=N_{01}+N_{10}-N_{00}-N_{11},\qquad
 c=\tfrac12(N_{00}+N_{01}-N_{10}-N_{11}).
$$

We will bound the value at the joint midpoint by

$$
\tfrac12(N_{00}+N_{11})+a\Delta \tag{2.1}
$$

first for $a=1/4$, then for each successive halving of $a$. The coefficients of $N_{00},N_{11}$ are $1/2-a$ each and those of $N_{01},N_{10}$ are $a$ each. At $a=1/4$ we get the average of all four entries. To halve $a$ we will split a tensor power into two summands. For each summand we can replace one off-diagonal bound $N_{ij}$ by $N_{ij}-\Delta/2$. We prove this recurrence for either sign of $\Delta$, since the summands may have different signs of their own excess. The parameter $c$ is the difference of the two row means. It will balance the two estimates at the midpoint.

**An exterior decomposition.** We will attach a wire to $T^{\otimes n}$ and split the product using the exterior degrees $l-1$ and $l+1$ on either side of a chosen degree $l$. The dimensions of these exterior powers will realize the adjustments $c$ and $-c$ in the wire values. Group corresponding legs of $T^{\otimes n}$. The selected leg now has dimension $Q=q^n$. With $1\le l\le Q-1$, write

$$
R=\binom Ql,\qquad R_\pm=\binom Q{l\pm1}.
$$

Choose $l$ so that, as $n\to\infty$,

$$
\frac d n\log(R_\pm/R)=\pm c+o(1). \tag{2.2}
$$

Indeed, $|c|\le d\log q$ by the wire bound. For $c>0$ take $l=\lfloor Q e^{-nc/d}\rfloor$, which is at least one and less than $Q$ for large $n$. The ratios are $(Q-l)/(l+1)$ and $l/(Q-l+1)$, giving (2.2) even when $l=1$. For $c<0$ reflect the choice for $-c$ about $Q/2$, and for $c=0$ take a middle level.

Place an $R$-wire between the two endpoints, with indices $A,B$ at endpoints 0 and 1. Identify its two bases with the standard basis of $\bigwedge^l k^Q$. Write $L_u$ for exterior multiplication on the left by $e_u$, and $D_v$ for contraction by $e_v^*$. On degree $l$ we have

$$
\delta_{uv}\operatorname{Id}=D_v L_u+L_u D_v .
$$

<!-- page 13 -->

Taking the product of $T^{\otimes n}$ with the wire and using this identity on the selected index gives the sum of two arrays $T_+$ and $T_-$. For example

$$
(T_+)_{A,B,u,\ldots}
   =\sum_{v=1}^Q(D_vL_u)_{BA}(T^{\otimes n})_{v,\ldots},
$$

and $T_-$ uses $L_uD_v$. The index $u$ occupies the moving point, while $A,B$ remain fixed.

The identity says exactly that $T_++T_-=T^{\otimes n}\otimes D_{\{0,1\}}(R)$, where $0,1$ denote the two endpoint positions. Thus, for our functional $\Pi$,

$$
p_\pm=\frac{\Pi(T_\pm)-d\log R}{n},
 \qquad
 \Pi(T)\le\max(p_+,p_-)+\frac{W(S)\log2}{n}.
$$

Here $S$ contains the occupied points, including the two fixed endpoints, so the error tends to zero at every placement under consideration. We may omit any zero summand.

**Two computations for each summand.** Keep the other legs fixed and write $N(t)$ for the original value at fraction $t$ along the selected segment. With an $R$-wire on each of the two subsegments, one can perform the entire operation $D_vL_u$ or $L_uD_v$ at $t$. The two incoming wire indices and the old index $v$ give the new index $u$ by an integral map at a point. The wire values sum to $d\log R$, so both normalized values are bounded above by $N(t)$.

For a second computation, perform the contraction $D_v$ at an endpoint, with the selected leg of $T^{\otimes n}$ there. The exterior degrees along the two wires are shown below. At a point marked by an operator we use its matrix entries for the map, keeping the free indices indicated above.

$$
\begin{array}{c@{\qquad}ccccc}
 &0&\text{first wire}&t&\text{second wire}&1\\
 \hline
 T_+ & A & l & L_u & l+1 & D_v\\
 T_- & D_v & l-1 & L_u & l & B
\end{array}
$$

In the first row $D_v$ produces $B$ from $v$ and the degree-$(l+1)$ index. In the second it produces $A$ from $v$ and the degree-$(l-1)$ index, using the transposed matrix entries. All maps have entries in $\{0,1,-1\}$. For $T_+$ only the second wire changes dimension, so the change in wire value is $(1-t)d\log(R_+/R)$. For $T_-$ it is $td\log(R_-/R)$. Using (2.2) gives

$$
\begin{aligned}
 p_+(t)&\le N(1)+(1-t)c+o(1),\\
 p_-(t)&\le N(0)-tc+o(1).
 \end{aligned} \tag{2.3}
$$

**Eliminating the off-diagonal terms.** When the other legs are at their midpoints, induction gives $N(i)\le (N_{i0}+N_{i1})/2$. At $t=1/2$ the two resulting upper bounds in (2.3) agree up to $o(1)$, since

$$
\frac{N_{10}+N_{11}}2+\frac c2
 =\frac{N_{00}+N_{01}}2-\frac c2
 =\frac{N_{00}+N_{01}+N_{10}+N_{11}}4 .
$$

Passing to the limit proves (2.1) for $a=1/4$.

Suppose (2.1) holds for some $0<a\le1/4$ for all tensors with this many moving legs, for either sign of $\Delta$. Apply it separately to $T_+$ and $T_-$, selecting the leg indexed by $u$. Grouping copies of each original leg leaves the number of moving legs unchanged. The added legs are fixed, and the coefficients of the bound are nonnegative and sum to one, so it holds also for the normalized values. Each normalized endpoint entry is at most $N_{ij}$ by the first computation. For $T_+$ at $01$ and $T_-$ at $10$, respectively, the second computation gives the alternative bounds

$$
N_{11}+c=N_{01}-\Delta/2,\qquad
 N_{00}-c=N_{10}-\Delta/2
$$

<!-- page 14 -->

up to $o(1)$. Use the corresponding alternative in each summand. Since the coefficient of that entry is $a$, the resulting bound in both cases is (2.1) with $a/2$ in place of $a$, up to $o(1)$. Let $n\to\infty$ at each step, then let $a\downarrow0$. This proves joint midpoint convexity. Finally the value under common translation is convex and bounded on all of $\mathbb R^2$ by (1.3), hence constant. ∎

The common choice in (1.1) now lets us compare losses at different scales before taking expectations.

**Corollary 2.2 (First-order loss).** Fix a nonzero integral placed tensor $T$. At every prime and every pair in the scale-one support of Theorem 1.3, the loss

$$
L_T(\lambda)=H(T)-P_\lambda(T)
$$

is concave and nondecreasing on $(0,\infty)$, and $L_T(\lambda)/\lambda$ is nonincreasing there. In particular

$$
D_T:=\lim_{\lambda\downarrow0}\frac{L_T(\lambda)}{\lambda}
 \in[0,+\infty],\qquad
 \sum_p\mathbb E_{1,p} D_T\le h_\infty(T).
$$

For this $T$ the limit is finite almost surely at each prime.

*Proof.* For $0<s<1$ and $\lambda=s\lambda_1+(1-s)\lambda_2$ with $\lambda_i>0$, write

$$
\frac{\mathbf x}{\lambda}
  =\frac{s\lambda_1}{\lambda}\frac{\mathbf x}{\lambda_1}
   +\frac{(1-s)\lambda_2}{\lambda}\frac{\mathbf x}{\lambda_2}.
$$

Apply Lemma 2.1 to $P_1$ and multiply by $\lambda$. This proves convexity of $P_\lambda(T)$, hence concavity of $L_T$. By (1.2) the loss is nonnegative. A negative secant slope would force negative values far enough to the right. For $0<u<v$, interpolate between $\epsilon\in(0,u)$ and $v$, using $L_T(\epsilon)\ge0$, then let $\epsilon\downarrow0$ to obtain $L_T(u)\ge (u/v)L_T(v)$. Divide (1.2) by $\lambda$ and use monotone convergence under the scale-one laws and in the sum over primes. ∎

For the opening matrix, differentiating the logarithm at zero gives the first-order loss at $p$,

$$
D_T=\frac{\log p}{q}\sum_{j=1}^q\operatorname{ord}_p(d_j)
     \ \ge\ \frac{\log p}{q}\bigl(q-\operatorname{rank}(T\bmod p)\bigr).
$$

The inequality counts the Smith factors divisible by $p$. Summing over the primes gives

$$
\sum_p \bigl(q-\operatorname{rank}(T\bmod p)\bigr)\log p
           \le q\log\|T\|_{\mathrm F}.
$$

### 2.3. Gauss valuations and coefficient extraction

We would like to use a scalar of any prescribed valuation, even outside the value group of the original field. For instance, we can give the multiplier in a power reading any positive valuation if we use an indeterminate. We must extend both the valuation and the tensor functional to the enlarged field.

Here $H$ is the geometric functional of Theorem 1.3 and $P$ may be any local tensor functional over $\overline{\mathbb Q}$ at a finite place and positive scale.

<!-- page 15 -->

**Definition 2.3 (Weighted Gauss valuation).** For $\Pi=H$ or $P$, let $\mathrm{val}$ be its valuation. To each indeterminate $U_j$ assign a real weight $t_j$. The Gauss valuation on polynomials and its extension to fractions are given by

$$
\mathrm{val}_t\left(\sum_e a_eU^e\right)
       =\min_e(\mathrm{val}(a_e)+t\cdot e),\qquad
 \mathrm{val}_t(f/g)=\mathrm{val}_t(f)-\mathrm{val}_t(g)\quad(g\ne0).
$$

Indeed in a product the lexicographically first minimizing exponent of each factor gives, at their sum, the unique minimizing pair with that sum. Thus valuations add under multiplication. Each calculation uses only finitely many indeterminates.

For a scalar polynomial its value is the maximum of the values of its monomials. For a tensor the value of an ordinary sum can exceed that of the largest summand. We can still extract the value from coefficients by taking tensor powers. The value scales linearly with the power, while the number of possible exponents grows only polynomially, so the error from summing over exponents vanishes per copy.

**Definition 2.4 (Tensor functional with formal parameters).** For the weights of Definition 2.3, a Gauss extension of $\Pi$ is a tensor functional on the rational function field for $\mathrm{val}_t$ agreeing with $\Pi$ on all constant tensors.

We select an extension by requiring that the normalized maximum over coefficients of tensor powers recover every polynomial value. This requirement also determines the values on fractions by clearing denominators.

**Proposition 2.5 (Gauss extension).** Let $\Pi$ be the geometric functional $H$ of Theorem 1.3 or any local tensor functional over $\overline{\mathbb Q}$ at a finite place and positive scale. For any real weights $t$ there is a Gauss extension $\Pi_t$ on $\overline{\mathbb Q}(U)$ with the following property. For a nonzero polynomial tensor $T$ of total degree at most $D$ in $d$ indeterminates ($D,d$ nonnegative integers), on a finite nonempty set of points $S$, put

$$
f_n(\Pi,t;T)=\frac1n\max_e
       \big\{\Pi([U^e]T^{\otimes n})-t\cdot e\big\}.
$$

For every $n\ge1$,

$$
\left|\Pi_t(T)-f_n(\Pi,t;T)\right|
 \le \frac{W(S)}n\log\binom{nD+d}{d}. \tag{2.4}
$$

In particular $\Pi_t(T)=\lim_n f_n(\Pi,t;T)$ is jointly convex in the placements and the weights for nonzero polynomial $T$. At every fixed rational-function tensor and fixed weights the extended value is measurable in the original functional.

At a finite place we will first treat weights in the value group by evaluation. For each finite list of polynomials we can choose tuples on which they all have their Gauss valuations. We recall how to pass to a limit as the list varies.

**Definition 2.6 (Ultrafilter limit).** An ultrafilter on a set is a maximal family of subsets with the finite intersection property. Its members are called large. A family indexed by this set converges along the ultrafilter to a point if the preimage of every neighborhood of the point is large.

Finite intersections of large sets are large, and for each subset either it or its complement is large. Any family with the finite intersection property extends to an ultrafilter by Zorn's lemma. On an infinite set one obtains a nonprincipal ultrafilter by requiring all cofinite sets to be large. A family of points in a compact Hausdorff space has a unique limit along an ultrafilter. Indeed the closures of the images of all large sets have common intersection, and every neighborhood of a point of this intersection has large preimage. Hausdorff separation gives uniqueness.

<!-- page 16 -->

*Proof of Proposition 2.5.* We first construct the extension by evaluation for a functional at a finite place and weights in its value group. Interpolation will show that all such realizations give the same formula with a uniform error. This is what permits passage to arbitrary weights and to the geometric functional.

**Generic evaluation.** Let $P$ be a tensor functional at a finite place. If $t_j=\mathrm{val}(a_j)$ for nonzero $a_j$, the substitution $U_j\mapsto a_j U_j$ reduces the problem to weight zero, including the formula for $f_n$. At weight zero choose an ultrafilter on $d$-tuples in the valuation ring such that the residues belong to each given nonempty Zariski open subset of residue affine space on a large set. The residue field is infinite because the valued field is algebraically closed. Thus any finite intersection of these opens has a residue point, which we can lift. A nonzero polynomial, divided by a coefficient of minimum valuation, has a nonzero reduction. Consequently each rational function is defined and has its Gauss valuation upon evaluation on a large set. Take the ultralimit of $P$ on the evaluated arrays. For a nonzero array the entry valuations are fixed on a large set, so the limit is finite by (1.3). All tensor identities and all required integrality conditions for any one axiom hold upon evaluation on a common large set. Thus we have a functional extending $P$.

**Uniform interpolation.** Let $B$ be the resulting value of $T$ and $M_n=\binom{nD+d}{d}$. The coefficient expansion of $T^{\otimes n}$ has at most $M_n$ terms. Evaluation at any locally integral tuple and the ordinary sum bound give $nB\le n f_n(P,0;T)+W(S)\log M_n$ on taking the limit. Conversely, for each $\eta>0$, the tuples at which $T$ has value at most $B+\eta$ form a large set. Their residues are Zariski dense, since this large set meets the large set prescribed by every nonempty open subset. Evaluations there span the dual of the residue polynomials of degree at most $nD$, since no nonzero such polynomial vanishes on a dense set. Choose $M_n$ tuples giving a basis of this dual. The monomial evaluation matrix has determinant a unit in the valuation ring, so its inverse has integral entries. Each coefficient is therefore a sum of $M_n$ integral scalar multiples of evaluated tensor powers. The ordinary sum bound gives

$$
P([U^e]T^{\otimes n})
   \le n(B+\eta)+W(S)\log M_n
$$

for every coefficient. Letting $\eta\downarrow0$ proves (2.4) in the case under consideration.

**Passage to limits.** The value groups at finite places contain $\lambda(\log p)\mathbb Q$, which is dense in $\mathbb R$. At any fixed prime, $P_\lambda$ converges pointwise to $H$ almost surely as $\lambda\downarrow0$. Indeed, Corollary 2.2 gives this convergence simultaneously on the countable set of integral tensors at rational points, on a set of full measure. The wire bound is independent of $\lambda$, so convergence extends to all real placements. Clearing denominators then gives convergence on every tensor, since each fixed nonzero scalar has value $\lambda\log|c|_v\to0$.

Approximate $\Pi,t$ by functionals at finite places and corresponding value-group weights as above, keeping the functional fixed in the finite-place case. For each fixed $n$ the finitely many values on nonzero coefficients in $f_n$ converge. Write $B_j$ for the extended value of $T$ in approximation $j$. Passing to the limsup gives

$$
\limsup_{j\to\infty}\big| B_j-f_n(\Pi,t;T)\big|
      \le \frac{W(S)}n\log\binom{nD+d}{d}.
$$

<!-- page 17 -->

Since the right side tends to zero, the sequence $B_j$ is Cauchy and its limit satisfies (2.4). Clearing a common denominator gives convergence of values also for arrays of fractions, by convergence of their scalar valuations. All the axioms pass to the limit. For a map integral in the limit, bound the increase before passage to the limit by its largest scalar entry value, whose limit is at most zero.

The coefficient formula is unchanged on adjoining more variables. Thus the extensions on finite tuples with the prescribed weights agree on common subfields, also for fractions by scalar clearing. They define an extension for any family of variables, since each axiom involves only finitely many of them. Joint convexity follows from Lemma 2.1 by taking finite maxima and a pointwise limit. The same formula gives measurability, extended to fractions by scalar clearing. ∎

The local construction requires no assumption about membership in a support. The comparison laws entered in approximating $H$.

### 2.4. A height inequality with Newton cuts

We return to the laws of Theorem 1.3 and use the same weights on the variables at every place. For a polynomial tensor with integral coefficients we can bound the sum of the expected losses using just the archimedean norms on the unit circles. This is the estimate we will use in Corollary 11.13.

We prove a more flexible inequality in which we can use a different presentation of the polynomial at each of finitely many places. As in [22, Section 9.2], we seek a decomposition at each such place into a term of small geometric value and a term of controlled norm. Here we obtain the decomposition by cutting the set of exponents of a polynomial.

**Tensors with denominators.** We will combine the local corrections into a single tensor over a number field $K$, which may introduce denominators. Fix $\lambda>0$. Write $\|\cdot\|_w$ for the maximum norm at a finite place $w$ of $K$ and the Frobenius norm at infinity. For $w\mid p$ let $\mathbb E_w$ denote expectation under the law for $(\lambda,p)$ conditional on inducing $w$ on $K$. This event has probability $n_w$.

For every nonzero tensor $Y$ over $K$, we have

$$
P(Y)\le H(Y)+\lambda\log\|Y\|_w \tag{2.5}
$$

on the support over $w\nmid\infty$, and

$$
\sum_{w\nmid\infty} n_w\,\mathbb E_w[H(Y)-P(Y)]
 \le \lambda\sum_{w\mid\infty} n_w\log\|Y\|_w . \tag{2.6}
$$

For the first bound let $\mathfrak a$ be the fractional ideal generated by the entries and $\mathfrak p_w$ the prime of $w$. Choose $b\in\mathfrak a^{-1}\setminus\mathfrak p_w\mathfrak a^{-1}$. Then $bY$ is integral and $b\mathfrak a$ is the unit ideal locally at $w$, so $|b|_w\|Y\|_w=1$. Apply the first inequality of (1.2) to $bY$ and cancel the scalar. For the second bound use any nonzero $b\in K$ clearing the denominators. Condition on the places of $K$ in the second inequality of (1.2) for $bY$. The scalar terms cancel by $\sum_w n_w\log|b|_w=0$. This changes only finitely many terms of the convergent sum over finite places.

**Choosing a coefficient.** To apply (2.6) to a polynomial tensor, we extract a coefficient of a high power that nearly attains its value per copy.

<!-- page 18 -->

**Definition 2.7 (Weighted geometric value).** Let $K$ be a number field and $T(X)\ne0$ a tensor with entries in $\mathcal O_K[X]$. Give the finite tuple $X$ of variables real weights $t$. The *weighted geometric value* is $C=H_t(T)$, with the extension of Proposition 2.5. The valuation is trivial on the coefficients, and the variables retain their Gauss weights.

Since the coefficients of every tensor power are integral, Theorem 1.3 and Proposition 2.5 give

$$
P_t(T)\le C \tag{2.7}
$$

on every support. The choice of radii in estimating the norm of our coefficient is important.

For example, suppose at an infinite place we have a Frobenius norm bound $e^M$ for $T$ on the product of circles of log radii $\rho$. Let $\alpha$ attain the maximum defining $f_n(H,t;T)$. Cauchy's estimate bounds the log norm of $[X^\alpha]T^{\otimes n}$, divided by $n$, by $M-\rho\cdot\alpha/n$. On the other hand, using the same coefficient at weights $t+\rho$ gives

$$
H_{t+\rho}(T)\ge C-\rho\cdot\alpha/n-o(1)
$$

by (2.4). Thus we can use $\lambda(M+H_{t+\rho}(T)-C)$ as the contribution of this place in the limit. For $T=X^\gamma T_0$ with $T_0$ constant, the change $-\rho\cdot\gamma$ in geometric value exactly cancels the change in log norm.

Now write $T(X)=S(X,d)$, with $S(X,U)$ polynomial in additional variables $U$. Our coefficient becomes a sum

$$
A=[X^\alpha]T^{\otimes n}
   =\sum_\beta d^\beta[X^\alpha U^\beta]S^{\otimes n}.
$$

The norm estimates on $S$ may be useful for only some of these terms. We want to discard a sum $L$ with

$$
H(L)-t\cdot\alpha\le n(C-\delta)+o(n)
$$

for a fixed $\delta>0$, and bound the norm of $A-L$. The strict drop ensures that removing $L$ preserves the geometric value per copy, by the ordinary sum bound in both directions. Specializing $U$ in stages lets us prove the drop for whole groups of terms.

**Definition 2.8 (Places of deformation and chains of specializations).** Let $\mathcal B$ be a finite set of places of $K$ containing all infinite places. We call these the *places of deformation*. Use the norms and conditional expectations of (2.5) and (2.6).

At each $v\in\mathcal B$ we make the following choices independently, suppressing $v$ from the notation.

(i) Choose a finite ordered tuple $U$ of additional variables and a polynomial tensor $S(X,U)$ over $K$ in the format of $T$. Choose $d\in K^{|U|}$ such that $S(X,d)=T(X)$.

(ii) A *chain* is a finite list of states. In state $i$ we keep a prefix of $U$ formal and evaluate the remaining coordinates at $d$, obtaining $S_i$. Give the state a mass $m_i\ge0$ and a real vector $w_i$ of added weights on $X,U$, zero on the evaluated coordinates. Extend $t$ by zero on $U$ and put $C_i=H_{t+w_i}(S_i)$. Each $S_i$ is nonzero since it specializes further to $T$. We allow empty prefixes, the full prefix, and an empty list.

(iii) Choose a real vector $\rho$ of log radii satisfying

$$
\rho\ \ge\ (0,\log|d|_v)+\lambda^{-1}\sum_i m_i w_i \tag{2.8}
$$

coordinatewise, with $\log 0=-\infty$ on the right. Choose a real bound $M$. At an infinite place require $\|S\|_v\le e^M$ on the product of complex circles of radii $\exp\rho$, using the embedding at that place. At a finite place assume the Gauss norm bound

$$
\big\|[(X,U)^e]S\big\|_v\le \exp(M-\rho\cdot e)
 \qquad\text{for all exponents } e.
$$

<!-- page 19 -->

Define the contribution of this place to be

$$
G_v=\lambda M+\sum_i m_i(C_i-C).
$$

The calculation with Cauchy's estimate at an infinite place takes $S=T$ with no additional variables and one state of mass $\lambda$ and added weights $\rho$.

**Definition 2.9 (Newton cut).** For a chain as in Definition 2.8, consider the exponents $e$ occurring in $S^{\otimes n}$. Each state cuts their normalized set by a linear inequality

$$
C_i+w_i\cdot(e/n)\le C-\delta
$$

with a small margin $\delta>0$. We call these *Newton cuts*.

On the indicated side the state gives a decrease in geometric value for whole groups of terms with the same formal exponents. Using prefixes ensures that groups from different states are nested or disjoint, so we can remove their union without losing this decrease. On the remaining side of every cut, the weighted sum of the reverse inequalities will give the required norm bound via (2.8).

**Example 2.10 (Two nested specializations).** Place the two legs of $S=\operatorname{diag}(1,U_1,U_2)$ at distance one and specialize at $d=(1,1)$. Then $T=I_3$ and $C=\log3$. Keep $U_1$ formal in the first state and both variables formal in the second. Give the states added weights $(\log2,0)$ and $(0,\log2)$, respectively. By the direct sum rule both have $C_i=\log(1+1/2+1)=\log(5/2)$. With $\delta=\log(6/5)-(\log2)/5>0$, the two cuts on an exponent $(a,b)$ in $S^{\otimes n}$ are

$$
a\le n/5,\qquad b\le n/5.
$$

Arrange the terms in rows indexed by $a$ and columns indexed by $b$. The first state estimates a whole row, since $U_2$ has already been evaluated. The second estimates individual entries. To discard the union, take every row with $a\le n/5$, then the entries with $b\le n/5$ in the other rows. This uses each estimate on an intact group, even where the cuts overlap.

**Theorem 2.11 (Height inequality with Newton cuts).** Let $K$ be a number field, $T(X)\ne0$ a tensor over $\mathcal O_K[X]$ and $t$ real weights on $X$. For every $\lambda>0$ and every choice of deformation data as in Definition 2.8, with $C=H_t(T)$, one has

$$
\sum_{v\notin\mathcal B}n_v\,\mathbb E_v[C-P_t(T)]
 \ \le\ \sum_{v\in\mathcal B} n_v G_v. \tag{2.9}
$$

In particular, if $\|T\|_{\mathrm F}\le e^M$ on the product of unit circles in every embedding, then $\sum_p\mathbb E_{\lambda,p}[C-P_t(T)]\le\lambda M$.

The cuts can discard different terms at different places, while the global inequality (2.6) requires a single tensor over $K$. We will multiply each discarded sum by a scalar close to one at its own place and close to zero at the other places under consideration. The next lemma lets us ask for arbitrarily accurate approximation while limiting the loss at each prime in the denominator.

**Lemma 2.12 (Simultaneous approximation).** Fix finite disjoint sets $\mathcal B,\mathcal T$ of places of $K$, with $\mathcal B$ containing every infinite place. Given $R,\delta,\lambda>0$, there is a finite set $\mathcal P$ of rational primes lying under no place of $\mathcal B\cup\mathcal T$ with the following property. For all sufficiently large integers $n$ there are a positive integer $m$ supported on $\mathcal P$ and scalars $c_v=z_v/m$, $z_v\in\mathcal O_K$, for $v\in\mathcal B$ such that

<!-- page 20 -->

$$
|c_v-\mathbf 1_{\{v=w\}}|_w\le e^{-Rn}
       \quad(w\in\mathcal B\cup\mathcal T) \tag{2.10}
$$

and

$$
\frac{\lambda}{n}\log|1/m|_p\le\delta/2
 \qquad(p\in\mathcal P). \tag{2.11}
$$

*Proof.* Take a positive integer $C_0$ such that $|C_0|_w\le e^{-R}$ at every finite $w\in\mathcal B\cup\mathcal T$. For any positive integer $m$ supported away from these places, the finite conditions in (2.10) are congruences on $z_v$ to $m$ or $0$ modulo powers of prime ideals, since $m$ is a unit at these places. Solve them by the Chinese remainder theorem. Addition of $C_0^n\mathcal O_K$ preserves them. In the product of the archimedean completions the remaining choices for $c_v$ therefore include a translate of $(C_0^n/m)\mathcal O_K$. In the maximum of the archimedean norms this lattice has covering radius $O_K(C_0^n/m)$, by scaling a bounded fundamental parallelepiped of $\mathcal O_K$. Thus a large $m$ permits approximation at infinity. To limit its size at each prime, choose a fixed set $\mathcal P$ of rational primes avoiding the specified finite places and take

$$
m=\prod_{p\in\mathcal P}
          p^{\lfloor n\delta/(2\lambda\log p)\rfloor}.
$$

This gives (2.11), while $\lim_n n^{-1}\log m=|\mathcal P|\delta/(2\lambda)$. Taking the latter greater than $R+\log C_0$ makes the covering radius $o(e^{-Rn})$, proving (2.10) at infinity too. ∎

*Proof of Theorem 2.11.* The last assertion follows by taking only the infinite places for deformation with $S=T$, empty chains and zero log radii. For the general bound fix a finite set $\mathcal T$ of places outside $\mathcal B$ where we wish to bound the expected losses, and fix $\delta>0$. We shall choose a coefficient $A$ of a large tensor power and a correction $L_v$ at each $v\in\mathcal B$. The cuts put the geometric value of $L_v$ strictly below that of $A$ and bound the norm of $A-L_v$ at $v$. Lemma 2.12 will then let us combine the corrections without exhausting the margin $\delta$.

**The coefficient.** Choose $\alpha=\alpha(n)$ realizing the maximum in $f_n(H,t;T)$ and put

$$
A=[X^\alpha]T^{\otimes n},\qquad
 \bar\Pi(Y)=\frac{\Pi(Y)-t\cdot\alpha}{n},\qquad
 r_v(Y)=\frac{\lambda}{n}\log\|Y\|_v.
$$

The same $\alpha$ is used for every tensor $Y$ in this calculation. By (2.4),

$$
\bar H(A)=C+o(1),\qquad \bar P(A)\le P_t(T)+o(1) \tag{2.12}
$$

uniformly in the functionals at the finite places. All sums of polynomially many tensors below are taken on a fixed finite set of points. Their normalized values are bounded above by the largest individual normalized value plus $o(1)$, since after division by $n$ the ordinary sum bound contributes $O(\log n)/n$. The analogous upper bound for $r_v$ follows by the triangle inequality. We will also use the normalized form of (2.5),

$$
\bar P(Y)\le\bar H(Y)+r_w(Y)\qquad(w\nmid\infty). \tag{2.13}
$$

**Removing groups of monomials of small value.** At $v\in\mathcal B$ write the chosen coefficient as

$$
A=\sum_\beta D_e,\qquad
 D_e=d^\beta[X^\alpha U^\beta]S^{\otimes n},\qquad
 e=(\alpha,\beta).
$$

<!-- page 21 -->

Use the whole finite range of possible exponents, allowing zero terms. If state $i$ retains the first $k$ variables, write $U'=(U_1,\ldots,U_k)$ and use primes for the corresponding prefixes of $d,\beta$. The group indexed by $\gamma$ has sum

$$
Y_{i,\gamma}
   =\sum_{\beta'=\gamma} D_{(\alpha,\beta)}
   =(d')^\gamma [X^\alpha (U')^\gamma] S_i^{\otimes n}.
$$

Nonzero scalar factors leave $H$ unchanged. Applying (2.4) to $S_i$ gives, for every $e$ in this group,

$$
\bar H(Y_{i,\gamma})\le C_i+w_i\cdot e/n+o(1).
$$

This includes a zero group sum, and the right side is constant on the group because the evaluated coordinates have added weight zero. Discard the group if

$$
C_i+w_i\cdot e/n\le C-\delta. \tag{2.14}
$$

Let $L_v$ be the sum of all terms discarded in at least one state, counted once. The prefix condition is used here. Any two groups are disjoint or one contains the other, so the distinct maximal discarded groups give a disjoint cover of the discarded terms. There are polynomially many of them, whence

$$
\bar H(L_v)\le C-\delta+o(1). \tag{2.15}
$$

At each place of deformation the coefficient of $(X,U)^e$ in $S^{\otimes n}$ has norm at most $\exp(nM-\rho\cdot e)$. At infinity this follows from the vector-valued Cauchy integral formula and multiplicativity of the Frobenius norm on tensor products. At a finite place use the ultrametric inequality in the coefficient expansion. Hence every nonzero surviving term satisfies

$$
\begin{aligned}
 r_v(D_e)
 &\le \lambda M+\frac{\lambda}{n}
             \big(\log |d^\beta|_v-\rho\cdot e\big)\\
 &\le \lambda M-\sum_i m_i w_i\cdot e/n\\
 &\le G_v+\delta\sum_i m_i.
 \end{aligned}
$$

The second line uses (2.8), ignoring coordinates with exponent zero. The third uses failure of (2.14) for each state and nonnegativity of the masses. Summing, we obtain

$$
r_v(A-L_v)\le G_v+\delta\sum_i m_i+o(1). \tag{2.16}
$$

We also need control of these sums at places other than $v$. Choose a positive integer $D$ clearing the entries of all $d^\eta[X^\xi U^\eta]S$ for the finitely many deformations and all monomials of the original polynomials. Each $D_e$ in the power is a sum of tensor products of $n$ such arrays, so $D^nL_v$ is integral. At any fixed place $w$, if the original arrays have norms at most $F\ge1$ and each polynomial tensor $S$ has at most $J$ monomials, then $\|L_v\|_w\le(JF)^n$. In particular $r_w(L_v)$ is bounded above independently of $n$.

**Combining the corrections.** Enlarge $\mathcal T$ to include every place over $D$ outside $\mathcal B$. We seek a single tensor

$$
B=A-\sum_{v\in\mathcal B} c_v L_v
$$

close to $A-L_w$ at each $w\in\mathcal B$ and to $A$ at each $w\in\mathcal T$. To specify the precision, choose a common upper bound $F_0$ for $r_w(L_v)$ over these finitely many $w,v$ and all $n$. For $w\in\mathcal T$, let $b_w$ be the scalar value of one fixed nonzero polynomial entry of $T$ at weights $t$. It depends only on $w$, and (1.3) gives $P_t(T)\ge b_w$ throughout the conditional support. Choose $R>0$ so large that

$$
\begin{aligned}
 F_0-\lambda R &< G_w &&(w\in\mathcal B),\\
 C+F_0-\lambda R &< b_w &&(w\in\mathcal T).
 \end{aligned}
$$

<!-- page 22 -->

Apply Lemma 2.12 with this $R$. The auxiliary primes are now fixed independently of $n$.

By (2.15) every correction $c_vL_v$ has normalized geometric value at most $C-\delta+o(1)$. Apply the ordinary sum bound in both directions,

$$
\begin{aligned}
 \bar H(B)&\le \max\{\bar H(A),C-\delta\}+o(1),\\
 \bar H(A)&\le \max\{\bar H(B),C-\delta\}+o(1).
 \end{aligned}
$$

Since $\bar H(A)=C+o(1)$ and $\delta$ is fixed, these imply $\bar H(B)=C+o(1)$. In particular $B\ne0$ for large $n$. We now check the estimates at all places.

- For $w\in\mathcal T$, (2.10) gives $r_w(c_vL_v)\le F_0-\lambda R$. By (2.13) each correction has $\bar P(c_vL_v)\le C-\delta+F_0-\lambda R+o(1)\le P_t(T)$ for large $n$. Thus (2.12) and the ordinary sum bound give $\bar P(B)\le P_t(T)+o(1)$.

- At $w\in\mathcal B$, compare $B$ with $A-L_w$. Every error term $(\mathbf1_{\{v=w\}}-c_v)L_v$ has $r_w$ at most $F_0-\lambda R<G_w$ by (2.10). Thus (2.16) gives

$$
r_w(B)\le G_w+\delta\sum_i m_{w,i}+o(1),
$$

where $m_{w,i}$ denotes the state masses at $w$.

- Above the auxiliary primes all $L_v$ are integral locally. By (2.11) and (2.13), $\bar P(c_vL_v)\le C-\delta+\delta/2+o(1)$. Thus $\bar P(B)\le C+o(1)$ by (2.12) and (2.7).

- At every remaining place $B$ is locally integral, so $\bar P(B)\le\bar H(B)$ by (2.13).

The errors at the finitely many places in the first three cases are uniform on the relevant supports.

**The global inequality.** Apply (2.6) to $B$ and divide by $n$. We obtain

$$
\sum_{w\nmid\infty} n_w\,\mathbb E_w[\bar H(B)-\bar P(B)]
        \le \sum_{w\mid\infty}n_w r_w(B).
$$

The common shift by $t\cdot\alpha$ cancels in each difference. At finite places of deformation (2.13) bounds the loss below by $-r_w(B)$. Moving those terms to the right thus leaves $\sum_{w\in\mathcal B}n_w r_w(B)$ as an upper bound for the sum over the remaining places. The contribution of the places outside $\mathcal B\cup\mathcal T$ is bounded below by $-o(1)$, since only places over the fixed auxiliary primes can contribute negatively. Using the target and deformation estimates and passing to the limit in $n$ proves

$$
\sum_{w\in\mathcal T} n_w\,\mathbb E_w[C-P_t(T)]
 \le \sum_{w\in\mathcal B} n_w
        \left(G_w+\delta\sum_i m_{w,i}\right).
$$

Let $\delta\downarrow0$ and exhaust the remaining places by the finite target sets. Nonnegativity in (2.7) proves (2.9). ∎

<!-- page 23 -->

**First-order loss for polynomials.** Fix $T,t$ as in Theorem 2.11 and a bound $M$ on the log norm on the unit circles in all embeddings. Each $f_n(P_\lambda,t;T)$ is convex in $\lambda>0$, being a maximum of shifted convex values on the nonzero coefficients of $T^{\otimes n}$, divided by $n$. Hence $(P_\lambda)_t(T)$ is convex by Proposition 2.5. By (2.7) the loss $C-(P_\lambda)_t(T)$ is nonnegative. Applying the argument of Corollary 2.2 to the last bound in Theorem 2.11 gives

$$
\sum_p\mathbb E_{1,p}
     \left[\lim_{\lambda\downarrow0}
       \frac{C-(P_\lambda)_t(T)}{\lambda}\right]\le M .
$$

Again the limit exists throughout the support and is finite almost surely for the fixed $T,t$.

**Adding records.** Suppose the polynomial tensors are sums over finite assignments, with existing records that distinguish the assignments. Adding further records moves entries to new coordinates and leaves the norms unchanged. Moreover, the values in (2.9) occur only in the differences $C-P_t(T)$ and $C_i-C$. We can thus subtract a common reference value after adding records to all the tensors. Section 3 uses this freedom to measure the contribution of a chosen sector.

## 3. Taps and cone values

We want to apply the height inequality to tensors that record computations on finite sets. Consider, for example,

$$
\sum_{x,y\in X} [x]_a[y]_b[x+y]_c ,
$$

where $X$ is a finite abelian group, $[u]_a$ denotes the basis vector indexed by $u$ on a leg at $a$, and juxtaposition denotes tensor product. We call such a record a *tap*. The first two taps already distinguish all summands. Adding the third preserves the nonzero entries with multiplicity, hence the Frobenius norm at infinity. It can still increase the value assigned by a tensor functional $\Pi$. For instance, take $a=b\ne c$. The two input taps alone give a tensor of value zero. With the third tap, the permutation $(x,y)\mapsto(x,x+y)$ at $a$ exhibits the tensor as a product of a one-point label and a wire to $c$. The increase is therefore $\|c-a\|\log|X|$. This lets us measure what a computation makes available at a point while retaining the norm estimates of Theorem 2.11.

There is a difficulty even with one input. Copying a shared label of size $q$ from $a$ to $b$ gives a wire of value $\|b-a\|\log q$. To distinguish levels of a measurement we want copying downwards to be free and copying a fresh label upwards to have positive cost for $q>1$. We achieve this by restricting the width integral to a prescribed arc of directions for each input. For the calculation of geometric values by directional cuts on abelian code tensors, including products of shared labels, see [20, Appendix A].

We first bound the increase due to a tap for the original functional $\Pi$ of Section 1.1. We then add distant copies of the inputs and subtract a common reference value. In the limit we obtain the directional rule and a sharper bound in terms of entropy. The common subtraction cancels from the adelic comparison, as we prove in Section 3.7.

### 3.1. Taps and truncations

A new leg can distinguish summands even when they cancel in the original sum. The operation therefore requires a presentation of the tensor.

<!-- page 24 -->

**Definition 3.1 (Tap of a function).** Suppose a tensor is presented as $\sum_x S(x)$ with all terms in one format and $x$ in a finite set. Let $f$ be a function on this set with values in a finite nonempty alphabet. To *tap* $f$ at a point $a$ means to replace the sum by

$$
\sum_x S(x)\,[f(x)]_a ,
$$

where $[f(x)]_a$ is the basis vector indexed by $f(x)$ on a new leg at $a$. We often suppress the assignment and write $[f]_a$, or $[f]_A$ for the product of these factors over a finite set of points $A$. Taps at the same point still have separate indices, which we may group there. An added tap is *free* if it leaves the value unchanged.

For instance, the shared label on $A\ne\varnothing$ is $\sum_x[x]_A$. This terminology follows the use of taps on shared labels in [19, Section B6].

Summing over a tap index, that is, sending each basis vector to the scalar one, is an integral map at one point. Thus adding a tap cannot decrease the value. At a point with taps that determine $f$, tapping $f$ is free, since an integral map there can append the corresponding basis vector. More generally one can use the existing taps as controls for any family of integral maps at that point. Keeping the controls gives a single block diagonal map, one block for each tuple of tap indices. One may replace a tuple of taps by any other tuple at the same point if each determines the other, by applying maps there in both directions. In particular, for values in an abelian group, in the presence of $[g]_a$ we can interchange $[f]_a$ and $[f+g]_a$.

If $f$ has taps at a nonempty set $A$, it is free to tap $f$ anywhere in the convex hull of $A$. Indeed, the value with the new tap is convex in its position by Section 2.2 and equals the old value at each point of $A$. The value is bounded below by the old value everywhere. This reasoning also covers a vanishing sum. The array with the new tap is independent of its position, and if the old array is zero, copying at a point of $A$ shows that the new array vanishes as well.

**Infinite legs.** The power reading of Section 7.1 uses a leg $((ux)^i)_{i\ge0}$ with $x,u$ in the valued field, $x$ integral and $0<\mathrm{val}(u)<\infty$. The valuation of entry $i$ grows at least as fast as $i\,\mathrm{val}(u)$. Such growth lets us pass estimates for finite arrays to the limit.

**Definition 3.2 (Infinite legs and truncation value).** To handle such arrays we allow some of the finitely many legs of a tensor to be indexed by nonnegative integers. Tap indices remain finite. Each entry with indices $i_1,\ldots,i_r$ on these legs must have valuation at least

$$
\epsilon(i_1+\cdots+i_r)-M
$$

for some $\epsilon>0$ and finite $M$ independent of all the indices. Truncate each infinite leg to a finite initial segment and take the supremum of the resulting values. We keep the infinite legs separate until truncation.

Coordinate projections are integral, so these values increase to their supremum. Finite sums and products preserve the decay condition. Legs at a common point may be grouped after truncation.

The value of a nonzero array is finite. Projection to a nonzero entry gives a lower bound. For the upper bound, let $w$ be the width of the set of points and $N$ the number of choices for all remaining indices. For $w>0$, apply the soft maximum bound in (1.3) and sum $r$ geometric series. This gives the uniform upper bound

$$
M+w\log\!\left(N(1-e^{-\epsilon/w})^{-r}\right)
$$

<!-- page 25 -->

for all truncations. For $w=0$ the upper bound is $M$. Additivity on products, the ordinary sum inequality, translation invariance and joint convexity in the positions all pass to the limit. The tap rules just proved therefore continue to hold.

We shall apply maps at a point to sums, often without knowing the assignment that produced a term.

**Definition 3.3 (Simultaneous restriction).** For arrays with infinite legs, an integral restriction (Definition 1.1) uses a fixed finite set of points. For each finite target truncation there must be a finite source truncation and integral maps at each point producing that target. On a family of terms the restriction is *simultaneous* if the source truncation and maps can be chosen independently of the term for each target truncation. The same independence is required for finite arrays.

Projections allow any larger source truncation and any smaller target truncation. In particular these operations compose and do not increase the value. A simultaneous restriction acts on the sum even if each term has additional factors depending on the assignment, since we can act by the identity on those factors.

### 3.2. Mixing and the increase due to a tap

For geometric tensor functionals the increase from copying a label is bounded by the change of width times the logarithm of the alphabet size [20, Corollary 4.1], [23, Section 6.1]. We give a convexity proof that also applies to the local functionals. Suppose we wish to copy $x$ to a new point $b$. Introduce a separate sum carrying a label $y$ in the same finite abelian group. We prove that tapping $x+y$ increases the value at least as much as tapping $x$ alone. We will choose the second sum so that the increase for $x+y$ can be computed exactly. The comparison will then give an upper bound for copying the original label.

The proof uses the interval of equality in a convexity argument. In [23, Section 6.2], copies on a small polytope give such an interval of scales for a reading that decomposes a group element as a sum and records the summands at different points. Here copies on a short segment give an interval of translations.

**Lemma 3.4 (Mixing).** Let $\sum_x F(x)$ and $\sum_y G(y)$ be nonzero tensors, with $x,y$ ranging independently over a common finite abelian group. Suppose $F(x)$ includes a tap of $x$ and $G(y)$ a tap of $y$. In the product of the two sums, the increase in value for adding $[x+y]_b$ is at least the increment for adding $[x]_b$, and at least the increment for adding $[y]_b$.

*Proof.* Let $a$ carry a tap of $y$ and put $v=b-a$. Give $G$ a second tap of $y$ at $a+\epsilon v$ for $0<\epsilon<1$. Translate this enlarged factor by $tv$, keeping $F$ and $b$ fixed. With $[x]_b$ as the new tap, the tensor factors as a product whose value is constant in $t$. With $[x+y]_b$ the value is a finite convex function of $t$, by Section 2.2. Indeed dropping the extra taps recovers a nonzero product.

For $1-\epsilon\le t\le1$, the segment from $a+tv$ to $a+(t+\epsilon)v$ contains $b$. We can therefore tap $y$ at $b$ for free in both tensors. With this control the taps of $x$ and $x+y$ are interchangeable. The convex function thus equals the constant on an interval of positive length, so it is at least that constant at $t=0$.

Now let $\epsilon\downarrow0$. Both values are continuous in the position of the extra tap by finite convexity, and at $a$ the duplicate tap is free. Subtracting the common value before the tap at $b$ gives the first inequality. Interchange the factors for the second. ∎

**Proposition 3.5 (Ordinary tap bound).** Let $A,B$ be finite sets of points with $A\ne\varnothing$. Suppose a nonzero sum has taps at every point of $A$ recording the same value $f$ in an alphabet of size $q$. Then adding $[f]_B$ increases the value by at most

$$
\bigl(W(A\cup B)-W(A)\bigr)\log q .
$$

<!-- page 26 -->

*Proof.* It suffices to add one point $b$ at a time, enlarging $A$ after each step. Give the alphabet a cyclic group structure, group the summands by $x=f$, and denote the resulting sum by $\sum_x F(x)$. Take as second factor the shared label $\sum_y[y]_A$. In the product with the mixed tap, substitute $y-x$ for $y$ to get

$$
\sum_{x,y} F(x)\,[y-x]_A\,[y]_b .
$$

At every point of $A$ we have $x$ available, so we can replace $[y-x]_A$ by $[y]_A$ reversibly. The mixed tap has therefore increased the value by exactly $\bigl(W(A\cup\{b\})-W(A)\bigr)\log q$, by the shared label formula and product additivity. Lemma 3.4 bounds the increment for tapping $x$ by this quantity. The independent second factor cancels in that increment. ∎

### 3.3. Sectors and contexts

If the original tensor is just a shared label on $A$, the bound in Proposition 3.5 is attained. In particular the increase from copying such a $q$-valued label from $a$ to $b$ is

$$
(\log q)\int_0^{2\pi} \bigl(n\cdot(b-a)\bigr)_+\,\frac{d\theta}{2}.
$$

To make all downward vertical copies free, we will retain only directions $n$ with positive vertical component in this integral.

**Definition 3.6 (Sector, rear cone and temperature).** Fix a vertical unit vector $e$ in the plane. A *sector* $I$ is a closed arc of positive length contained in the open semicircle $n\cdot e>0$ of unit vectors. Define its *rear cone* by

$$
C_I=\{v:n\cdot v\le 0\text{ for all }n\in I\}.
$$

The temperature of a point $a$ in direction $n\in I$ is $n\cdot a/(n\cdot e)$. A scalar temperature $a$ also denotes the point $ae$, which has temperature $a$ in every direction. Thus the vertical gives a common scale for all sectors. We say that $b$ is *no higher* than $a$ across $I$, allowing equality, if $b\in a+C_I$.

This is precisely the condition that the temperature at $b$ is at most that at $a$ in every direction of $I$. These comparisons use only the geometry of the points and apply to any tensor functional.

**Definition 3.7 (Width in a sector).** Recall $h_A(n)=\max_{a\in A}n\cdot a$ for a finite nonempty set $A$. Write

$$
W_I(A)=\int_I h_A(n)\,\frac{d\theta}{2},
       \qquad W_I(a)=W_I(\{a\}).
$$

The quantity $W_I(A)$ can be negative. We will realize it as a difference of ordinary widths.

<!-- page 27 -->

**Rear taps for one label.** We want to place extra copies of the label so that in each fixed direction outside $I$ their points eventually dominate any fixed set of points $A$. In the interior of $I$ the points of $A$ should dominate.

**Definition 3.8 (Rear points of a sector).** Choose fixed orthonormal coordinates. For $R>0$ and each side of the square $[-R,R]^2$, take the endpoints of its intersection with $C_I$ whenever the intersection is nonempty. Denote the set of all these endpoints by $D_I=D_I(R)$.

Thus

$$
C_I\cap\partial[-R,R]^2\subseteq\operatorname{conv}D_I,
  \qquad J\subseteq I\ \Longrightarrow\
               D_I\subseteq\operatorname{conv}D_J .
$$

Indeed $C_I\subseteq C_J$ in the second assertion. In particular, the point $P_R$ where the ray in direction $-e$ meets the square boundary lies in every one of these convex hulls. Thus taps at $D_I$ allow a free copy at the same point $P_R$ for every sector (Figure 3.1).

![Figure 3.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-3.1.png)

**Figure 3.1.** The rear cone for an arc $I$ symmetric about $e$. The four solid points on the square are $D_I$. Taps there allow a free copy at $P_R$, even though $P_R$ need not belong to $D_I$.

Tap the shared label at $A\cup D_I$, and compare with tapping it at $\{0\}\cup D_I$. In the difference of values the coefficient of $\log q$ satisfies

$$
W(A\cup D_I)-W(\{0\}\cup D_I)\longrightarrow W_I(A)
          \qquad(R\to\infty).
$$

To verify the limit, consider the difference of support functions

$$
\max\{h_A(n),h_{D_I}(n)\}-\max\{0,h_{D_I}(n)\}.
$$

For $n$ off $I$, separation from the closed convex cone generated by $I$ gives a vector of $C_I$ having positive dot product with $n$. Scaling to the square boundary shows that $h_{D_I}(n)\to+\infty$. For $n$ in the interior of $I$, write $n$ as a positive combination of the two endpoints. A nonzero vector in $C_I$ has nonpositive dot product with both endpoints and cannot be orthogonal to both. Thus its dot product with $n$ is strictly negative. As $D_I(R)=R D_I(1)$ we have $h_{D_I}(n)\to-\infty$ there. The displayed difference thus tends to zero off $I$ and to $h_A(n)$ in the interior. Its absolute value is at most $|h_A(n)|$, so dominated convergence proves the limit.

**Sums over assignments.** We now put rear taps on the individual variables, allowing the other factors in the sum to depend on several variables at once. Here the variables index a finite sum. Any formal indeterminates in its entries belong to the coefficient field and play a separate role.

<!-- page 28 -->

**Definition 3.9 (Contexts).** A *context* $\mathcal C$ consists of finitely many variables $x_i$ with finite nonempty alphabets $X_i$ and sectors $I_i$, together with a *body*. Every assignment $x\in\mathcal X=\prod_i X_i$ occurs. The body specifies a nonzero term $S(x)$ for each assignment as a product of a fixed finite list of tensor factors. Each factor has its own legs in fixed positions, with entries allowed to depend arbitrarily on the assignment, subject to the decay condition of Section 3.1 for infinite legs. Among the factors there must be *separating taps*, whose values together distinguish all assignments.

With no variables there is one assignment, the empty tuple, and the empty list of taps separates it. The separating taps give different terms disjoint coordinate supports, so $\sum_x S(x)$ is nonzero. In the opening example the pair $[x]_a[y]_b$ separates, as does the pair $[x]_a[x+y]_c$. Thus the variables can be recovered from the records taken together, even when no single point holds them all. We use arbitrary finite alphabets, which can always be relabeled by standard finite sets. The names of the variables specify which factors share an assignment. The ordering of variables and factors is immaterial.

We compare the given body with one that simply records every input at the origin. We give both bodies the same rear taps, one set for each variable.

**Definition 3.10 (Rear taps and standard body).** Put $L_i=\log|X_i|$. For $R>0$ write

$$
\Pi_R(S)=\Pi\left(\sum_x S(x)\prod_i [x_i]_{D_{I_i}(R)}\right)
$$

for the ordinary value with the rear taps, also called *backs*. The *standard body* consists just of one tap of each variable at $0$.

With the backs included the standard body gives a product of shared labels, the $i$-th on $\{0\}\cup D_{I_i}(R)$ with alphabet $X_i$. We subtract their entire contribution before letting the square grow.

**Definition 3.11 (Cone value of a context).** Taking all $D_{I_i}$ at the same $R$, define the *cone value* by

$$
\Pi(\mathcal C)=\lim_{R\to\infty}
 \left(\Pi_R(S)-\sum_i L_i W(\{0\}\cup D_{I_i})\right). \tag{3.1}
$$

We prove existence in Section 3.4. For fixed sectors, points and square coordinates the definition is independent of $e$. For a context without variables it gives the ordinary value.

When the context has just one variable of sector $I$ and alphabet size $q$, with body consisting solely of its taps at $A\ne\varnothing$, the width limit above gives

$$
\Pi(\mathcal C)=W_I(A)\log q . \tag{3.2}
$$

Starting with a single tap at scalar temperature $a$, adding one at scalar temperature $b$ therefore costs $(b-a)_+ W_I(e)\log q$. Here $W_I(e)>0$, giving the desired distinction between the two directions of copying.

**Definition 3.12 (Product of separate contexts).** To form $\mathcal C\times\mathcal D$, rename the variables of $\mathcal C,\mathcal D$ to make their lists disjoint. Take the Cartesian product of the assignment sets, retaining the sector of each variable. The product body consists of all the original factors, each evaluated on its own assignment.

The two sets of separating taps together distinguish the product assignments. The sum factors as a tensor product both with and without the backs.

<!-- page 29 -->

**Which functions are available at the rear points?** At each point of $D_I$, we can freely copy $x_i$ whenever $I_i\subseteq I$, since $D_I\subseteq\operatorname{conv}D_{I_i}$. We can then compute any function of these variables there.

**Definition 3.13 (Values and their types).** A *value in a context* is a function of the assignment. It has *type* $I$ if it depends only on variables $x_i$ with $I_i\subseteq I$. When declaring a variable, its type specifies its exact sector.

A value of type $I$ also has every larger sector as a type. Give $x,y$ in the opening example sectors $J,K$. Then $x+y$ is a value of any type $I$ containing $J\cup K$. The cone value $\Pi(\mathcal C)$ is a single real number assigned to the entire context. We next show that it is well defined.

### 3.4. Existence and basic properties of cone values

Both values in the difference defining (3.1) may grow with $R$. We can convert the standard body to the given one and back at a cost independent of $R$. The same conversions will let us compare values after restricting a tensor power to selected assignments in Section 3.5.

**Lemma 3.14 (Conversion of bodies).** Let $S(x)$ and $T(x)$ be the terms of two context bodies on the same variables. There exists a nonzero tensor $M$ depending only on these bodies such that, for any additional factors $V(x)$ of fixed format,

$$
\Pi\left(\sum_x T(x)V(x)\right)
  \le \Pi\left(\sum_x S(x)V(x)\right)+\Pi(M).
$$

Here the values are ordinary. For $m$ copies the same comparison holds with additive term $m\Pi(M)$, even on restricting both sums to the same nonempty subset of assignment words of length $m$.

*Proof.* We use separation to select $T(x)$ by a pairing with $S(x)$. For each $x$, choose one nonzero coordinate of $S(x)$. Define $\sigma(x)$ in the same format by placing the reciprocal of that coordinate there and zero elsewhere. Separation implies $\langle S(y),\sigma(x)\rangle=\mathbf 1_{x=y}$ for the coordinate pairing. Form

$$
M=\sum_x \sigma(x)T(x).
$$

The chosen coordinates are distinct, so $M$ is nonzero. The reciprocals need not be integral. Their contribution is included in $\Pi(M)$. Tensor the source with $M$ and pair each leg of $S$ with the corresponding leg of $\sigma$ at the same point. The pairings use integral maps, and their product selects exactly the required term of $M$ for each source assignment. For infinite legs, it suffices to include the finitely many chosen coordinates when truncating the paired legs. With $M^{\otimes m}$ this argument works separately for each word, so also for a sum over a subset of words. ∎

**Proposition 3.15.** The limit in (3.1) exists and is finite. Cone values add on products of contexts with disjoint variables. They are jointly convex in the positions of the body legs and do not increase under simultaneous integral maps at the individual points between bodies on the same variables. Translating the entire body by $v$ changes the cone value by

$$
\sum_i L_i W_{I_i}(v).
$$

<!-- page 30 -->

*Proof.* Apply Lemma 3.14 in both directions between the given body and the standard body, with $V(x)$ the backs. Write $M_+$ for the tensor converting the standard body to the given one and $M_-$ for the reverse conversion. Since the standard body with backs has value exactly the subtracted term, we obtain

$$
-\Pi(M_-)\ \le\ \Pi_R(S)-\sum_i L_i W(\{0\}\cup D_{I_i})
              \ \le\ \Pi(M_+).
$$

Both bounds are independent of $R$. The middle expression is convex in $R$ by Section 2.2, since the rear points depend linearly on $R$ and the subtracted value is linear in $R$. A convex function bounded above on a ray is nonincreasing, so the lower bound implies existence of a finite limit. Products, convexity in the positions and the comparison by maps at a point follow at each $R$ with the backs kept in place and then pass to the limit.

For the translation formula the backs stay fixed while all points of the body move by $v$. Compare with the standard body moved by the same $v$. Its cone value is $\sum_i L_i W_{I_i}(v)$ by (3.2), a linear function of $v$. The difference of the two translated cone values stays bounded, since the two conversion tensors simply translate and ordinary values are translation invariant. This difference is convex on the whole plane, hence constant. The standard body at $0$ has value zero, which gives the formula. ∎

For the Gauss extensions of Section 2.3, convexity holds jointly in positions and formal weights when the body terms have polynomial entries. More generally, on a convex set of weights it suffices that a common denominator clearing the entries of all body terms have valuation affine in the weights. Indeed it also clears the sum with backs, and multiplication by it changes the value by an affine function. For infinite legs one may check this condition separately on each sufficiently large finite truncation, assuming the decay of Section 3.1 at the weights in question. First take the increasing limit over truncations for each $R$, then the limit as $R\to\infty$.

### 3.5. The entropy bound for taps

For a binary function taking the value $1$ on a single assignment out of a million, the ordinary bound has the same factor $\log 2$ as for a balanced split. To distinguish these situations we need a probability law.

**Definition 3.16 (Entropy of a value).** Give the variables their independent uniform laws, so every full assignment is equally likely regardless of the body factors. Write $\operatorname{Ent}(p)=-\sum_{j:p_j>0}p_j\log p_j$ for the Shannon entropy [27, Section 6] of a finite probability distribution, and $\operatorname{Ent}(f)$ for the entropy of the law of a value $f$.

In the metric construction of [19, Sections D2–D3], the entropy of a statistic determines the squared speed of its reading. Here entropy bounds the increase in cone value from copying a value in a specified sector.

**Proposition 3.17 (Cone tap bound).** In a context with taps of a value $f$ of type $I$ at a finite nonempty set $A$, the increase in cone value on adding $[f]_B$, where $B$ is any finite set of points, lies between zero and

$$
\bigl(W_I(A\cup B)-W_I(A)\bigr)\operatorname{Ent}(f).
$$

*Proof.* The lower bound follows by dropping taps. For the upper bound we use the method of types [9, Lemmas II.1 and II.2], grouping words in a tensor power by the frequencies of their assignments. On each group we can bound the number of different words of $f$ using the entropy of these frequencies pushed forward by $f$. The difficulty is that the factors in the body may favor some assignments over others. The conversion lemma bounds this effect per copy independently of $R$. At the common rear point $P_R$, a fixed loss of entropy costs an amount proportional to $R$ per copy. Thus a group carrying nearly the full value must have nearly uniform frequencies.

<!-- page 31 -->

**Restriction to an empirical distribution.** Fix $R>0$ and use ordinary values with backs. Include a tap of every variable at the intersection $P_R$ of the ray in direction $-e$ with the square boundary. These copies are free by the convex hull property. Let $E$ be the value with the additional taps on $B$, let $F$ be the value before adding them, and let $G$ be the value of the standard body with the same backs and copies at $P_R$.

In the $m$-th tensor power, restrict the sum to words of assignments with a prescribed empirical distribution $p$ on the assignment set $\mathcal X=\prod_i X_i$. Thus each $x\in\mathcal X$ appears exactly $mp_x$ times. We use only distributions that occur. Write $E_p,F_p,G_p$ for the corresponding restricted values divided by $m$. The restrictions are coordinate projections at $P_R$, where the entire word is recorded, so

$$
E_p\le E,\qquad F_p\le F,\qquad G_p\le G.
$$

All restricted tensors are nonzero by separation. With $N=|\mathcal X|$ there are at most $(m+1)^N$ empirical distributions. Hence the ordinary sum bound on the fixed set of points $S_R$ for $E$ gives

$$
E\le\max_p E_p+W(S_R)\frac{N\log(m+1)}{m}.
$$

For each $R$ choose $m$ large enough and then $p$ such that $E_p\ge E-1/R$. We choose using the value *after* adding the taps, since $F_p\le F$ then gives

$$
E-F\le E_p-F_p+1/R . \tag{3.3}
$$

**The effect of the common rear point.** For the selected $m,p$ we claim that, with $K$ independent of $R,m,p$,

$$
\|P_R\|\bigl(\log N-\operatorname{Ent}(p)\bigr)
        \le G-G_p\le 2K+1/R . \tag{3.4}
$$

For the upper bound, apply Lemma 3.14 in both directions between the body with the new taps and the standard body. The backs and the copies at $P_R$ are additional factors. The same two conversion tensors work for the full sum and for the restriction, giving $|E-G|,|E_p-G_p|\le K$ for a fixed $K$. Now use $E-E_p\le 1/R$.

For the lower bound remove the backs at the $D_{I_i}$, keeping the copies at $P_R$. The unrestricted power of the standard body with these copies is a shared label on $\{0,P_R\}$ of size $N^m$. After restriction we can project both legs to the $M_p$ words with empirical distribution $p$ and include them back by integral maps. This gives a shared label of size $M_p$. Every such word has probability $\exp(-m\operatorname{Ent}(p))$ if we draw $m$ independent full assignments with law $p$ on $\mathcal X$. Thus $M_p\le\exp(m\operatorname{Ent}(p))$. The per-copy drop in value is therefore

$$
\|P_R\|\left(\log N-\frac{\log M_p}{m}\right)
              \ge \|P_R\|\bigl(\log N-\operatorname{Ent}(p)\bigr).
$$

Restoring the remaining backs increases the unrestricted per-copy value by

$$
\sum_i L_i\bigl(W(\{0,P_R\}\cup D_{I_i})-\|P_R\|\bigr).
$$

<!-- page 32 -->

It increases the restricted per-copy value by at most this amount, by Proposition 3.5 applied successively to the words of each variable with alphabet size $|X_i|^m$. This proves (3.4). Since $\|P_R\|\ge R$,

$$
0\le \log N-\operatorname{Ent}(p)\le (2K+1/R)/R .
$$

The unique maximizer of entropy on the compact probability simplex is the uniform law, by strict concavity of $-t\log t$. Thus the selected $p$ converge to that law as $R\to\infty$, even though $m$ varies with $R$.

**Increase on the restricted words.** We now bound $E_p-F_p$ for the selected distribution. At each point of $D_I$ we can tap the words of all variables used by $f$ for free, since $D_I\subseteq\operatorname{conv}D_{I_i}$ whenever $I_i\subseteq I$. Thus the word of $f$ is available at $A\cup D_I$ in both restricted sums. Its empirical distribution is the pushforward $f_*p$, so the preceding counting argument bounds the number of possible words by $\exp(m\operatorname{Ent}(f_*p))$. We may use just this alphabet at all the taps of the word. Projection to the occurring labels and inclusion back into the full alphabet are inverse on these terms. Proposition 3.5, followed by division by $m$, now gives

$$
E_p-F_p\le
 \bigl(W(A\cup D_I\cup B)-W(A\cup D_I)\bigr)\operatorname{Ent}(f_*p).
$$

Combining this with (3.3) and letting $R\to\infty$ proves the claim. Indeed $E-F$ tends to the increase in cone value, the width difference tends to $W_I(A\cup B)-W_I(A)$ by Section 3.3, and $\operatorname{Ent}(f_*p)$ tends to $\operatorname{Ent}(f)$ by continuity. ∎

In particular, if $f$ is tapped at $a$, it can be tapped freely throughout $a+C_I$. More generally one may add any taps that do not increase the support function in the directions of $I$. Every value can therefore be tapped for free at a sufficiently low scalar temperature. Indeed choose a sector containing all sectors in the context. Since $n\cdot e$ has a positive minimum on this sector, we can choose a point on the vertical below all separating taps across this sector. Copy those taps there, compute the value, and drop the extra copies. The same argument works at any fixed finite set of points translated sufficiently far in direction $-e$.

**Recording a rare error.** If $f$ takes at most $M$ values and is constant off an event of probability at most $\delta$, where $0<\delta<1/2$, then

$$
\operatorname{Ent}(f)\le
              \delta\bigl(1+\log(1/\delta)\bigr)+\delta\log M . \tag{3.5}
$$

Indeed let $p$ be the probability of the event. For $p=0$ the function is constant. Otherwise recording the event indicator along with $f$ can only increase entropy, since splitting an atom makes each of its parts less probable. Grouping the entropy sum by the two indicator values gives the binary entropy $-p\log p-(1-p)\log(1-p)$ plus $p$ times the entropy of the law of $f$ on the event. The latter entropy is at most $\log M$. The binary entropy increases up to $1/2$, and $-(1-\delta)\log(1-\delta)\le\delta$.

### 3.6. Extensions and triangular changes of variables

When more variables enter a computation, we need to know which of the preceding copying rules still apply to the old variables.

<!-- page 33 -->

**Definition 3.18 (Extension of a context).** An *extension* of a context retains the old variables with their alphabets and sectors and keeps all old factors unchanged. It may adjoin variables and factors. The new factors may depend on all variables. The resulting data must again form a context.

Since the assignment set is still a product, the uniform law on the old assignments is unchanged and the entropy bound for copying an old value remains valid. For separation it is necessary and sufficient that, for each fixed old assignment, the new taps distinguish the assignments of the new variables. In particular, adjoining factors that are nonzero on all assignments, without adding variables, gives an extension. In Proposition 3.17, if $W_I(A\cup B)=W_I(A)$, the copies at $B$ remain free in every extension. The low temperature computations of Section 3.5 likewise remain free at their original points. The old separating taps still determine the old assignment, their types remain valid, and the maps leave all new factors untouched.

Reindexing a sum preserves the ordinary tensor if we reindex every factor. For cone values we also have to compare the rear taps on the old and new variables. At the points $D_I$ the variables with sectors contained in $I$ are all available for free. This suggests the following class of changes of variables.

**Definition 3.19 (Triangular change of variables).** Group the variables with each given sector into one block with the product alphabet. A *triangular change of variables* replaces each block by any list of variables of the same sector with the same product alphabet size. For each fixed assignment of the new variables with strictly smaller sectors under inclusion, a bijection from the new block to the old one specifies the old block value. Empty blocks of size one are allowed.

These changes compose and invert by processing the sectors in an order respecting inclusion. They preserve the type of every value in both directions and extend by the identity on further variables. Reindexing the body by such a change preserves separation.

**Lemma 3.20 (Reindexing).** A triangular change of variables preserves the cone value.

*Proof.* Fix $R$. At the rear points $D_I$ of each block, freely include taps of the variables from all strictly smaller sectors, using the hull inclusion of Section 3.3. Use separate copies for different blocks even when the points coincide. Reindex the entire sum by the new assignments. At each of these points the old tuple for all blocks with sector contained in $I$ and the corresponding new tuple determine each other. Thus we can convert the enlarged sets of rear taps in either direction by maps at each point. Removing the extra copies gives equality of the ordinary values with backs. The subtractions in (3.1) agree because the alphabet size of each block is unchanged. ∎

For example, let $x$ have sector $I$ and alphabet a finite abelian group $X$. We may substitute $x+f$ for $x$ whenever $f$ is an $X$-valued function of type $I$ that does not change when only $x$ varies. Indeed, subtraction of $f$ gives the inverse in this block. We must make the substitution in every factor involving $x$. In particular, it turns each tap of $x$ into one of $x+f$. At points with a tap of $f$ we can then recover the original tap by a map at that point. This way of shifting a fresh variable by an old value will be used to compare readings in Section 4.4.

### 3.7. Arithmetic inequalities for cone values

To compare the same computation at different places we need Theorem 2.11 for cone values. There are two points to check. Adding the backs should preserve the norm estimates, and the subtractions in (3.1) must cancel.

<!-- page 34 -->

We apply Theorem 2.11 to sums over assignments. Here the context variables $x_i$ range over finite alphabets and are distinct from the formal indeterminates $X,U$ of the theorem. All legs are finite. Each term of $T$ has entries in $\mathcal O_K[X]$, and the terms of each deformation $S$ have entries in $K[X,U]$. Use the same context variables, sectors, tensor format and separating taps throughout. Require the evaluations in the theorem to hold term by term, with all the bodies occurring in the comparisons defining contexts. The norm bounds concern the ordinary sums of the body terms. Use $H_t$ and $P_t$ on contexts to denote the corresponding cone values. Put $C=H_t(T)$ and, for state $i$ at place $v$, put $C_{v,i}=H_{t+w_{v,i}}(S_{v,i})$ with the weights and partial specializations of Definition 2.8.

**Proposition 3.21.** Under these conventions, pointwise domination (2.7) and Theorem 2.11 hold with cone values in place of ordinary values. For a fixed integral polynomial context and fixed formal weights the cone value at a finite place is measurable and integrable for each of the laws of Theorem 1.3.

*Proof.* Add identical backs to all the contexts at any fixed $R$. The entries of distinct assignments have disjoint coordinate supports by separation. Thus adding backs simply places the original entries in distinct coordinates and fills the remaining coordinates with zeros. This preserves the Frobenius norms on the prescribed tori and the coefficient maximum norms at finite places. All specializations are preserved as well.

Apply Theorem 2.11 to the resulting ordinary tensors. The reference term in (3.1) depends only on $R$, the sectors and the alphabet sizes in our fixed coordinates. Subtract it from every value, writing $C_R$, $P_{t,R}(T)$ and $C_{v,i,R}$ for the results, with the place of deformation $v$ indicated for each state. This leaves the losses on the left and the differences on the right unchanged, giving

$$
\sum_{v\notin\mathcal B}n_v\,\mathbb E_v[C_R-P_{t,R}(T)]
 \le
 \sum_{v\in\mathcal B}n_v
      \left(\lambda M_v+\sum_i m_{v,i}(C_{v,i,R}-C_R)\right).
$$

Let $R$ tend to infinity through positive integers. The right side is a finite sum of convergent terms. On the left, each loss is measurable by Proposition 2.5 and nonnegative by (2.7). Both properties pass to the pointwise limit, and Fatou's lemma gives the inequality for the limiting sum.

Finally the norm on the unit tori has a finite uniform upper bound over the finitely many embeddings of a field of definition. The height inequality with empty chains therefore bounds the expected nonnegative loss for each law. Since the geometric cone value is finite, this proves integrability. ∎

## 4. Probes and reading increments

Section 3 lets us measure the cost of copying a tap. We now want to compare measurements that use several points and may involve auxiliary variables. Fix a finite abelian group $X$ and a sector $I$. For an $X$-valued argument $x$ of type $I$ and distinct points $a,b$, consider the two products

$$
[x]_a[x]_b
        \qquad\text{and}\qquad
               [y]_a[x-y]_b ,
$$

where $y$ is a new independent variable with the same group and sector. The first asks for both taps of $x$. In the second, the two points together determine $x$, but each point sees just one summand of $x=y+(x-y)$. Even at $x=0$ the pair records $y$ at both points up to sign. We must subtract this contribution of $y$ to measure the cost due to $x$. The same subtraction for additive shares appears in [23, Section 6.2], where a central label distinguishes all summands.

<!-- page 35 -->

We call the constructions to be compared *probes*. Given two probes, we ask how much the second can cost if the first is already available. We will compute the maximum over all contexts and arguments by testing the second probe on a single variable in the first probe. This maximum, the *defect*, gives an order on probes by declaring that a stronger probe makes a weaker one free. The two products above will realize the join and meet of the taps in this order.

The use of auxiliary variables to present conditions, and the relation between defects and modular lattices, draw on [19, Sections B2, D3 and D7]. Here we derive the comparison directly for the cone values of Section 3, keeping track of the sectors of the variables.

### 4.1. Probes and their symmetries

Fix a tensor functional $\Pi$ and a vertical direction $e$ as in Section 3. Throughout this section $\Pi$ on a context denotes its cone value. For a tap we can add a known constant to its index, negate the index, or replace the second of two indices by their sum while retaining the first. These are permutations of coordinates at one point. We require the same three operations on the terms of a probe, including all auxiliary variables. Shifts will let us compare a reading with its value at zero. Negation and addition will let us use known readings to form differences.

**Definition 4.1 (Probe, port and seeds).** A *probe* $F$ on a finite abelian group $X$ with sector $I$ is a context with a distinguished variable $x$, the *port*, whose alphabet is $X$ and whose sector is $I$. The other variables, called *seeds*, have finite abelian groups as alphabets and may have arbitrary sectors. Write $z$ for a full assignment, including the port, and $T(z)$ for its body term. We require integral maps at the individual points implementing the operations

$$
\begin{aligned}
 T(z)&\longmapsto T(z+d) &&\text{for each fixed assignment }d,\\
 T(z)&\longmapsto T(-z),\\
 T(z)T(z')&\longmapsto T(z)T(z'+z).
 \end{aligned}
$$

For each operation the maps must work simultaneously for all $z$, or all pairs $(z,z')$, on a fixed finite set of points. For infinite legs we use Definition 3.3.

We call the three operations shifts, sign and shear. Each permutes a finite set of assignments, so a finite iterate implements its inverse on the indicated family of terms. For infinite legs, start with the desired target truncation and choose a sufficient source truncation at each step working backwards, as in Definition 3.3. By Section 3.4 this gives equality of cone values when we pass between contexts on the same variables, leaving any extra factors untouched. To perform a shift that depends on a value in the context, it suffices to have taps giving the shift wherever the maps act. We retain separate copies of these taps as local controls. Given a target truncation, we may use a common source truncation for all controls since there are only finitely many possible shifts.

**Example 4.2.** The single tap $[x]_a$ with no seeds defines a probe $T_a$ on $X$ with any port sector. The maps are permutations of the basis at $a$. More generally, let the port $x$ and a seed $y$ both have group $X$ and sector $I$. The factors $[y]_a[x-y]_b$ define a probe, since the two labels distinguish assignments and each label is additive in $(x,y)$.

Two constructions preserve the defining properties. First, we may translate all points of a probe by the same vector. Second, take new group variables and use homomorphisms of their joint assignment group to specify the assignments of several probes. Retain all the factors of those probes. If the homomorphisms are jointly injective, the separating taps of the constituent probes together distinguish the new assignments. Shifts, sign and shear act on each constituent by the corresponding operations, since the homomorphisms respect addition. We may designate any one new variable as port. The symmetries impose no restriction on the sectors. The sectors will determine which values we may substitute for variables when we use the probe.

<!-- page 36 -->

### 4.2. Attachment and seed value

**Definition 4.3 (Reading and attachment).** Let $f$ be an $X$-valued function of type $I$ in a context $\mathcal C$. Thus it uses only variables whose sectors are contained in $I$. For a probe $F$ on $X$ with sector $I$, we call $F(f)$ a *reading*. To *attach* it, substitute the existing value $f$ for the port and use fresh variables for the seeds, retaining their sectors. In terms of the body $S$ of $\mathcal C$ and the body $T$ of $F$, the new body is

$$
(z,y)\longmapsto S(z)\,T(f(z),y),
$$

where $z$ ranges over the old assignments and $y$ over the seed assignments. Denote this by $\mathcal C[F(f)]$.

The result is an extension in the sense of Definition 3.18. Indeed the old taps distinguish the old assignments, which determine $f$, and the new taps then distinguish the fresh seeds.

The seeds can have a substantial value even when the port is constant. We first measure this contribution alone.

**Definition 4.4 (Seed value).** For a probe $F$ with body $T(x,y)$, fix $x=0$ and retain only the seeds $y$ as variables. The separating taps still distinguish their assignments. The cone value of this context with body $T(0,y)$ is the *seed value* $s(F)$.

Any other constant port gives the same value by a shift. For example, the probe $[y]_a[x-y]_b$ of Example 4.2 gives $[y]_a[-y]_b$ at zero port. Negating the second label locally gives two taps of $y$. The seed value is therefore $W_I(\{a,b\})\log |X|$ by (3.2). When there are no seeds, $s(F)$ is the ordinary value of the term at port zero. For instance, multiplying the tap $[x]_a$ by a fixed scalar $c\ne0$ preserves the symmetries and gives seed value $\Pi(c)$.

We subtract the seed value to measure the contribution of the argument.

**Definition 4.5 (Reading increment).** For a reading $F(f)$ in a context $\mathcal C$, define the *reading increment*, or simply *increment*, by

$$
c_{\mathcal C}(F(f))
   =\Pi\bigl(\mathcal C[F(f)]\bigr)-\Pi(\mathcal C)-s(F).
$$

We call a reading *free* in $\mathcal C$ if this increment is zero.

In fact $c_{\mathcal C}(F(f))$ is the difference between the values of $\mathcal C[F(f)]$ and $\mathcal C[F(0)]$, since the latter factors into separate contexts. Every reading of a constant is therefore free. A single tap has seed value zero, so the two usages of *free* agree for taps. In Example 4.2 the seed value is negative when both points are below zero on the vertical and the group is nontrivial. Thus even a free reading can decrease the cone value upon attachment.

For the same example suppose that an argument $x$ of type $I$ is explicitly tapped at $a$. The new factors are $[y]_a[x-y]_b$. Reindex the fresh variable by $y\gets x-y$, allowed by Lemma 3.20. The factors become $[x-y]_a[y]_b$. Using $[x]_a$ as a control, convert the first to $[y]_a$ reversibly. This leaves just the seed contribution. If $x$ is tapped at $b$, the same conclusion follows directly by converting $[x-y]_b$ to $[y]_b$. Thus either tap suffices to make this reading free.

<!-- page 37 -->

There is another way to make a reading free. The body of the probe may already be present, with its seeds given by values in the context.

**Definition 4.6 (Occurrence of a reading).** An *occurrence* of $F(f)$ in $\mathcal C$ is a sublist of the body factors of $\mathcal C$ agreeing, up to permutation, with those of $F$ with port $f$ and some values $h$ substituted for its seeds. Each component of $h$ must have the type specified by its seed sector. Agreement is factor by factor at every assignment.

A fresh attachment gives an occurrence in the extended context. In the next proposition we use shifts to compare a general reading with the zero argument, and shear to use an occurrence in a second reading.

**Proposition 4.7.** Let $F$ be a probe on $X$ with sector $I$, and $f$ an $X$-value of type $I$ in $\mathcal C$. Then $c_{\mathcal C}(F(f))\ge0$. If $F(f)$ occurs in $\mathcal C$, then for every $X$-value $g$ of type $I$ in that context,

$$
c_{\mathcal C}(F(g))=c_{\mathcal C}(F(g+f)).
$$

In particular, a further attachment of $F(f)$ is free.

*Proof.* *Nonnegativity.* Translate the probe to be attached by $te$, keeping $\mathcal C$ fixed. The value after attachment is convex in $t$ and the seed value is affine by Section 3.4. Thus the increment is convex. For all sufficiently negative $t$, the separating taps of $\mathcal C$ allow us to tap $f$ for free at all the translated points needed for the shift by $(-f,0)$. Indeed the union of the sets of points for all constant shifts of the port is finite, and each point moves vertically downwards. The construction of low taps in Section 3.5 uses only the original separating taps. By Section 3.6 it therefore works in the presence of either attachment, with port $f$ or with port zero. Add the control taps, shift the port to zero, then remove the controls. The controls are free on both sides and the shift is reversible. Hence the value with argument $f$ equals $\Pi(\mathcal C)$ plus the translated seed value, so the increment is zero on a left half-line. Convexity gives nonnegativity everywhere.

*Using an occurrence.* Let $h$ give the seeds in an occurrence of $F(f)$, and let $y$ denote the fresh seeds for $F(g)$. Apply shear to the two copies of the body. In the notation of Definition 4.1 the change is

$$
T(f,h)T(g,y)\longmapsto T(f,h)T(g+f,y+h).
$$

The shear is reversible and acts by the identity on the remaining factors. To recognize the resulting body as the attachment with port $g+f$, observe that $y\mapsto y+h$, with the old variables fixed, is a triangular change in the sense of Section 3.6. Each component of $h$ has the required type and depends only on old variables, so the change is invertible even in a block containing both old and new variables. The seed subtraction is the same on both sides. Taking $g=0$ proves the last assertion. ∎

### 4.3. Supply and the cut rule

An argument using a free reading may need to add other factors before that reading is attached. For this reason we impose a condition on all extensions.

**Definition 4.8 (Supply of a reading).** A context $\mathcal C$ *supplies* $F(f)$ if $c_{\mathcal C'}(F(f))=0$ for every extension $\mathcal C'$ of $\mathcal C$, including $\mathcal C$ itself. From now on, $f$ is *tapped* at $a$ if $T_a(f)$ is supplied. An *explicit tap* means that $[f]_a$ occurs as a body factor.

<!-- page 38 -->

Supply persists under extension. In particular, an occurrence supplies its reading by Proposition 4.7, and every probe is supplied on a constant value. Thus an explicit tap supplies its reading. The converse need not hold. A constant is tapped everywhere even in a context with no tap factors.

Triangular reindexing preserves supply when the values are reindexed as well. Indeed the change and its inverse extend by the identity on any additional variables. A common translation of the context and the probe also preserves supply. In the translation formula of Section 3.4, the contribution of the new variables is precisely the change of seed value, so the increment is invariant.

**Lemma 4.9 (Cut rule).** Suppose $\mathcal C$ supplies $F(f)$ and $\mathcal C[F(f)]$ supplies $G(g)$, where $g$ is a value of $\mathcal C$. Then $\mathcal C$ supplies $G(g)$.

*Proof.* In any extension of $\mathcal C$, attach the two readings with disjoint fresh seeds. In the stated order both steps are free, since after the first we have an extension of $\mathcal C[F(f)]$. In reverse order we obtain the same context up to renaming and subtract the same seed values. Thus in any extension $\mathcal E$,

$$
0=c_{\mathcal E}(G(g))
   +c_{\mathcal E[G(g)]}(F(f)).
$$

By Proposition 4.7 both terms are nonnegative, so $G(g)$ is free in $\mathcal E$. ∎

The hypothesis that $g$ is an original value is what allows the reverse order. We can use the fresh seeds of a supplied reading at intermediate steps, provided the conclusion concerns an original value. Repeated application of the cut rule then removes all the intermediate attachments. We record two uses of this argument.

**Taps.** Supply of a tap is independent of the choice of abelian group structure on the finite alphabet and of the choice of a valid type, since neither enters the actual attachment. When a map needs a supplied tap as a control, first attach it to obtain the explicit factor. Once we prove supply of a reading on the original variables in this enlarged context, cut removes the control.

For example, a map retaining its controls can append a tap of any function of them at the same point, in every extension. Thus we can compute functions of supplied taps there. We can also copy a supplied tap to points no higher across its sector, since the free copying rule of Section 3.5 persists in extensions. In particular every value is tapped at all sufficiently low scalar temperatures, by the construction from separating taps.

The entropy estimate of Section 3.5 also applies with supplied taps in place of explicit ones. Attaching the supplied taps before or after the extra taps has zero increment in either order, and extension leaves the distribution of the original value under uniform assignments unchanged.

For any probe $F$ on $X$ with sector $I$, there is a height depending only on $F$ at which a tap of any $X$-value $f$ of type $I$ supplies $F(f)$. Let $S$ be the finite union of the sets of points used for the port shifts in Definition 4.1. Choose a scalar temperature $b$ with

$$
b\ge \frac{n\cdot p}{n\cdot e}
                  \qquad(p\in S,\ n\in I).
$$

Such a $b$ exists by compactness of $I$. A supplied tap at $b$ gives supplied controls at every $p\in S$. Attach these controls, shift to constant port as in Proposition 4.7, and apply the cut rule.

<!-- page 39 -->

**Addition.** If $\mathcal C$ supplies $F(f)$, then for every $X$-value $g$ of type $I$ in $\mathcal C$,

$$
c_{\mathcal C}(F(g+f))=c_{\mathcal C}(F(g)).
$$

To see this, attach $F(f)$ first and apply Proposition 4.7. Its attachment is free also after either of the readings being compared, so the equality holds in the original context. Moreover $F(g)$ and $F(-g)$ always have equal increments, by the sign operation and negation of the fresh seed variables. Applying these identities in every extension shows that the $X$-values of type $I$ on which a given probe is supplied form a subgroup.

### 4.4. Length and the defect bound

To compare probes on a common group and sector we first let the port vary freely. How much of the cone value remains after we subtract the contribution of the seeds?

**Definition 4.10 (Length of a probe).** Let $F$ be a probe on $X$ with port sector $I$. In the context $F$ itself the port is a variable ranging over $X$. The *length* of $F$ is

$$
\ell(F)=\Pi(F)-s(F).
$$

For a tap, Section 3.3 gives $\ell(T_a)=W_I(a)\log |X|$, which can be negative. Translating any probe by $v$ adds $W_I(v)\log |X|$ to its length. Indeed in the difference of values only the translation term for the port remains.

**Definition 4.11 (Joint probe and directed defect).** For probes $F,G$ on the same group and sector let $F\vee G$ consist of both probes with a common port and independent seeds. For the fixed functional $\Pi$, define the *directed defect* of $G$ given $F$ by

$$
D(G\mid F)=\ell(F\vee G)-\ell(F).
$$

The construction gives a probe by Section 4.1. At constant port the two seed systems separate, so $s(F\vee G)=s(F)+s(G)$. Thus the defect is itself a reading increment. In the context $F$ with port variable $x$,

$$
D(G\mid F)
   =\Pi(F\vee G)-\Pi(F)-s(G)
   =c_F(G(x)).
$$

It is nonnegative and unchanged by translating both probes together. For the taps in the opening example the joint probe has length $W_I(\{a,b\})\log|X|$. Subtracting the length at $a$ gives

$$
D(T_b\mid T_a)
 =(\log |X|)\int_I \bigl(n\cdot (b-a)\bigr)_+\,\frac{d\theta}{2}. \tag{4.1}
$$

For scalar temperatures $a,b$ this is $W_I(e)(b-a)_+\log|X|$.

We now adapt the mixing argument of Section 3.2. To bound the increment of $G(f)$ when $F(f)$ is supplied, mix $f$ with the port $y$ of an independent copy of $F$. Again we first show that mixing can only raise the increment and then compute the mixed increment exactly. Here the interval of equality in the convexity argument is a whole half-line, since a sufficiently high tap supplies any fixed probe.

**Lemma 4.12 (Decoupling).** Let $\mathcal A,\mathcal B$ be separate contexts with $X$-values $f,y$, respectively, both of type $I$. For a probe $G$ on $X$ with sector $I$,

$$
c_{\mathcal A\times\mathcal B}(G(f+y))
       \ge c_{\mathcal A}(G(f)).
$$

<!-- page 40 -->

*Proof.* Translate $\mathcal B$ by $te$, leaving $\mathcal A$ and the attached probe fixed. The left side is convex in $t$, since the full value is convex and the value subtracted for the product context is affine. In $\mathcal B$ choose a sufficiently low scalar temperature $a$ at which $y$ is tapped, as in Section 4.3. After translation this tap is at $a+t$, so it supplies $G(y)$ for all sufficiently large $t$. The addition rule then lets us replace $G(f+y)$ by $G(f)$ without changing the increment. By product additivity this increment is the right side. A convex function constant on a right half-line is everywhere at least that constant, which proves the claim at $t=0$. ∎

**Proposition 4.13 (Defect bound).** Fix the tensor functional $\Pi$ and vertical direction $e$. Let $F,G$ be probes on $X$ with sector $I$. Then

$$
D(G\mid F)
      =\max_{\mathcal A,f}\ c_{\mathcal A}(G(f)),
$$

where the maximum runs over contexts $\mathcal A$ and $X$-values $f$ of type $I$ for which $\mathcal A$ supplies $F(f)$. It is attained with $\mathcal A=F$ and $f$ its port variable.

*Proof.* Fix $\mathcal A,f$ with $F(f)$ supplied. In Lemma 4.12 take the second context to be $F$ with port $y$. To compute the value after attaching $G(f+y)$, substitute $y-f$ for $y$ and use the supply of $F(f)$. These two steps give

$$
\begin{aligned}
 \Pi\bigl((\mathcal A\times F)[G(f+y)]\bigr)
   &=\Pi\bigl((\mathcal A\times G)[F(y-f)]\bigr)\\
   &=\Pi\bigl((\mathcal A\times G)[F(y)]\bigr)\\
   &=\Pi(\mathcal A)+\Pi(F\vee G).
 \end{aligned}
$$

Indeed, the substitution is triangular since $f$ has type $I$ and uses only variables of $\mathcal A$. It makes the port of $G$ the independent variable $y$, leaving the seeds of $F$ fresh relative to $\mathcal A\times G$. Thus $F(y-f)$ is now the attachment. Since $\mathcal A\times G$ still supplies $F(f)$, the addition rule replaces $F(y-f)$ by $F(y)$ with the same increment and the same seed subtraction. The last equality is product additivity.

Subtracting the value of the original product and the seed value of $G$ gives

$$
c_{\mathcal A}(G(f))
  \le c_{\mathcal A\times F}(G(f+y))
  = D(G\mid F),
$$

where the inequality is Lemma 4.12. Conversely, in $F$ itself with port $x$, the occurrence supplies $F(x)$, and $c_F(G(x))=D(G\mid F)$. ∎

**Example 4.14 (Reading a sum).** Return to the opening example of Section 3. Let $\mathcal C$ have just the two independent variables $x,y$ of group $X$ and sector $I$, with body $[x]_a[y]_b$ at scalar temperatures $a\le b$. At any scalar temperature $c$,

$$
c_{\mathcal C}(T_c(x+y))
     =D(T_c\mid T_a)=W_I(e)(c-a)_+\log|X|.
$$

Indeed, both inputs are tapped at $a$, so their sum is tapped there and the defect bound gives the upper bound. For the lower bound, Lemma 4.12 shows that reading $x+y$ costs at least as much as reading $x$ in the context with just $[x]_a$. The latter cost is the displayed defect.

### 4.5. Order, capacity and deficit

Proposition 4.13 converts an implication about all extensions of all contexts into a numerical test in a single probe.

<!-- page 41 -->

**Definition 4.15 (Comparison of probes).** For the same group and sector, write $G\le F$ if $D(G\mid F)=0$. Two probes are *equivalent* if both defects vanish.

We identify equivalent probes in the order. When using a probe as a context or attaching it to another context we use a representative. Its seeds and seed value can depend on that choice.

**Proposition 4.16.** For probes with the same port group and sector, $G\le F$ is equivalent to the implication

$$
\mathcal C\text{ supplies }F(f)
 \quad\Longrightarrow\quad
 \mathcal C\text{ supplies }G(f)
$$

for every context $\mathcal C$ and every value $f$ of the given type with values in the port group. The relation is a preorder with join $F\vee G$. On identifying probes ordered both ways, length is strictly increasing on comparable classes and

$$
d(F,G)=D(G\mid F)+D(F\mid G)
$$

is a metric.

*Proof.* If the defect vanishes, apply Proposition 4.13 in each extension of $\mathcal C$. Conversely, test the implication on $F$ itself with $f$ its port. The occurrence supplies $F(f)$, so $G(f)$ is free there. This proves the equivalence and hence reflexivity and transitivity.

Attaching $F\vee G$ amounts to attaching both probes, with the same total seed subtraction. If both are supplied, the sum of the two increments is zero in every extension. Conversely, if their joint reading is supplied, take either attachment first and use nonnegativity of the two increments. Thus supply of the joint reading is equivalent to supply of both, giving the join. For $G\le F$ we have

$$
\ell(F)-\ell(G)=D(F\mid G),
$$

by $D(G\mid F)=0$. In particular length descends to the classes, as does defect by its expression using the join, and equality of lengths for a comparable pair forces equivalence.

For any third probe $H$, attach $G$ and then $H$ on the port of $F$. The second step has increment at most $D(H\mid G)$ by the defect bound. Reversing the order and dropping the last nonnegative increment gives the directed triangle inequality

$$
D(H\mid F)\le D(G\mid F)+D(H\mid G). \tag{4.2}
$$

Adding the same inequality with $F$ and $H$ interchanged gives the metric triangle inequality. Separation follows from the definition of the classes. ∎

**Lists of readings.** For example, a probe and its join with a weaker probe are equivalent but the join introduces the seeds of both probes. We need to know when we can change such a presentation inside a longer computation.

**Definition 4.17 (Lists of readings and joint increment).** Let $\mathcal L$ and $\mathcal M$ be finite lists of readings on values of a context $\mathcal C$. In each entry the group and type must agree with its probe. Attach a list by attaching all its entries with separate fresh seeds. Supply means supply of each entry. Two such lists are equivalent in $\mathcal C$ if attaching either one supplies the other.

The *joint increment* $c_{\mathcal C}(\mathcal L)$ is the sum of the successive reading increments, each computed in the context obtained after the preceding attachments.

<!-- page 42 -->

Writing $\mathcal C[\mathcal L]$ for the context after all attachments, telescoping gives

$$
c_{\mathcal C}(\mathcal L)
 =\Pi(\mathcal C[\mathcal L])-\Pi(\mathcal C)
     -\sum_{F(f)\in\mathcal L}s(F),
$$

with repetitions counted. Hence the joint increment is independent of order.

Suppose that after attaching $\mathcal L$ we have supply of $\mathcal M$. This remains true if we start in any extension $\mathcal E$ of $\mathcal C$. Comparing both orders gives

$$
c_{\mathcal E}(\mathcal L)
   = c_{\mathcal E}(\mathcal M)
     +c_{\mathcal E[\mathcal M]}(\mathcal L)
   \ge c_{\mathcal E}(\mathcal M).
$$

Moreover, wherever $\mathcal L$ is supplied in an extension, so is $\mathcal M$, by cut. Conversely this last implication in every extension suffices, since $\mathcal L$ is supplied after its own attachment.

In particular equivalent lists have equal joint increments even in extensions. Their attachments also supply the same readings on original values. Indeed, if $\mathcal C[\mathcal M]$ supplies a reading on a value of $\mathcal C$, then so does $\mathcal C[\mathcal L][\mathcal M]$ by persistence. Since $\mathcal C[\mathcal L]$ supplies $\mathcal M$, repeated cut removes the attachments of $\mathcal M$. The converse follows by symmetry. Equivalence gives no identification of the fresh seeds for use in later factors.

For probes $F,G$ on the same group and sector and any admissible argument $f$ in a context $\mathcal C$ we have

$$
c_{\mathcal C}(G(f))\le c_{\mathcal C}(F(f))+D(G\mid F). \tag{4.3}
$$

Indeed, attach $F(f)$ and then $G(f)$. The second increment is at most the defect, and reversing the order shows that the total increment bounds that of $G(f)$ alone. Taking all unchanged entries first gives the same bound for a replacement in a list. In particular, if $F\le G$, the two directions of (4.3) bound the increase in joint increment between $0$ and $\ell(G)-\ell(F)$. Equivalent probes give equivalent one-entry lists by the supply characterization.

**Floors and capacities.** The supply rules of Section 4.3 put every probe $F$ between two taps. In $F$ itself, a sufficiently low tap $T_a$ is supplied on the port, so $D(T_a\mid F)=0$. A sufficiently high tap $T_b$ supplies $F$ on every admissible argument. Thus $T_a\le F\le T_b$.

**Definition 4.18 (Floor and capacity).** For probes $F\ge T_a$ call $T_a$ the *floor* and set

$$
|F|_a=\ell(F)-\ell(T_a).
$$

This nonnegative relative length is the *capacity*.

If $f$ is tapped at $a$, that is, if $\mathcal C$ supplies $T_a(f)$, the defect bound gives

$$
c_{\mathcal C}(F(f))\le D(F\mid T_a)=|F|_a .
$$

**Definition 4.19 (Fresh variable at a floor).** A fresh variable tapped at $a$ is an independent variable with the specified alphabet and sector, occurring only in its tap at $a$. For a probe on $X$ we take the entire group $X$ as alphabet unless another range is specified.

For a fresh variable on the whole port group and with the port sector the bound is attained. This is exactly the test $D(F\mid T_a)$, possibly in product with a separate context. We may always display the floor tap explicitly in the probe by using the equivalent representative $F\vee T_a$.

<!-- page 43 -->

**Deficit.** The capacity of each reading is attained separately on a fresh variable. A list may use the same variables in several entries.

**Definition 4.20 (Deficit of a list).** Suppose each reading $F_i(f_i)$ in a list has a specified floor $T_{a_i}\le F_i$ with $f_i$ tapped at $a_i$. The *deficit* of the list is

$$
\sum_i |F_i|_{a_i}-
 c_{\mathcal C}\bigl((F_i(f_i))_i\bigr),
$$

where $c_{\mathcal C}$ denotes the joint increment of the list.

The deficit is nonnegative and can only increase on adjoining a reading, since the extra increment is at most the extra capacity. It is also monotone in each probe at fixed floor, by the list comparison above. The deficit measures the shortfall from capacity in a particular context. The defect compares two probes independently of the context. For example, read $F$ twice on the same fresh variable tapped at the floor $a$. The first increment is $|F|_a$, and the second reading is free. Here $D(F\mid F)=0$, while the deficit of the list is $2|F|_a-|F|_a=|F|_a$.

### 4.6. Witnesses and the modular lattice

We can now explain the role of the auxiliary variable in the opening example. A decomposition of a value can serve as evidence that a reading is supplied, even when we cannot choose the decomposition in the original context.

**Definition 4.21 (Compound probe and witnesses).** Let $x$ be the port and $y$ a finite tuple of *witness* variables, each with a finite abelian group and a sector. Given probes $F_1,\ldots,F_k$, take homomorphisms $\phi_i$ from the joint assignment group of $(x,y)$ to the respective port groups. Require joint injectivity and require each $\phi_i(x,y)$ to have the type of the port of $F_i$. Write the *compound probe* as

$$
H(x)\colon\quad
 \exists y,\qquad
 F_1(\phi_1(x,y)),\ldots,F_k(\phi_k(x,y)). \tag{4.4}
$$

The body consists of all the displayed probe factors. The seeds are the witnesses together with independent seeds for each $F_i$.

Joint injectivity and the construction in Section 4.1 give a probe. By sector inclusion the typing persists under substitution of values of the indicated types.

The quantifier $\exists y$ describes two ways to reason about supply. They differ in where the witnesses are available.

- To prove supply of $H(f)$, it suffices to give witness values of the stated types in the context and show that all the constituent readings are supplied. Attach those readings with distinct fresh seeds. They exhibit an occurrence of $H(f)$, so cut gives the conclusion in the original context.

- To use supply of $H(f)$, attach it. The resulting occurrence gives witnesses and occurrences of all the constituent readings in the extension. We can use them there and then apply cut when the conclusion concerns an original value. Supply alone does not require a choice of witnesses in the original context.

For example, replacing a constituent by a weaker probe on the same group and sector gives a weaker compound probe. Attach the original one, use its witnesses to supply the modified one, and apply cut. Thus the construction respects equivalence of constituents.

<!-- page 44 -->

**Proposition 4.22 (Lattice of probes).** For a fixed port group and sector the probe classes form a modular lattice. Its meet is represented by

$$
(F\wedge G)(x)\colon\quad
     \exists y,\qquad F(y),\quad G(x-y),
$$

where $y$ has the same group and sector as $x$. Length is a valuation on this lattice,

$$
\ell(F\vee G)+\ell(F\wedge G)=\ell(F)+\ell(G). \tag{4.5}
$$

*Proof.* Write $M$ for the displayed probe. Given supply of $F(x)$, use $y=x$ and the constant reading $G(0)$. Given supply of $G(x)$, use $y=0$. Thus $M$ is a lower bound. If $J$ is any lower bound, the two witness readings supply $J(y)$ and $J(x-y)$, hence $J(x)$ by addition. The witness rules therefore give $J\le M$.

In the context $M$, substitute $x+y$ for $x$, allowed by Lemma 3.20 since the two sectors agree. This leaves separate probes on $y$ and $x$, so $\Pi(M)=\Pi(F)+\Pi(G)$. Fixing the port at zero instead gives the context $F$ with $G(-y)$ attached. Its value equals that with $G(y)$, by the sign rule, so $s(M)=\Pi(F\vee G)$. Subtracting, and using $s(F\vee G)=s(F)+s(G)$, proves (4.5).

This makes the probe classes a metric lattice in the sense of [2, Chapter V, §7]. Indeed the sum of the two defects is now $\ell(F\vee G)-\ell(F\wedge G)$. We recall why the valuation also implies modularity. For $A\le C$ we have $A\vee(B\wedge C)\le (A\vee B)\wedge C$ in any lattice. Since $A\wedge(B\wedge C)=A\wedge B$ and $(A\vee B)\vee C=B\vee C$, applying (4.5) twice to each side gives the common length

$$
\ell(A)+\ell(B)+\ell(C)-\ell(A\wedge B)-\ell(B\vee C).
$$

Strict increase on comparable classes gives equality, the modular law. ∎

In particular $[y]_a[x-y]_b$ realizes $T_a\wedge T_b$. The length of the join integrates the maximum of $n\cdot a,n\cdot b$, so the valuation identity gives

$$
\ell(T_a\wedge T_b)
   =(\log |X|)\int_I \min\{n\cdot a,n\cdot b\}\,\frac{d\theta}{2}.
$$

Section 5 will show how to compare probes separately on the pieces of $I$ where the two points have a fixed order of temperature.

**Corollary 4.23 (Contraction).** For any three probes on the same port group and sector,

$$
\begin{aligned}
  D(B\vee A\mid C\vee A)&\le D(B\mid C),\\
  D(B\wedge A\mid C\wedge A)&\le D(B\mid C).
 \end{aligned}
$$

*Proof.* For an increase from $U$ to $V$, the length increments from $U\vee A$ to $V\vee A$ and from $U\wedge A$ to $V\wedge A$ are nonnegative. By (4.5) they sum to $\ell(V)-\ell(U)$. For either operation $P$, monotonicity gives $P(B)\vee P(C)\le P(B\vee C)$. Thus

$$
D(P(B)\mid P(C))\le \ell(P(B\vee C))-\ell(P(C))
                 \le \ell(B\vee C)-\ell(C).\qedhere
$$

∎

### 4.7. Pulls and transfer along homomorphisms

We often want to read a homomorphic image of a value, for instance its residue modulo a subgroup. We ask which readings of the image can be obtained from a given reading of the original value. Fix a common sector $I$ and floor point $a$ for all groups under consideration. We work with probes above the corresponding floor $T_a$. To test a supply implication between two such probes on the same group it suffices to use arguments already tapped at the floor, because either reading supplies that tap.

<!-- page 45 -->

**Definition 4.24 (Pull of a probe at a fixed floor).** Given a homomorphism $\alpha:X\to Y$ and a probe $F$ on $Y$, define its *pull* on $X$ by

$$
(\alpha^*F)(x)\colon\quad T_a(x),\qquad F(\alpha x).
$$

The floor tap ensures separation even when $\alpha$ has a kernel. At zero port it is a constant factor of value zero, so $s(\alpha^*F)=s(F)$. When $x$ is tapped at the floor, the two readings $(\alpha^*F)(x)$ and $F(\alpha x)$ are equivalent. Indeed the extra tap is supplied in every extension, and each attachment therefore supplies the other. In particular the two increments agree.

Consequently pull preserves order, since on such arguments each supply implication on $Y$ gives the corresponding implication on $X$. It preserves joins as well, since supply of the join on $\alpha x$ is equivalent to supply of both readings there. Pulls compose contravariantly, since a floor tap on $x$ gives one on $\alpha x$, so intermediate floor taps in a composition can be removed. Pull by the identity preserves the probe class, and every pull takes floor to floor. If $b$ is no lower than $a$ across the sector, raising the floor commutes with pulls in the sense

$$
\alpha_b^*(F\vee T_b)=\alpha_a^*F\vee T_b ,
$$

where the subscripts denote the floor points. On arguments tapped at $b$, both sides ask just for $F$ on the image.

Pull also contracts defects,

$$
D(\alpha^*G\mid\alpha^*F)\le D(G\mid F),
 \qquad |\alpha^*F|_a\le |F|_a . \tag{4.6}
$$

For the first bound test in the context $\alpha^*F$ with port $x$. Attaching $(\alpha^*G)(x)$ has the same increment as attaching $G(\alpha x)$, and $F(\alpha x)$ is supplied. Apply Proposition 4.13. In the first inequality replace $F$ by the floor and $G$ by $F$ to obtain the capacity bound.

**Example 4.25.** For a homomorphism $\alpha:X\to Y$ and scalar temperatures $a\le b$, the pull of the tap $T_b$ has capacity

$$
|\alpha^*T_b|_a
          =(b-a)W_I(e)\log|\alpha(X)|.
$$

Indeed choose a set-theoretic section $\sigma$ of $\alpha$ on its image. Reindex $x$ as $\sigma(u)+v$ with $u\in\alpha(X)$, $v\in\ker\alpha$, both of the port sector. This is a bijection of alphabets allowed by Lemma 3.20. At $a$ the tap of $x$ is interchangeable with the pair of taps of $u,v$. At $b$ the image tap records $u$ alone. Subtracting the floor value leaves exactly the increase for copying $u$ from $a$ to $b$.

**The greatest available reading on the image.** Suppose we have a probe $B$ on $X$ and want to read $F$ on the image in $Y$. If $\alpha^*F\le B$, the whole reading is available. Otherwise we seek the greatest $G\le F$ for which $\alpha^*G\le B$. For the identity homomorphism the answer is $B\wedge F$, with witness decomposition $y=x+(y-x)$. For a general homomorphism we use $y=\alpha x+(y-\alpha x)$.

**Definition 4.26 (Transfer under a homomorphism).** Let $\alpha:X\to Y$ be a homomorphism of finite abelian groups. Let $B$ on $X$ and $F$ on $Y$ have a common port sector and lie above the floor at $a$. With a witness $x$ in $X$ of that same sector, put

$$
C(y)\colon\quad \exists x,\qquad B(x),\quad F(y-\alpha x).
$$

We call $C$ the transfer of $B$ under $\alpha$ with upper bound $F$.

<!-- page 46 -->

This is a compound probe because $x$ and $y-\alpha x$ together determine $(x,y)$.

**Proposition 4.27 (Transfer).** In Definition 4.26, $C$ lies above the floor and is the greatest probe $G\le F$ above the floor such that $\alpha^*G\le B$. Moreover,

$$
\alpha^*C=B\wedge\alpha^*F,\qquad
 \ell(C)=\ell(F)-D(\alpha^*F\mid B).
$$

*Proof.* The two witness readings supply floor taps on $x$ and $y-\alpha x$, hence on $y$. The witness $x=0$ shows $C\le F$. For a floor-tapped argument $z$ the witness conditions for $(\alpha^*C)(z)$ are

$$
B(x),\qquad F(\alpha(z-x)).
$$

The first gives the floor tap of $x$, so $z-x$ is also tapped there. Hence these witnesses supply $B(x)$ and $(\alpha^*F)(z-x)$, the conditions for the meet. Conversely a witness for the meet gives both displayed readings and thus supplies $C(\alpha z)$. In each direction we may first attach the supplied probe to obtain its witness and then apply cut, since the conclusion is a reading on the original $z$. This proves the first identity and in particular $\alpha^*C\le B$.

Suppose $G\le F$ and $\alpha^*G\le B$. The witness readings for $C(y)$ supply $G(\alpha x)$ and $G(y-\alpha x)$. Addition supplies $G(y)$, proving $G\le C$.

As in the calculation for the meet, substitute $y+\alpha x$ for $y$. This is triangular because $x,y$ have the same sector. It separates the probes, giving $\Pi(C)=\Pi(B)+\Pi(F)$. At zero port we have $B$ with $F(-\alpha x)$ attached. By the sign rule we may replace the attachment by $F(\alpha x)$. Since $B$ supplies the floor tap of $x$, we may insert it for free, obtaining $B\vee\alpha^*F$. Thus

$$
s(C)=\Pi(B\vee\alpha^*F)=\Pi(B)+s(F)+D(\alpha^*F\mid B),
$$

using $s(\alpha^*F)=s(F)$. Subtraction gives the length formula. ∎

If pull preserves the length increase between two endpoints, it preserves every intervening increase, as in the argument for passage to a residue in [19, Section D8]. Here transfer also gives an inverse on the whole interval.

**Lemma 4.28 (Interval lemma).** Let $\alpha:X\to Y$ be a homomorphism of finite abelian groups, and let $F_0\le F_1$ be probes on $Y$ of the same port sector above the floor at $a$. If

$$
\ell(\alpha^*F_1)-\ell(\alpha^*F_0)=\ell(F_1)-\ell(F_0),
$$

then pull gives a lattice isomorphism

$$
[F_0,F_1]\longrightarrow[\alpha^*F_0,\alpha^*F_1]
$$

preserving length differences and directed defects.

*Proof.* By (4.6) length increments can only decrease. Given a subinterval, split the full increment at its endpoints. Equality for the total forces equality for every piece. Since pull preserves joins, this also preserves the defect of any pair in the interval. Thus pull preserves and reflects order. Given $B$ in the target interval, apply Proposition 4.27 with $F=F_1$. The maximality assertion gives $F_0\le C\le F_1$, and the meet formula gives $\alpha^*C=B$. Surjectivity completes the proof. ∎

For example, if $\alpha$ is surjective and $a\le b$ are scalar temperatures, Example 4.25 gives equality of capacities at $T_b$. The lemma therefore identifies the entire interval $[T_a,T_b]$ on $Y$ with $[T_a,\alpha^*T_b]$ on $X$.

Pulls and transfers change the port group while keeping the sector fixed. We next keep the group fixed and ask how much of a probe can be recovered from its restrictions to smaller sectors.

<!-- page 47 -->

## 5. Angular decomposition and limits of probes

A tap at $a$ has temperature $n\cdot a/(n\cdot e)$ in direction $n$. How can we read a value of type $I$ at a high temperature on a subsector $J$ and only at the floor elsewhere? The temperature of a single tap varies continuously. We will realize the jump by a probe. More generally, the probe lattice on $I$ is a product over the pieces of any finite partition of $I$.

The difficulty lies in proving that length and defect add across a cut of the port sector even when seed sectors straddle the cut. We separate the two contributions by translating a second copy of the probe far in a direction that raises it on one side and lowers it on the other. Additivity will let us verify a prescribed list of restrictions by a single length computation. The construction writes the port as a sum of witnesses, one of each piece's type, and a remainder tapped as high as we wish. In Sections 5.5–5.6 we pass to limits in which this remainder is tapped at every fixed temperature. Section 6 uses the witnesses to change types between successive multiplications.

### 5.1. Restriction of the port sector

Fix a tensor functional and a vertical unit vector $e$ as in Section 3.3. To test what a probe supplies on a smaller sector, we change just the admissible arguments at its port.

**Definition 5.1 (Restriction to a sector).** For a probe $F$ on the finite abelian group $X$ with sector $I$, and a sector $J\subseteq I$, let $F|_J$ be the probe obtained by changing the sector of the port to $J$. Keep every seed sector and all the body factors unchanged.

This is a probe since the symmetries of Section 4.1 are independent of the sectors.

Restriction narrows the class of admissible arguments. If a value $x$ already has type $J$, the readings $F(x)$ and $(F|_J)(x)$ have identical attachments, including identical seed values, in every extension. In particular they have the same supply condition. Moreover, for two probes on $X$ with sector $I$,

$$
D(G|_J\mid F|_J)\le D(G\mid F). \tag{5.1}
$$

Indeed, take $x$ to be the port variable in the context $F|_J$. There $F(x)$ is supplied, and the left side is the increment of attaching $G(x)$. Apply the defect bound of Section 4.4.

Thus restriction is well defined and monotone on probe classes. It commutes with joins by the construction using independent seeds. Write $F+v$ for translation of all the points of $F$ by $v$. Translation is a lattice automorphism, since simultaneous translation preserves defects and has an inverse. Restriction commutes with this operation. It also commutes with the pulls of Section 4.7, using the same floor point on the smaller sector. Indeed, the floor inequality persists by monotonicity, and the defining factors of the pull are unchanged.

### 5.2. Angular additivity of length

For a tap, length is an angular integral by Section 3.3. For a general probe we first study the increment of reading a translated copy in the presence of the original. This increment scales exactly under integer dilations of the translation vector. Replacing the probe by a tap changes the increment by a bounded amount independent of the vector, so in fact the two increments coincide.

**Lemma 5.2 (Translation).** For a probe $F$ on $X$ with sector $I$ and any plane vector $v$,

$$
D(F+v\mid F)=(\log |X|)\int_I (n\cdot v)_+\,\frac{d\theta}{2}.
$$

In particular $F\le F+v$ if $n\cdot v\ge0$ throughout $I$.

<!-- page 48 -->

*Proof.* Put $u_F(v)=D(F+v\mid F)$. This is the increment of attaching a translated probe to the port of $F$. The value after attachment is convex in $v$ and the seed value is affine by Section 3.4. Thus $u_F$ is convex. The defect triangle inequality through $F+v$ gives $u_F(v+w)\le u_F(v)+u_F(w)$ by translation invariance. Since $u_F(0)=0$, convexity and subadditivity give opposite inequalities in

$$
u_F(mv)=m u_F(v) \qquad (m=1,2,\ldots).
$$

For a tap $T$ on the same group and sector, the defect triangle inequality through $T$ and $T+v$, and then its counterpart with $F,T$ interchanged, give

$$
|u_F(v)-u_T(v)|\le D(F\mid T)+D(T\mid F).
$$

Apply this bound at $mv$, divide by $m$, and let $m$ tend to infinity. Hence $u_F=u_T$. For $T=T_0$, the tap defect formula (4.1) gives the displayed integral. The order assertion follows by applying the formula to $-v$ starting from $F+v$. ∎

A partition of a sector is a finite covering by subsectors with pairwise disjoint interiors. Shared endpoints play no role in the integrals.

**Theorem 5.3 (Angular additivity).** If $\mathcal P$ partitions $I$ and $F,G$ are probes on $X$ with sector $I$, then

$$
\ell(F)=\sum_{J\in\mathcal P}\ell(F|_J),\qquad
 D(G\mid F)=\sum_{J\in\mathcal P}D(G|_J\mid F|_J).
$$

Thus one can test order and equality on the pieces. Restriction to any subsector preserves meets as well as joins.

*Proof.* It suffices to prove the length formula for a split into two sectors $J,K$. Choose a vector $v$ perpendicular to the common endpoint direction and orient it so that

$$
J=\{n\in I:n\cdot v\le0\},\qquad
 K=\{n\in I:n\cdot v\ge0\}.
$$

Such a choice works since the arc $I$ has length less than $\pi$. For $F\le G$ put $\Delta=\ell(G)-\ell(F)$ and denote the corresponding increases after restriction by $\Delta_J,\Delta_K$. We claim that

$$
\Delta\ge\Delta_J+\Delta_K .
$$

This one inequality suffices. Indeed choose bounding taps $T_a\le F\le G\le T_b$ as in Section 4.5. For the full increase from $T_a$ to $T_b$ we have equality by the angular integral for taps. As the increases telescope, the claim forces equality on every link. Starting at $T_a$ then gives length additivity for $F$ and $G$, and we can take $G=F$ for any probe $F$.

*Separating the two increases.* The restriction inequality (5.1) bounds each of $\Delta_J,\Delta_K$ by $\Delta$, since the length increase between comparable probes is a directed defect. To bound their sum, use a prime for translation by $tv$ with $t>0$ and split the increase into two steps

$$
F\vee F' \ \le\ G\vee F' \ \le\ G\vee G'.
$$

The total length increase is $\Delta$, since $D(G'\mid G)=D(F'\mid F)$ by Lemma 5.2. We bound the first step from below on $J$ and the second on $K$ by (5.1).

<!-- page 49 -->

On $J$, Lemma 5.2 gives $F'|_J\le F|_J$, so the first step there is exactly $F|_J\le G|_J$. On $K$, suppress the restriction signs. We have $G\le G'$, so the second step there has length increase

$$
\ell(G')-\ell(G\vee F')
   =\Delta_K-D(G\mid F').
$$

Indeed, $\ell(G')-\ell(F')=\Delta_K$ by common translation. To estimate the error, use the bounding taps on $K$. By the defect triangle inequality through $T_a'$ and $T_b$,

$$
\begin{aligned}
  0\le D(G\mid F')&\le D(T_b\mid T_a')\\
    &=(\log |X|)\int_K
       \bigl(n\cdot (b-a-tv)\bigr)_+\,\frac{d\theta}{2}
       \longrightarrow 0 .
 \end{aligned}
$$

The integrand is bounded by $\|b-a\|$ and tends to zero except at the common endpoint. Adding the estimates for the two steps gives

$$
\Delta\ge\Delta_J+\Delta_K-D(G|_K\mid F'|_K).
$$

Letting $t$ tend to infinity proves the claim.

*Defect and the lattice operations.* Iterating the two-piece formula gives the result for any partition. The defect formula follows by applying length additivity to the join and using Section 5.1. Each summand is nonnegative, giving the order test. Finally

$$
(F\wedge G)|_J\le (F|_J)\wedge(G|_J)
$$

by monotonicity. Summing lengths over the partition gives equality of the sums by the valuation identity of Section 4.6 and the join formula. Strict increase of length on comparable classes gives equality on every piece. Any subsector can be included as a piece of a partition. ∎

### 5.3. Splicing prescribed readings

The order test makes restriction to a partition injective on classes. For surjectivity we adapt the witness construction of Section 4.6. Give each piece a witness of that piece's type, read it with the prescribed probe and tap the difference between the port and the sum of the witnesses. Place the last tap high enough to dominate every prescribed probe on its piece. At port zero we can then bound the seed value from above by replacing the last tap with separate taps of all the witnesses at the same point. This gives the lower bound on length needed to prove that the construction loses nothing on any piece.

**Definition 5.4 (Splice).** For a partition of a port sector and a probe class on each piece, all with the same group, a splice is a class on the whole sector whose restrictions are the given classes.

**Theorem 5.5 (Product decomposition).** For a finite abelian group $X$ and a partition $\mathcal P$ of $I$, restriction identifies the lattice of probe classes on $X,I$ with the product of the lattices on $X,J$ for $J\in\mathcal P$. Length and directed defect are sums over the factors.

Given representatives $G_J$ of the prescribed classes, choose a point $b$ with $G_J\le T_b$ on each $J$. Their *splice* has a representative $F$ given by

$$
F(x)\colon\quad
 \exists (y_J)_{J\in\mathcal P},\qquad
 \bigl(G_J(y_J)\bigr)_{J\in\mathcal P},\quad
 T_b\Bigl(x-\sum_{J\in\mathcal P}y_J\Bigr). \tag{5.2}
$$

Here $y_J$ is a witness in $X$ of sector $J$, and the last tap has sector $I$. For this representative the seed value is

$$
s(F)=\sum_{J\in\mathcal P}s(G_J)+\ell(T_b),
$$

where the last length is taken on $I$.

<!-- page 50 -->

*Proof.* A sufficiently high scalar temperature works for $b$, since there are finitely many pieces. The witness arguments and the residual argument together determine all of $x,(y_J)_J$, and the residual has type $I$. Thus (5.2) is a compound probe as in Section 4.6. On restricting the port to $J$, given supply of $G_J(x)$, use $y_J=x$ and all other witnesses zero. The remaining readings are on constants, so $F|_J\le G_J$.

To see that there is no loss on any piece, first reindex by replacing $x$ with $x+\sum_J y_J$. This change is allowed by Section 3.6, since all witness sectors lie in $I$. It separates the context into a product, giving

$$
\Pi(F)=\sum_J \Pi(G_J)+\ell(T_b).
$$

For the seed value set $x=0$ instead. From separate taps of all the $y_J$ at $b$ one can form the tap of $-\sum_J y_J$ there by an integral map. Therefore

$$
s(F)\le \sum_J \Pi(G_J\vee T_b)
       = \sum_J s(G_J)+\ell(T_b).
$$

In the middle expression each join is on the corresponding $J$. It has the seed value of $G_J$ and the length of the tap on that piece by the choice of $b$. These tap lengths add to the length on $I$. Subtracting gives $\ell(F)\ge\sum_J\ell(G_J)$. The reverse inequality follows from $F|_J\le G_J$ and Theorem 5.3. Thus equality holds in the seed bound and in every restricted comparison. Theorem 5.3 now gives the lattice assertion. ∎

### 5.4. Angular masks

The simplest use of splicing is to choose different tap points on different pieces. To express the resulting length in terms of temperature, we absorb the denominator in the temperature formula into the measure of directions.

**Definition 5.6 (Angular mass and normalized direction).** On the open upper semicircle put

$$
n'=\frac{n}{n\cdot e},\qquad
 d\omega(n)=(n\cdot e)\,\frac{d\theta}{2},\qquad
 \omega(I)=\int_I d\omega .
$$

The points $n'$ lie on the affine line $n'\cdot e=1$. The temperature of the point $a$ is $n'\cdot a$. Every affine function on this line has that form, and the point $te$ has constant temperature $t$.

**Definition 5.7 (Angular mask).** Let $h$ be a function on $I$ that is affine in $n'$ on the interior of each piece of a partition. We allow jumps and disregard values at endpoints. On the group $X$, the *mask* $T[h]$ is the splice of the taps having temperature $h$ on the respective pieces. In particular $T_a=T[n'\cdot a]$ for a point $a$.

Refining the partition leaves the class unchanged by Theorem 5.5. Restricting a mask restricts $h$, and translation by $v$ adds $n'\cdot v$ to $h$. For two masks one has

$$
\begin{aligned}
   T[h]\vee T[g]&=T[\max(h,g)],&
   T[h]\wedge T[g]&=T[\min(h,g)],\\
   \ell(T[h])&=(\log|X|)\int_I h\,d\omega,&
   D(T[g]\mid T[h])&=(\log|X|)\int_I(g-h)_+\,d\omega.
 \end{aligned}
$$

Indeed, refine the common partition at the crossings of the affine functions. On each piece the taps are comparable by Lemma 5.2. The assertions now follow from the tap formula and Theorem 5.3. For $|X|>1$, order of masks is precisely pointwise order of temperatures away from the finitely many endpoints. In particular, if a value $x$ of type $I$ is tapped at a nonempty finite set of points, the context supplies $T[h](x)$ whenever $h$ is bounded above by the maximum of the corresponding temperatures.

<!-- page 51 -->

**Proposition 5.8 (Masks and homomorphisms).** Let $x$ be an $X$-value of type $I$, and let $\alpha_i:X\to Y_i$ be a nonempty finite family of homomorphisms of finite abelian groups. Supply of $T[h](x)$ implies supply of $T[h](\alpha_i x)$ for each $i$, using the same temperatures on the respective groups. The converse holds if the family is jointly injective. In particular a mask on a tuple is equivalent to the list of masks on its coordinates, using a common sector.

*Proof.* Choose a scalar floor below the mask and low enough that $x$ is tapped there, as in Section 4.3. Write $T_X[h]$ to show the group. We claim $\alpha_i^*T_{Y_i}[h]\le T_X[h]$ for each $i$ and, in the jointly injective case,

$$
\bigvee_i\alpha_i^*T_{Y_i}[h]=T_X[h].
$$

By compatibility with restriction, both assertions can be tested on the pieces where the mask is a single tap. At this tap point the images are computed from the argument, and a jointly injective tuple of images determines the argument. The extra floor tap required in a pull is supplied by the argument tap. This proves the comparisons. Apply the description of pull on a floor-tapped value in Section 4.7. ∎

At a single tap we may compute an arbitrary function of the label. For a mask the argument above uses additivity to form pulls before restricting to the individual pieces. This distinction will matter when we lift residues to integers in Section 6.7.

### 5.5. Cone values modulo vanishing errors

Fix a partition and a scalar floor $a$. At index $i$ take the splice in Theorem 5.5 with $T_a$ on every piece and a scalar temperature $b_i\ge a$ for the last tap, where $b_i\to+\infty$. Each splice represents $T_a$. If $x$ is tapped at $a$, the attachment

$$
\exists (y_J)_J,\qquad
     (T_a(y_J))_J,\qquad T_{b_i}\Bigl(x-\sum_J y_J\Bigr) \tag{5.3}
$$

therefore has zero increment. For fixed sector and nontrivial group, the full change in value before subtracting the seed value is $\ell(T_{b_i})$, which tends to infinity. The benefit of the construction is that for every fixed temperature $h$, the residual $x-\sum_J y_J$ has a tap at $h$ for all sufficiently large $i$.

Taking extended real limits of the two values separately would leave the seed subtraction undefined. We keep their difference by passing to a quotient of sequences, identifying two sequences only when their difference tends to zero along the chosen ultrafilter. OpenAI [19, Section D7] used normalized differences to define a modular lattice in the limit. Here we measure the error directly in units of cone value.

**Comparing sequences of cone values.**

**Definition 5.9 (Cone values modulo vanishing errors).** Fix a countably infinite index set and a nonprincipal ultrafilter $\mathscr U$ on it. As in Definition 2.6, call a set in $\mathscr U$ large. Write $\lim_{\mathscr U}a_i=0$ when $\{i:|a_i|<\epsilon\}$ is large for every $\epsilon>0$. For real sequences define equality and order of their classes by

$$
\begin{aligned}
 [a_i]_{\mathscr U}=[b_i]_{\mathscr U}
   &\ \Longleftrightarrow\ \lim_{\mathscr U}(a_i-b_i)=0,\\
 [a_i]_{\mathscr U}\le [b_i]_{\mathscr U}
   &\ \Longleftrightarrow\ \lim_{\mathscr U}(a_i-b_i)_+=0 .
 \end{aligned}
$$

<!-- page 52 -->

These define a totally ordered real vector space on the equivalence classes. Indeed, the null sequences form a vector subspace, the positive-part inequality is compatible with the equivalence and with addition, and one of $a_i\le b_i$, $b_i\le a_i$ holds on a large set. A class bounded above and below by real numbers equals its real ultralimit by compactness. Unbounded classes retain the differences of divergent values. For instance, on the positive integers $i+1$ and $i$ give classes differing by one.

We only multiply classes by real scalars. When several factors vary, we compute the product at each index before taking its class. For example, on a fixed sector $I$ take groups $X_i$ with $|X_i|>1$ tending to infinity. Increasing a tap temperature by $1/\log |X_i|$ has increment $\omega(I)$ on the port of the original tap by Section 5.4, even though the temperature increment has class zero. The same convention applies to the products in the entropy bound of Section 3.5.

**Constructions and supply.** At each index choose a tensor functional on a valued field and a vertical direction. Contexts, probes, groups, sectors, values and points may all be sequences. By *pointwise* we mean at each index of a large set. Data need only be specified there, and finitely many such conditions can always be imposed at once. An extension is pointwise an extension of the given contexts. Occurrences, attachments and the constructions of the preceding sections are likewise pointwise. Cone values, lengths, increments and defects lie in the ordered space just defined. We usually omit the brackets for their classes.

**Definition 5.10 (Supply and order in the limit).** A context $(\mathcal C_i)$ supplies $F(f)$ if for every sequence of extensions $(\mathcal C'_i)$, including the original context,

$$
\lim_{\mathscr U} c_{\mathcal C'_i}(F_i(f_i))=0.
$$

For probes on a common sequence of groups and sectors we put $G\le F$ if $D(G\mid F)=0$ in that space. As before we identify probes when both comparisons hold.

Equivalently, supply means that for each real $\epsilon>0$, on a large set of indices the increment is less than $\epsilon$ in *every* extension at that index. Indeed, if this failed, on a large set we could choose one violating extension per index. This uniform estimate allows positive increments at every index. For a fixed nontrivial group and sector, the tap $T_0$ supplies $T_{1/i}$ on its port in the limit, since the defect $\omega(I)\log|X|/i$ bounds the increment in every extension. At each index this defect is positive in the port context itself.

In applying a rule to a finite list, the number of entries is fixed independently of the index. Each entry can itself be a sequence of arbitrarily large objects. Thus we can attach one probe built from a growing number of constituents, but inferring that its increment tends to zero from estimates on individual constituents would require a bound on the total error.

### 5.6. The calculus in the limit

The example of $T_{1/i}$ shows why one cannot invoke a rule with a supply hypothesis separately at each index. There are two ways to proceed. An inequality that holds unconditionally at each index passes directly to the ordered space. When an actual occurrence is needed, we first attach a representative of the supplied probe and remove the attachment at the end by cut.

<!-- page 53 -->

**Proposition 5.11 (Probe calculus in the ordered space).** With the conventions of Section 5.5, the supply, defect, lattice, pull and transfer rules of Section 4 hold for probe sequences. Lists in these rules have fixed finite length. The high and low taps bounding a probe may depend on the index. The angular decomposition of Sections 5.1–5.3 holds for partitions with a fixed finite number of pieces. For sequences of masks the length, defect and lattice formulas of Section 5.4 hold with the expressions evaluated pointwise before taking classes. Proposition 5.8 holds for a fixed finite family of homomorphisms.

*Proof.* *From supply to an occurrence.* Nonnegativity of increments and supply from an occurrence hold pointwise. Cut (Lemma 4.9) uses only nonnegativity and order independence of a joint increment. If attaching two readings in one order costs zero in every extension, the two nonnegative increments in reverse order must also vanish.

In particular we may compute on supplied taps by attaching them, computing pointwise and applying cut. For the entropy bound compare attaching the supplied taps before and after the new taps. Their increments vanish in both orders and they leave the distribution of the value unchanged. We can thus apply Proposition 3.17, multiplying width and entropy at each index. For the addition rule, attach the supplied $F(f)$. Shear gives equal increments for $F(g)$ and $F(g+f)$ pointwise in this extension. Attaching $F(f)$ last in each comparison proves the equality in the original context. Sign symmetry already holds pointwise.

The pointwise list bound (4.3) gives

$$
c_{\mathcal C}(G(f))\le c_{\mathcal C}(F(f))+D(G\mid F).
$$

When $F(f)$ is supplied, the first term on the right vanishes in every extension. As before, testing on the port of $F$ attains the defect. This gives the defect bound and characterizes $G\le F$ by the implication from supply of $F(f)$ to supply of $G(f)$. The list comparisons of Section 4.5 follow by cut and order independence.

*Lattice operations and witnesses.* By Corollary 4.23, joins and meets contract directed defects in each argument. Thus both descend to classes, and the lattice identities pass to the limit. We recover the stated order because

$$
D(F\vee G\mid F)=D(G\mid F),\qquad D(F\mid F\vee G)=0
$$

pointwise. Hence $G\le F$ exactly when $F\vee G=F$ on classes. In that case $\ell(F)-\ell(G)=D(F\mid G)$, giving strict increase on comparable classes. Together with (4.5) this proves modularity as in Proposition 4.22. Choose high and low bounding taps at each index by Section 4.5.

The witness rules of Section 4.6 still apply. Attaching a supplied compound probe gives actual witnesses at each index. Conversely, given witnesses with a fixed finite list of constituent readings supplied in the limit, attach those readings to obtain an occurrence of the compound probe. Cut removes the preliminary attachments for conclusions on original values. In particular, the construction respects replacement of any constituent by an equivalent probe.

*Pulls and transfer.* If $T_a\le F$ holds only in the ordered space, use the equivalent representative $F\vee T_a$ above the floor pointwise. Both pull and transfer are compound probes, so the witness rules justify these replacements of constituents. Thus the pull identities, the contraction (4.6) and both formulas for the transfer in Proposition 4.27 follow by applying Section 4.7 pointwise to these representatives. In the change-of-floor rule, $b$ must be no lower than $a$ across the sector pointwise. On an argument tapped at $a$, a pull is still equivalent to the reading on the image, by cut of the extra floor tap.

<!-- page 54 -->

Maximality of the transfer $C$ needs a further argument. Suppose $T_a\le G\le F$ and $\alpha^*G\le B$ in the limit. The witness readings $B(x),F(y-\alpha x)$ for $C(y)$ supply $G(\alpha x)$ and $G(y-\alpha x)$, hence $G(y)$. Thus $G\le C$ even when the comparisons fail pointwise. The proof of Lemma 4.28 now applies in the ordered space, using contraction, preservation of joins and transfer.

*Angular restrictions.* Translation invariance, Lemma 5.2 and the angular sum formulas hold pointwise. A fixed finite sum of nonnegative classes vanishes exactly when each vanishes. Thus the pieces still detect order. For surjectivity use (5.2) with a sufficiently high tap at each index. If the given tap dominates each piece only in the limit order, the proof of Theorem 5.5 still gives both the splice and its seed formula. Indeed, the upper bound on the seed value uses only equality of the lengths of the joins with the tap lengths, which holds in the ordered space. Finally, use the pointwise mask identities and, for the homomorphism rule, the pointwise pull comparisons at sufficiently low floors. Explicitly, the order $T[g]\le T[h]$ for sequences of masks means

$$
\lim_{\mathscr U}\left((\log|X_i|)\int_{I_i}(g_i-h_i)_+\,d\omega_i\right)=0 .
$$

The group size and the angular measure both enter before we take the limit. The comparison can hold even if the temperatures fail the pointwise order test at every index. ∎

The value identities for translations and triangular reindexing, and the inequalities for integral maps at the individual points, apply pointwise. Convexity inequalities also pass to the ordered space with fixed real weights. In particular, if a convex function of a real variable with values in this space takes the same value at $s<t$, then it takes at least this value at each $r<s$. Indeed, write $s$ as a convex combination of $r,t$ and rearrange the inequality.

**Approximation by probes.** The angular decomposition so far uses a fixed finite partition. To treat measurable profiles in Section 8, we will refine partitions and take limits of the resulting probes. To measure convergence we need only compare the distance of Proposition 4.16 with positive real tolerances. We therefore take extended real limits of distances, continuing to subtract cone values in the ordered space. Completeness will let us represent the limit by one sequence of actual probes, with seeds available for attachment.

**Proposition 5.12 (Metric completeness).** Fix sequences of port groups and sectors. On probe classes the extended metric

$$
d(F,G)=\lim_{\mathscr U}
   \bigl(D(F_i\mid G_i)+D(G_i\mid F_i)\bigr)\in[0,+\infty]
$$

is complete. Order is closed for this metric, as is supply of $F(x)$ as a condition on $F$ with the context and value fixed. Translations, restrictions, joins, meets and pulls above a floor are continuous in the probes for fixed auxiliary data.

*Proof.* The sum of the two directed defects satisfies the metric axioms in the ordered space by Section 4.5. Taking its extended real limit preserves these axioms, since a nonnegative class with limit zero is zero.

To prove completeness we use the diagonal argument for metric ultralimits [18, Lemma 2.4.2]. The terms of a Cauchy sequence eventually lie at finite distance from one another. Select and relabel a subsequence $F^{(j)}$, $j\ge1$, such that $d(F^{(j)},F^{(j+1)})<2^{-j}$. Choose representatives everywhere, filling unused indices with taps. Enumerate the index set by the positive integers. Let $E_k$ consist of the indices $i>k$ where the first $k$ inequalities

$$
d\big(F^{(j)}_i,F^{(j+1)}_i\big)<2^{-j},
     \qquad 1\le j\le k ,
$$

<!-- page 55 -->

hold for the ordinary probe distances. These sets are large by finite intersection, decrease with $k$ and have empty intersection. With $E_0$ the whole index set, put

$$
k(i)=\max\{k:i\in E_k\},\qquad F_i=F^{(k(i)+1)}_i .
$$

On $E_j$, the distance of $F_i$ from $F^{(j)}_i$ is at most $\sum_{r=j}^{k(i)}2^{-r}$. Hence $d(F,F^{(j)})\le 2^{1-j}$. This proves convergence of the subsequence and therefore of the original sequence.

For closedness of order, suppose $F^{(j)}\le G^{(j)}$ and the two sequences converge to $F,G$, respectively. By the directed triangle inequality,

$$
D(F\mid G)\le D(F\mid F^{(j)})+D(G^{(j)}\mid G).
$$

The extended real limit of the right side is at most $d(F,F^{(j)})+d(G^{(j)},G)$, which tends to zero. Thus $D(F\mid G)=0$ in the ordered space. When $d(F,G)<\infty$, the sum of the two defects in the ordered space is the real number $d(F,G)$. Since $\ell(F)-\ell(G)=D(F\mid G)-D(G\mid F)$, we have

$$
\begin{aligned}
   |\ell(F)-\ell(G)|&\le d(F,G),\\
   |c_{\mathcal C}(F(x))-c_{\mathcal C}(G(x))|&\le d(F,G).
 \end{aligned}
$$

The second bound is the list comparison of Section 4.5 in both directions. The differences are thus real even when the individual quantities are unbounded. Applying the second bound in every extension proves closedness of supply. Continuity follows from translation invariance and contraction of defects in each argument of the other operations. ∎

**Iterated limits.** We will first refine a construction with its other parameters fixed and then vary those parameters. An estimate in the inner limit may have an error depending on the outer parameters. For a supply conclusion we need this estimate in every extension.

**Definition 5.13 (Iterated ultrafilter and final ordered space).** For an outer index $i$ and an inner index $j$, use the iterated ultrafilter. A condition holds on a large set of pairs if for a large set of outer indices it holds on a large set of inner indices. The inner index set and ultrafilter may depend on $i$. We call the ordered space for this ultrafilter on pairs the *final* ordered space.

An equality or weak inequality in the inner ordered spaces for a large set of $i$ passes to the final ordered space. The same is true with real errors $\delta_i\ge0$ tending to zero in the outer limit. Indeed, for any $\epsilon>0$ one can first require $\delta_i<\epsilon/2$, and then bound the remaining error by $\epsilon/2$ on an inner large set.

In particular, inner supply for a large set of outer indices implies final supply. More generally, suppose that for a large set of $i$ the reading increment in every extension of the $i$-th inner context is at most $\delta_i$, with the same real bound for all these extensions and $\delta_i$ tending to zero in the outer limit. Fix an arbitrary final extension. It gives an inner extension for a large set of $i$, which may depend on the final extension. The preceding estimate and nonnegativity give zero final increment, as required for supply.

The reverse passage can fail. An increment equal to $1/i$ independently of $j$ is zero in the final space and positive in every inner space. Suppose an inner argument requires supply of a fixed finite list, and we know this supply only in the final context. Choose representatives of the list and attach them in the final context. On a large set of outer indices these same attachments give actual occurrences in the inner contexts. If the inner argument now supplies a reading on an original value, its conclusion passes to the final extended context by the preceding paragraph. Cut removes the preliminary attachments there.

<!-- page 56 -->

All limiting probes, including the metric limits just constructed, have representatives by actual sequences. In particular, given supply of a probe equal in the lattice to a meet, we may attach the meet construction itself and use its witness. The distinction between the probe class and a representative thus allows us to use witnesses even when a lattice identity holds only in the limit.

## 6. Circuits with prescribed angular sectors

Suppose $x_1,x_2$ are values in a finite ring, of types $I_1,I_2$. We want to use their product as input to another multiplication, now with a type $J$ strictly between $I_1$ and $I_2$. A splice lets us read $x_1x_2$ at high temperature on $J$ and at the floor elsewhere. The next operation requires an actual value of type $J$. Such a value can depend only on variables with sectors contained in $J$, whereas the product can depend on variables from both sides.

The splice of floor taps in (5.3) introduces a fresh witness of type $J$. In the limit of Section 5.5 we will show that it retains all readings of the product on $J$ between fixed tap bounds. Strict separation of the sectors ensures that the choice of witness remains immaterial for these readings even after further multiplications. We can thus compute the increment of a reading on a circuit output by ordinary attachments, taking their increments modulo vanishing errors.

Section 6.6 uses this calculus to propagate a lower bound for the increment of an isolated multiplication along a chain. As a separate application, Section 6.7 constructs small integral representatives of circuit outputs simultaneously in all finite quotients and bounds the increment of the construction.

### 6.1. Agreement on a sector

We use the limit convention of Sections 5.5–5.6 with a fixed vertical $e$. The sectors used to test agreement, take fragments and form terms and circuits are fixed. Points and temperatures are real and fixed unless specified otherwise. Contexts, their extensions and ordinary readings may still involve sequences of sectors. Groups may be sequences of finite abelian groups.

**Definition 6.1 (Ordinary reading).** An ordinary reading here is a reading of Definition 4.3 on a value of the context, with the limit convention of Definition 5.10.

Thus the argument of an ordinary reading is already a function of the assignments. To read the output of a circuit we may first have to construct such a function in an extension. Every circuit and every list of attachments used in a proof has fixed finite length.

At each index we can tap any given value at a sufficiently low temperature. These temperatures may tend to $-\infty$. To compare values by what they supply at *fixed* heights, we need a fixed floor as well.

**Definition 6.2 (Tempered value and congruence).** Call a value *tempered* if it has a supplied tap at some fixed real temperature. As usual, to say that a value is tapped means that the tap is supplied. For tempered values $x,y$ in the same group and of the same type, write

$$
x\equiv_h y \quad\Longleftrightarrow\quad
 T_h(x-y)\ \text{is supplied}.
$$

<!-- page 57 -->

A tempered value has a supplied tap at every sufficiently low real temperature by the order on taps. If $x\equiv_h y$ and $F\le T_h$, then $F(x)$ and $F(y)$ are equivalent. Indeed $F(x-y)$ is supplied, so each reading supplies the other by addition in every extension.

**Definition 6.3 (Agreement and transparency).** Two tempered values $x,y$ in the same group and of the same type *agree* if $x\equiv_h y$ for every real $h$. A value agreeing with zero is called *transparent*.

For instance, constants are transparent.

The product in the opening example and the witness have different types. We want the same test on $J$ alone, asking on the complement only for a tap already supplied by both values.

**Definition 6.4 (Congruence across a sector).** Let $x,y$ be tempered values in the same group, possibly of different types. Take a common ambient sector $I$ containing both types. To test congruence *across $J\subseteq I$*, use the mask of Section 5.4 with temperature function

$$
m_{J,h,a}(n)=
 \begin{cases}
 h & n\in J,\\
 a & n\in I\setminus J .
 \end{cases}
$$

Write $x\equiv_{h,J}y$ if $T[m_{J,h,a}](x-y)$ is supplied for some real $a$. Agreement and transparency across $J$ again refer to all real $h$.

In checking a congruence we may take for $a$ any common floor at which $x,y$ are tapped. Indeed the join of the given mask with the tap at that floor on $x-y$ dominates the desired mask.

Enlarging $I$ leaves the test unchanged. Indeed, on an argument of type $I$, the enlarged mask has the same attachment as its restriction to $I$ by Section 5.1. Thus we can put a finite list of tests on a common ambient sector and use a common low floor. The homomorphism rule for masks then shows that the tests give equivalence relations preserved by sums and homomorphisms. They persist in extensions by the definition of supply.

Three consequences of restriction explain which part of a value these tests detect.

- On values of type $J$, the mask restricts to $T_h$, so $\equiv_{h,J}$ coincides with $\equiv_h$.

- Congruence across $J$ implies congruence across every subsector, by taking the floor at most $h$ and decreasing the mask.

- A tempered value of type $K$ is transparent across $J$ if $K,J$ have disjoint interiors. The mask restricts to the floor on $K$, since endpoints do not affect masks.

### 6.2. Fragments and readings

**Definition 6.5 (Fragment).** A *fragment* of a tempered value $x$ on a subsector $J$ of its type $I$ is a tempered value $y$ of type $J$ agreeing with $x$ across $J$.

Two fragments of the same value in a common extension agree on their whole type $J$. More generally, if $x,x'$ are congruent at $h$ across $J$, their fragments there are congruent at $h$. Sums and homomorphic images of fragments are fragments of the corresponding sums and images.

**Definition 6.6 (Bounded probe).** Call a probe *bounded* if it lies between two taps at real temperatures.

The following lemma makes the passage to a smaller type available inside a computation.

<!-- page 58 -->

**Lemma 6.7 (Fragments).** Let $x$ be tempered of type $I$ and $J\subseteq I$.

(i) One can obtain a fragment on $J$ by attaching a supplied ordinary reading.

(ii) Every tap at a real point supplied on $x$ is supplied on each fragment $y$ on $J$.

(iii) Suppose $x$ is tapped at a real point $a$. Let $F$ be a bounded probe on $J$, and let $\widetilde F$ be its splice with $T_a$ on the rest of $I$. In any extension containing a fragment $y$ on $J$, the readings $\widetilde F(x)$ and $F(y)$ are equivalent in the sense of Section 4.5.

*Proof.* Choose a real scalar floor $c$ at which $x$ is tapped and a partition of $I$ having $J$ as a piece. Attach (5.3) at floor $c$, with a witness $y_K$ of type $K$ for each piece and a residual temperature $b_i\ge c$ tending to infinity along the ultrafilter. By Theorem 5.5 this probe represents $T_c$ at each index, so its reading is supplied even if the floor tap on $x$ is supplied only in the limit.

Each witness is tapped at $c$. To see why $y_J$ works, write

$$
x-y_J=\Bigl(x-\sum_K y_K\Bigr)+\sum_{K\ne J}y_K .
$$

For each fixed $h$, the residual tap at $b_i$ supplies $T_h$ on a large set of indices. Thus the first term is transparent. Each remaining term is transparent across $J$ by its type. This proves (i). Under the uniform law on assignments, $y_J$ is still uniform on the group and independent of $x$. Agreement across $J$ concerns supply in the extended context, where the residual tap relates these values.

For (ii) let $p$ be the point in question. Use a mask equal to $T_p$ on $J$ and a sufficiently low constant floor elsewhere. It is supplied on $x$ by the tap at $p$, and on $x-y$ by agreement across $J$, since $n'\cdot p$ is bounded on the fixed sector $I$. Subtracting and restricting to the type of $y$ gives $T_p(y)$.

For (iii) both values now have the tap at $a$. Take $h$ with $F\le T_h$ on $J$. On $x-y$, the join of $T_a$ with the agreement mask at $h$ across $J$ dominates $\widetilde F$. This argument also covers a nonscalar point $a$. By the additive rule, $\widetilde F(x)$ and $\widetilde F(y)$ give each other in every extension. By Section 5.1 the latter reading has the same attachment as $(\widetilde F|_J)(y)$. Since $\widetilde F|_J$ represents the class of $F$, this reading is equivalent to $F(y)$ by Section 4.5. ∎

### 6.3. Gates and the algebra of terms

The raw product can depend on variables in both input sectors. A subsequent computation needs a value of the output type. Definition 6.5 specifies exactly what must be kept.

**Definition 6.8 (Multiplication gate).** We use the line of $n'=n/(n\cdot e)$ to order sectors, identifying each sector with its closed interval on that line. A *gate* consists of a biadditive map of finite abelian groups

$$
X_1\times X_2\longrightarrow X,\qquad (x_1,x_2)\longmapsto x_1x_2,
$$

two input sectors $I_1,I_2$ and an output sector $J$ strictly between them. Thus, up to exchanging the inputs, every point of $I_1$ lies strictly to the left of $J$ and every point of $I_2$ strictly to its right. We call $x_1x_2$ the *raw product*. On tempered values $x_i$ of the respective input types, an output of the gate is a fragment of this product on $J$, formed in any sector containing the inputs and $J$.

The raw product is tempered. At the lower of two fixed tap temperatures for the inputs we have both taps, so we can compute the product there. Lemma 6.7 therefore supplies the construction of an output in an extension.

<!-- page 59 -->

To use the output again, we need to know how much of a tap on one input can be passed to the output when the other input has only a floor tap. A point has affine temperature as a function of $n'$. Thus any point low enough for both inputs has its temperature on $J$ bounded above by interpolation between them.

**Definition 6.9 (Equilibrium and shares).** For a gate with inputs $I_1,I_2$ and output $J$, consider

$$
n'=\lambda_1 n'_1+\lambda_2 n'_2,\qquad
 n\in J,\quad n_i\in I_i,\qquad
 \lambda_i\ge0,\quad \lambda_1+\lambda_2=1 . \tag{6.1}
$$

We call a solution an *equilibrium* and the $\lambda_i$ its *shares*.

The same affine relation determines how two vectors share the horizontal component of their sum in [23, Sections 15.3 and 17.1]. Here it determines how much of an increase in temperature we can pass through the gate.

By compactness and strict separation each share has a positive minimum. For example, in an affine coordinate $u$ on the line, take $I_1=[0,1]$, $J=[2,3]$, $I_2=[4,5]$. Then $\lambda_2=(u-u_1)/(u_2-u_1)$ has minimum $1/4$, attained at $(u_1,u,u_2)=(1,2,5)$. If we raise the second input by $b\ge0$ above a common floor, the next lemma guarantees at least $b/4$ of this increase on $J$.

**Lemma 6.10 (Propagation of temperature).** Suppose the input values of a gate are tapped at real temperatures $h_1,h_2$. Every output fragment is tapped at temperature

$$
h=\min_{\text{equilibria}}(\lambda_1 h_1+\lambda_2 h_2).
$$

If either input is transparent, the raw product is transparent across $J$.

*Proof.* We can attain the interpolation bound with one point for the whole sector $J$. Relabel the inputs so that $h_1\le h_2$, then orient the line from $I_1$ towards $I_2$. Take an increasing affine coordinate $u=u(n')$ and let $r_i=\max_{I_i}u$. The affine function

$$
f(n')=h_1+\frac{u(n')-r_1}{r_2-r_1}(h_2-h_1)
$$

is nondecreasing, so $f\le h_i$ on each $I_i$. At each point of $J$ its value is the weighted average for an equilibrium using $r_1,r_2$, hence $f\ge h$ on all of $J$.

By Section 5.4 there is a point $p$ with temperature $f(n')$. The two upper bounds let us tap both inputs at $p$, so we can compute and tap the raw product there. Lemma 6.7 transfers this tap to the output, where the lower bound gives $T_h$. If one input is transparent, its temperature can be taken arbitrarily large with the other fixed. The minimum share bound makes $h$ arbitrarily large. The tap at $p$ on the raw product then supplies the mask at $h$ on $J$ with a sufficiently low floor elsewhere. ∎

**Terms and their evaluation.**

**Definition 6.11 (Terms and circuits).** A *term* over a context has a group and a sector. Its leaves are tempered values of the specified types. From terms of a common sector we may form another by applying any homomorphism on the product of their groups. We may enlarge the sector of a term, and we may apply gates with the indicated types. A *circuit* is a finite computation by these rules, with any number of outputs and with reuse of intermediate results allowed. Its nodes are the inputs and the results of the individual operations.

<!-- page 60 -->

The choice of a fragment may require an extension of the context. We distinguish the values obtained in an extension from the procedure used to obtain them.

**Definition 6.12 (Realization and evaluation).** A *realization* of a term in an extension assigns actual tempered values of the prescribed types throughout the expression. It uses the given leaves, performs the homomorphisms, keeps the value unchanged on enlarging the sector, and takes fragments at gates. An *evaluation* obtains realizations by a sequence of supplied ordinary attachments.

A realization persists in further extensions.

**Definition 6.13 (Standard evaluation).** For a finite list of terms choose a common real floor for the leaves. At each gate form the raw product and take its fragment by the construction of Lemma 6.7 at this same floor.

At that floor the available taps allow all the ordinary computations, including the raw products, and Lemma 6.7 preserves the floor tap at each fragmentation. Thus the procedure works through the entire list and adds only taps. If the residual tap at gate $g$ has temperature $b_g$, group $X_g$ and ambient sector $B_g$, the change in cone value is exactly

$$
\sum_g (\log|X_g|)\,\omega(B_g)b_g
$$

in the ordered space, with the products evaluated at each index. This is the sum of the seed values, so the evaluation has zero increment. An arbitrary realization in an extension gives no such guarantee.

**Independence of realizations.** For two pairs of inputs $x_i,x'_i$ agreeing for $i=1,2$, expand the difference of their raw products as

$$
(x_1-x'_1)x_2+x'_1(x_2-x'_2).
$$

Each summand is transparent across $J$ by Lemma 6.10. Thus the two raw products agree across $J$, so their output fragments agree. Homomorphisms preserve agreement, and enlarging a type leaves the attachment of each difference tap unchanged. Induction now shows that any two realizations of a term in a common context agree.

**Definition 6.14 (Supply of a term reading).** A *term reading* $F(u)$ uses a bounded probe $F$ of the group and sector of the term $u$. We say it is supplied if in every extension with a realization of $u$ the ordinary reading on the realized value is supplied.

This property persists in extensions.

**Lemma 6.15 (Evaluation rule).** To prove supply of a term reading it suffices to prove supply on one realization already present or on one obtained by an evaluation.

*Proof.* Choose $h$ with $F\le T_h$. In a common context two realizations $x,y$ satisfy $x\equiv_h y$, so $F(x)$ and $F(y)$ are equivalent by addition. This proves the assertion when the chosen realization is already present.

Now suppose the chosen realization $x$ was obtained by evaluation. Start in any extension containing an arbitrary realization $y$ and repeat the proposed evaluation with fresh variables. Every step is still supplied, since its context extends the corresponding one in the evaluation. Persistence gives supply of $F(x)$ there, hence of $F(y)$. The value $y$ was present before the repetition, so cut removes all the repeated steps. This proves supply on the arbitrary realization. ∎

**Algebra and continuity.**

<!-- page 61 -->

**Definition 6.16 (Congruence and agreement of terms).** Define $u\equiv_h v$ for two terms of like type and group by supply of $T_h(u-v)$, and agreement by requiring this for every real $h$. For a fixed context, sector and group, the *term group* is the quotient of these terms by agreement, with addition induced by addition of terms.

The evaluation rule allows us to check these relations on a joint evaluation. They are equivalence relations, and a realization agrees with the term it realizes in the extended context. Agreement is preserved by all the operations, by the proof of independence above. In particular addition descends, and the abelian group laws hold since we can check them on a joint evaluation. We may encode intermediate finite groups using standard finite alphabets to work with a set of expressions.

Homomorphic identities hold on term groups. For gates, reuse the same input realizations in all occurrences. The raw products satisfy biadditivity, and taking fragments in a common output sector preserves their additive relations. This proves biadditivity of the gates on term groups. Moreover, homomorphisms on the groups of a circuit that intertwine its operations take a realization to a realization of the image circuit. At each gate this follows because a homomorphic image of a fragment is a fragment of the image product. In particular one can compute a gate in coordinates by sums of gates with the same input and output sectors. When expanding an iterated product we keep its parentheses and its intermediate sectors fixed, since each gate takes its own fragment.

For the additive group of a finite ring the corresponding scalar operations give a module, and multiplication gates over a commutative ring are bilinear. Computations by such gates, addition and scalars commute with reduction to a quotient ring, reducing the scalars as well. For varying rings the scalars can be sequences, fixed independently of the assignments.

Congruence at $h$ is congruence modulo the subgroup of terms tapped at $h$. On any joint realization of congruent terms, their ordinary readings by a bounded probe $F\le T_h$ are equivalent by the additive rule. Lemma 6.10 applies also to terms. In particular, if the first argument changes by a term tapped at $h_1$ while the second is tapped at $h_2$, the output changes by a term tapped at the stated minimum. For a common floor $a$, changing one input by a difference tapped at $a+b$, $b\ge0$, therefore transmits at least the excess $\lambda b$, where $\lambda$ is the minimum share of this input. When both arguments change, change them in turn and take the lesser bound. Along a path, the corresponding fractions multiply.

**Definition 6.17 (Path factor).** For a path through the circuit multiply, over the gates traversed, the minimum share of the input used at that gate. Call this product the *path factor*, taking the empty product to be one.

Let $\sigma>0$ bound all path factors from below. Such a bound exists since the circuit is fixed and the minimum shares are positive. For two sets of inputs tapped at $a$, congruence of corresponding inputs at $a+b$, $b\ge0$, gives congruence of the outputs at $a+\sigma b$. Indeed homomorphisms and sector enlargements preserve a common bound, and at each gate the preceding estimate takes the minimum over the two incoming branches. Thus an arbitrarily high prescribed output precision can be obtained with finite input precision.

### 6.4. Increments for term readings

The evaluation rule concerns supply in every extension. We now want the increment in one given context, including when a reading has positive increment there. We can evaluate all the terms first.

<!-- page 62 -->

**Definition 6.18 (Joint increment for term readings).** Let $\mathcal L$ be a finite list of term readings in a context $\mathcal C$. It may also include ordinary readings on values of $\mathcal C$, for which no boundedness of the probes is required. Take a joint evaluation, for instance a standard evaluation, giving a context $\widehat{\mathcal C}$. Replace each term argument by the resulting realization to obtain a list $\widehat{\mathcal L}$ of ordinary readings. Attach this list in $\widehat{\mathcal C}$ and set

$$
c_{\mathcal C}(\mathcal L)
                   =c_{\widehat{\mathcal C}}(\widehat{\mathcal L}) .
$$

The evaluation itself has zero increment. Thus the right side is the full change in cone value less the seed values of all ordinary attachments, including those of the evaluation.

**Proposition 6.19 (Attachment rule).** Attaching the list supplies it. Its joint increment is nonnegative, independent of all choices, and zero if the list was supplied.

More generally, attach the readings in any order, realizing each term when needed. Use a realization already present in the current context or obtain one by evaluation. We may insert supplied ordinary readings at any stage. The sum of all successive ordinary increments still equals $c_{\mathcal C}(\mathcal L)$.

*Proof.* Each procedure supplies the list. Indeed, an occurrence supplies the ordinary reading and Lemma 6.15 gives supply on the term. Each ordinary increment is nonnegative, and if the list was already supplied, all its readings are supplied on the realizations used. Then every step is free.

Write $c(P)$ for the sum of the increments in any such procedure $P$. Compare $P$ with a procedure $Q$ from Definition 6.18, giving their fresh variables disjoint names. Run $P$ followed by $Q$, keeping the functions and attachments of $Q$ fixed. Every supply used by $Q$ persists, and $P$ has already supplied the list, so each step of $Q$ is free. The same holds in reverse order. The two orders give the same expanded context and subtract the same seed values. Hence

$$
c(P)=c(PQ)=c(QP)=c(Q).\qedhere
$$

∎

**Definition 6.20 (Value with readings).** For a context with a list as in Definition 6.18, the *value with readings* is the cone value of the original context plus the joint increment of the list.

One can compute increments in any order, using the full resulting context after each attachment. For lists on separate factors of a product the values add, since we may use independent procedures.

The cut and comparison rules of Sections 4.3 and 4.5 extend to these lists. Indeed, attaching supplied readings consists of supplied ordinary steps. Suppose that after these steps a reading on a term of the original context is supplied. Start in any extension already containing a realization of that term and repeat the steps with fresh names. The resulting context supplies the ordinary reading on this realization. Since the realization was present before the repetition, ordinary cut removes the repeated steps. This proves supply on the term in the original context.

If attaching one list supplies a second, the same procedure works over every extension. Consequently supply of the first implies supply of the second by cut, and every procedure attaching the first supplies the second. Comparing the two orders shows that the second increment is at most the first. Mutual implication allows the lists to be interchanged, also conditionally on a common list attached first. The defect bound and the bound on the change in increment on replacing a probe apply after evaluating the arguments. In a term reading we may use any representative of a term modulo agreement, since its probe is bounded. All these substitutions concern readings over the given context. They give no substitution rule for a new computation depending on the witnesses of a discarded attachment.

<!-- page 63 -->

**Lemma 6.21 (Perturbation of reading increments).** Suppose a construction adds fresh variables and factors to a context. Over any extension use fresh names, the same factors as functions of the original and fresh variables, and the same subtraction from the change in value. Suppose the net increment always lies in a common interval of width $\delta$. The joint increment of any list of readings over the original context changes by at most $\delta$ upon making the construction. The assertion holds also starting in any extension for a list over that extension.

*Proof.* Fix a procedure for attaching the list and perform it and the construction in the two orders. The final contexts and total subtractions coincide. The difference of the joint increments is thus the difference, in reverse order, of two net increments in the given interval. ∎

**Example 6.22.** Consider gates with actual inputs tapped at a common floor $a$ and with common output group and sector $J$. A sum of their realized outputs is a fragment on $J$ of the sum of their raw products. For a bounded probe $F$ on $J$, we may therefore read $F$ on the sum of the outputs by reading its splice with the floor elsewhere on the sum of the raw products in a common ambient sector. This follows from Lemma 6.7 and the evaluation rule in either direction. For a tap at $h$ the latter reading is a mask. If all data are fixed, the splice for this mask can itself use a fixed sufficiently high tap in Section 5.3. Its increment can then be computed before passing to the limit, with the same result in the limit space.

### 6.5. Moving points and changing taps

We record how to use convexity when the arguments of the readings are terms. An evaluation introduces many new points, but these can be held fixed during a convexity comparison.

**Proposition 6.23 (Changes of variables and convexity).** For a context with a list of readings the following rules hold.

(i) Triangular reindexing, applied also to the values and to the leaves of terms, preserves the value, increments and supplies.

(ii) Common translation by a real vector, including translation of the probes, preserves increments and supplies. The value with readings changes by the translation law of Section 3.4 for the base context alone.

(iii) The value with readings is jointly convex in the positions of the base legs and the translation vectors of the individual probes. Here we fix all other data, including the body entries, the functions giving ordinary values and leaves, and the term expressions. We require valid data at each configuration in the comparison, including temperedness of the leaves.

*Proof.* Reindexing and translation preserve ordinary supplies by Section 4.3. For the fixed sectors of a circuit they also preserve temperedness and transport realizations. Indeed the temperature of a fixed translation vector is bounded on each of these sectors. For example, if a translation vector $v$ has temperature at least $-M$ on the ambient sector, take a common floor $c$ for two agreeing values. Translating their congruence mask at height $h+M$ with floor $c$ gives a mask dominating the test at height $h$ with floor $c-M$. This works for every real $h$. The reverse translation gives the converse. Bounded probes on these sectors stay bounded. Both operations transfer to extensions and are invertible, so they preserve term supplies. Performing the transported attachment procedures gives the assertions on values and increments in (i) and (ii).

<!-- page 64 -->

For a convexity inequality choose one real floor low enough for all leaves at the finitely many configurations in the inequality. Make identical standard evaluations using this floor, the same partitions and the same high taps. The functions of the variables obtained in these evaluations are independent of the moving points. The evaluation seed values are fixed and the final reading seed values are affine in the individual translations. Convexity of the value of the whole expanded context, by Section 3.4, now proves (iii). ∎

Adding a tap to the base context can only increase the value with readings, since it can be counted as another reading. A supplied tap leaves the value unchanged. Thus two finite sets of base taps can be interchanged when the contexts are valid both ways and each set supplies the other in the presence of the common data. In fact the joint context is reached from either one by supplied steps. Persistence and cut show first that ordinary supplies coincide, hence that temperedness coincides, and then that term supplies coincide. This covers reversible computations on taps at a point.

For instance take a fresh variable $y$ of type $I$ whose alphabet is a finite abelian group, with just a tap at $a$. If a value $x$ in the old context has this type and group and is tapped there, substitute $y+x$ for $y$ by triangular reindexing. This is a bijection of the block of sector $I$ even if $x$ uses other variables of that block (Section 3.6). The base tap on $y+x$ can be restored to the tap on $y$ by using $x$. We have effected the substitution in the readings alone. The same argument works for triangular permutations controlled reversibly by taps.

### 6.6. Decoupling and propagation of deficits

The next inequality extends the decoupling argument of Section 4.4 from sums to circuits. It allows us to estimate the increment of a reading from below by retaining only some independent inputs.

**Lemma 6.24 (Decoupling).** Let $x,y$ be lists of terms from two separate contexts, respectively. On their product take a circuit with inputs $x,y$ and a list of term readings on its outputs. Their joint increment is at least the increment in the first context with $y$ replaced by zero.

*Proof.* Translate the second context vertically by a real parameter $t$, leaving the output probes fixed. The increment $c(t)$ is convex in $t$ by Proposition 6.23, since the base value of the product is affine. At $t=0$ choose $a$ low enough that each list is tapped there in its own context. For $t\ge0$ this floor persists and the translated $y$ inputs are tapped at $a+t$ by Proposition 6.23. They are therefore congruent to zero at $a+t$. With $\sigma>0$ a lower bound for the path factors, the outputs are congruent to those with $y=0$ at $a+\sigma t$ by Section 6.3. For sufficiently large $t$ this temperature bounds every output probe from above. We may then replace the list by the readings with $y=0$ without changing the increment. These readings use only the first context, so product additivity gives the asserted lower bound as the constant value of $c(t)$ for large $t$. For such $t>0$ we have

$$
2c(t)\le c(0)+c(2t)=c(0)+c(t),
$$

which gives the result in the ordered space of Section 5.5. ∎

To transmit a lower bound along a chain, we compare the actual second input of a gate with a reference input. Recall that for $F\ge T_a$ and $u$ tapped at $a$ the deficit of $F(u)$ is its capacity $\lvert F\rvert_a=\ell(F)-\ell(T_a)$ minus its increment. Suppose reading the output with an independent reference input gives an increment of nearly its full capacity. To transfer this bound we also read the difference of the inputs. If that reading supplies the difference of the outputs, we may exchange the two output readings without changing the joint increment. The possible loss in the transfer is then controlled by the deficit of the actual input. Section 14.2 will use this comparison by differences to exchange both inputs at once.

<!-- page 65 -->

**Lemma 6.25 (Propagation of a deficit bound).** Let $\Gamma$ be a gate and $a$ a common real floor. Let $F_y,F_z$ be bounded probes above the floor on the second input and output, respectively. Suppose that in every context, for all input terms $x,y$ tapped at $a$,

$$
\text{supplying }F_y(y)\quad\Longrightarrow\quad
 \text{supplying }F_z(\Gamma(x,y)).
$$

Take such $x,y$ from separate contexts in product and put $z=\Gamma(x,y)$. Write $d_y$ for the deficit of $F_y(y)$ in its own context, and $d_z$ for that of $F_z(z)$ in the product. In a third independent context take a term $w$ of the same group and type as $y$, tapped at $a$, and let $\delta$ be the deficit of $F_z(\Gamma(x,w))$ in the product of the first and third contexts. Then

$$
d_z\le d_y+\delta .
$$

In particular $w$ may be a fresh variable with just its floor tap.

*Proof.* In the product of all three contexts attach, in order,

$$
F_z(\Gamma(x,y)),\qquad F_y(y-w).
$$

Writing $C_y,C_z$ for the capacities, the increment is at most $C_z-d_z+C_y$ by product additivity and the defect bound. In the presence of the second reading, propagation gives $F_z$ on $\Gamma(x,y-w)$, the difference of the two gate outputs. The floor hypothesis holds for the difference input. Taking $F_y(y-w)$ first, we can therefore exchange $F_z(\Gamma(x,y))$ for $F_z(\Gamma(x,w))$ by additivity without changing the joint increment.

Read this replacement first. Its increment is $C_z-\delta$ and it can be attached using just the first and third contexts. In the resulting product, decoupling the difference reading to retain $y$ gives a lower bound $C_y-d_y$ for its increment. Thus

$$
C_z-\delta+C_y-d_y\le C_z-d_z+C_y ,
$$

as claimed. ∎

The proof applies unchanged to a circuit additive in the compared input, with the other inputs collected in the first context, provided the floor and the stated propagation rule hold. In a chain where each output becomes the next second input, use the same probe on that output and input. If the first input at each step comes from a fresh factor, iteration gives

$$
d_{\mathrm{final}}\le d_{\mathrm{initial}}+\sum_j\delta_j .
$$

To bound a comparison deficit from above one may enlarge its probe, since the increment increases by at most the increase of length. For parallel chains one may start with correlated initial inputs and use the deficit of the whole list.

**Definition 6.26 (Conditional deficit).** Given a list $\mathcal L$ and a further reading with specified floors as in Definition 4.20, the *conditional deficit* of the reading given $\mathcal L$ is its deficit computed after attaching $\mathcal L$.

<!-- page 66 -->

The increment in this definition is the difference of two joint increments by Proposition 6.19, so it is independent of how we attach $\mathcal L$.

To advance one chain from $y$ to $z$, let $\mathcal L$ be the list of readings on the other chains. Write $d$ for deficit and use a vertical bar for conditioning. Then

$$
\begin{aligned}
 d(\mathcal L,F_y(y))&=d(\mathcal L)+d(F_y(y)\mid\mathcal L),\\
 d(\mathcal L,F_z(z))&=d(\mathcal L)+d(F_z(z)\mid\mathcal L),
 \end{aligned}
$$

by addition of capacities and successive increments. Attach $\mathcal L$ before adjoining the fresh factor for the new first input. In this extended context Lemma 6.25 gives

$$
d(F_z(z)\mid\mathcal L)
    \le d(F_y(y)\mid\mathcal L)+\delta_j .
$$

The comparison uses only the fresh first input and the independent reference input, so its deficit $\delta_j$ is unchanged. This explains why correlations among the old inputs incur no additional loss.

### 6.7. Integral shadows of circuit outputs

Even for small integer inputs, the fragment at a gate could range over the entire quotient ring. Its entropy could then grow with the size of the quotient. Moreover, a representative chosen by lifting the fragment in one quotient need not give the desired reading in another. We seek one small integral value for each output that gives the required congruence in every quotient.

OpenAI [23, Sections 15.1–15.2] split an integer signal exactly into summands assigned to sectors, using a fresh label in a large box and controlling the overlap of the angular regions. Here we take a fragment modulo an auxiliary integer and lift it to a centered box. We bound the increment for recording the resulting carry by its entropy.

**Definition 6.27 (Literal values and size bounds).** Fix a ring $\mathcal O$ free of finite rank $d$ over $\mathbb Z$ and a basis. A *literal* value is an $\mathcal O$-valued function of the assignments. A log size bound $G\ge0$ means that the absolute values of all its coordinates are at most $\exp G$ for all assignments. We use the same convention for ring elements and entrywise for tuples and matrices.

Literal values have finite ranges at each index, so we can tap them. Choose $C\ge0$ depending on the based ring so that multiplication adds at most $C$ to the sum of the two log size bounds. Such a $C$ is obtained from the sums of absolute values of the structure constants for each output coordinate.

**Definition 6.28 (Integral circuit and syntactic size).** An *integral circuit* starts from literal values of specified types, one ring element per node, and uses scalar multiplications, sums, multiplication gates and sector enlargements. Reducing the inputs and scalars in a finite quotient of $\mathcal O$ gives a circuit of terms whenever the reduced inputs are tempered. A common real floor tap on the literal inputs ensures this in every quotient. Assign to each gate $g$ a fixed real slack $L_g\ge2$. We bound the log sizes of integral representatives recursively. Call the bound for a node its *syntactic size*. Use the given log sizes at the leaves. For multiplication by a scalar add its log size and $C$. For a sum of $r\ge1$ terms use the maximum of their sizes plus $\log r$. At a gate $g$ add the input sizes and $C+2L_g$. Sector enlargement leaves the size unchanged. Scalars and their size bounds may vary with the index.

<!-- page 67 -->

**Definition 6.29 (Shadow of a circuit output).** At precision $h$ a shadow of an output is a literal value of the output type whose reduction in every finite quotient, viewed as a tempered leaf, is congruent at $h$ to the output term in that quotient. This includes sequences of quotients.

The estimate for this simultaneous choice uses the path factors of Definition 6.17 to allow for loss of precision in later multiplications, and the angular mass $\omega(I)$ of Definition 5.6 to bound the increment of each new tap.

**Lemma 6.30 (Shadows).** Let an integral circuit have all sectors in $I$, with literal inputs of fixed log size bounds tapped at a common real temperature $a$. Let $\sigma>0$ be a lower bound for the path factors, including the empty path, and let $h\ge a$ be real. There is a sequence of ordinary attachments giving literal values, called *shadows*, for all the outputs, with their respective types, tapped at $a$ and of log sizes bounded by their syntactic sizes. For every finite quotient of $\mathcal O$ the reductions of these same shadows are congruent at $h$ to the output terms in that quotient. This holds also for sequences of finite quotients in the sense of Section 5.5. The sum of the successive reading increments is nonnegative and, also when the construction starts in any extension, is at most

$$
C_1\,\omega(I)d\,\frac{h-a}{\sigma}
 \sum_g L_g\exp(-L_g) \tag{6.2}
$$

with an absolute constant $C_1$.

At a gate we retain the desired sector by two cuts, one at each end. This accounts for the two allowances $L_g$ in the log size. For each cut an allowance $L_g$ makes the probability of a carry at most $\exp(-L_g)$ in each coordinate. The cut must also permit the nonlinear operation of centered lifting. For this we will use a single tap whose temperature has arbitrarily large slope across the cut.

**Lemma 6.31 (One angular cut).** Fix an integer $k\ge1$ and a real $G\ge0$. Let $x$ be a $\mathbb Z^k$-valued function of log size at most $G$, of type $B\subseteq I$, tapped at $a$. Split $B$ into two sectors $J,K$. For fixed real $H\ge a$ and $L\ge2$ one can obtain a $\mathbb Z^k$-valued $y$ of type $J$, tapped at $a$ and of log size at most $G+L$, such that

$$
\phi(x)\equiv_{H,J}\phi(y)
$$

for every homomorphism $\phi$ from $\mathbb Z^k$ to a finite abelian group, allowing both the map and the target to vary with the index. The sum of the successive reading increments is at most $2\omega(I) k(H-a)L\exp(-L)$, also in every extension.

*Proof.* Choose an odd integer $M$ between $\exp(G+L)$ and $2\exp(G+L)$, fixed throughout the limit. Write bars for reduction modulo $M$ and use coordinatewise centered lifts with entries of absolute value at most $(M-1)/2$. In particular $x$ is the centered lift of $\bar x$.

**A point for lifting residues.** We take $y$ to be the centered lift of a fragment $\bar y$ of $\bar x$ on $J$. Agreement across $J$ gives masks on $\bar x-\bar y$, but centered lifting is nonlinear. To lift this difference we arrange a single tap at a point of temperature at least $H$ throughout $J$. Its temperature must fall rapidly on the other side of the cut, where we have only the floor.

On the line of $n'$ choose the signed distance $u$ from the cut, positive on the interior of $J$. Choose $s>0$ tending to infinity along the ultrafilter, and at each index take the point $P$ with temperature $n'\cdot P=H+s u$. Then choose $b\ge a$ tending to infinity and dominating $H+s u$ throughout $B$ at each index. Apply the construction of Lemma 6.7 on $B$ to $\bar x$ using this $b$. It gives fresh variables $\bar y,\bar z$ in $(\mathbb Z/M\mathbb Z)^k$ of types $J,K$, tapped at $a$, and a tap at $b$ on $\bar x-\bar y-\bar z$. This attachment is free. The centered lift $y$ of $\bar y$ has the required type, tap and size.

<!-- page 68 -->

On $K$ the temperature at $P$ exceeds the floor only in $-(H-a)/s<u\le0$, as shown in Figure 6.1. If $\vartheta$ is the signed angle from $e$, then $u$ is $\tan\vartheta$ up to sign and translation. Hence $d\omega=\tfrac12\cos^3\vartheta\,|du|\le\tfrac12|du|$. The defect on the residue group with sector $K$ satisfies

$$
D(T_P\mid T_a)
   = k\log M \int_K (H+s u-a)_+\,d\omega
   \le k\log M\,\frac{(H-a)^2}{4s}.
$$

Since $\bar z$ is tapped at $a$, this bounds the increment of $T_P(\bar z)$ in every extension. The bound tends to zero with $k,M$ fixed. Thus the tap is supplied in the limit. The choice of $b$ gives the same tap on the residual at each index. Both values are now available at $P$, so we can compute their sum $\bar x-\bar y$ there.

![Figure 6.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-6.1.png)

**Figure 6.1.** Temperature as a function of direction near the cut, for $H>a$. As the point $P$ varies with $s$, its graph pivots about $(0,H)$. It stays above $H$ on the interior of $J$. Only the shaded region contributes to the defect on $K$, with weight $d\omega$ in the horizontal direction.

**The carry.** Let $v$ denote the centered lift of the residue $\bar x-\bar y$ and put

$$
x-y=v+c .
$$

The centered lift $v$ is an ordinary function of the residue, so we can compute it at $P$. At $a$ we have both $x$ and $y$, hence also $v$ and $c$.

We attach a tap on $c$ at $H$. To bound its increment, fix an old assignment. Each $y_j$ is uniform on the $M$ consecutive centered integers. Indeed the entropy bound uses the uniform law on assignments, and the new body factors leave all choices of the fresh variables available. Exactly $\lvert x_j\rvert$ choices take $x_j-y_j$ out of that interval. Thus

$$
c_j\in\{-M,0,M\},\qquad
 p_j:=\Pr(c_j\ne0)\le \frac{\exp G}{M}\le \exp(-L).
$$

The bound persists after averaging over the old assignments, also when we start in an extension. As in (3.5), record the event $c_j\ne0$ and then the value on the event, here one of two signs. This gives

$$
\operatorname{Ent}(c_j)
 \le p_j\bigl(1+\log(1/p_j)+\log 2\bigr)
 \le (1+L+\log 2)e^{-L}\le 2Le^{-L},
$$

with the first bound interpreted as zero at $p_j=0$. The middle inequality uses monotonicity in $p_j$. By subadditivity and the entropy tap bound of Section 3.5 with the supplied floor tap, the increment is at most

$$
(H-a)\omega(B)\operatorname{Ent}(c)
       \le 2\omega(I)k(H-a)Le^{-L}.
$$

<!-- page 69 -->

**Simultaneous reduction.** The target homomorphism $\phi$ need not factor through reduction modulo $M$. We now have integral values, so we can compute $\phi(v)$ at the two points $P,a$. Indeed, attach the supplied tap of $v$, compute $\phi(v)$ by an integral map at that point and apply cut as in Proposition 5.11. The join of these taps dominates the mask of height $H$ across $J$ with floor $a$ elsewhere. The tap at $H$ on $\phi(c)$ also dominates this mask. Adding gives the required mask on $\phi(x)-\phi(y)$. No attachment in the construction depends on $\phi$. The mask comparisons here hold pointwise, so no bound on the size of the target is needed. The limiting defect estimate at $P$ was made on the fixed group of residues modulo $M$. ∎

The order of choices also permits an index-dependent size bound $G_i$, for instance when a scalar in the circuit varies. Choose $M_i$ from $G_i,L$ first, then $s_i\to\infty$ with $(\log M_i)/s_i\to0$, then the residual temperature $b_i$. The displayed defect still tends to zero, and the carry probability bound $e^{-L}$ is independent of $G_i$.

*Proof of Lemma 6.30.* When $d=0$ all values are zero and no attachments are needed. Assume $d\ge1$. An error introduced by a cut at temperature $H$ retains at least the fraction $\sigma$ of its excess $H-a$ along any remaining path, by Section 6.3. Accordingly set

$$
H=a+(h-a)/\sigma.
$$

Compute the scalar operations and sums literally at the floor. At each gate $g$ take the literal product, tapped at $a$, of type $I$. Apply Lemma 6.31 with $k=d$ and $L=L_g$ to remove the two complementary intervals successively, retaining the output sector. Congruence across the first retained interval persists on the final one, so the two congruences combine at level $H$. These steps use at most $2L_g$ additional log size and preserve the floor tap. Retain a single result at a reused gate. Summing the two increment estimates per gate gives (6.2) with $C_1=4$, uniformly over extensions.

In any sequence of finite quotients, possibly constant, take $\phi$ in Lemma 6.31 to be additive reduction at each index. The reduced literal output at a gate is congruent across its sector at $H$ to the raw product of the reduced inputs. Every realized output on these inputs is a fragment of that product. The common output type thus gives ordinary congruence at $H$, which passes to the gate term by the evaluation rule.

It remains to compare the reduced literal inputs themselves with the terms at the preceding nodes. For a node $w$ let $\rho_w$ be the minimum of the factors of paths ending there, including the empty path. We claim congruence to the original circuit term at $a+\rho_w(H-a)$. At the leaves reduction is exact. Homomorphisms and enlargement of sector preserve the common bound. At a gate with input nodes $w_1,w_2$ and minimum shares $m_1,m_2$,

$$
\rho_w=\min\{1,m_1\rho_{w_1},m_2\rho_{w_2}\}.
$$

The first entry accounts for the new cuts at precision $H$. The other two account for changing the inputs in turn, keeping the other tapped at $a$ and applying Lemma 6.10. This proves the claim by induction. At an output $\rho_w\ge\sigma$, so the congruence reaches $h$. ∎

<!-- page 70 -->

**Recovery in other quotients.** In the extension carrying the shadows, a tap at $h'\in[a,h]$ on an output in one quotient gives the same tap on its reduced shadow. If reduction is injective on the shadow's range we recover the literal shadow at that point, hence the tap on the output in every quotient. In particular, for a shadow of log size $G$, reduction modulo any integer $m>2e^G$ distinguishes its coordinates. Moreover the shadow has at most $(2\lfloor e^G\rfloor+1)^d$ possible values, so the entropy bound for further taps of the shadow is independent of the quotient sizes. Attaching the shadows may have positive increment. Fix the choices in the cuts. Their new factors are functions of the original and fresh variables, and the seed subtractions are fixed by the residual tap temperatures, sectors and residue groups. Since (6.2) holds in every extension, Lemma 6.21 gives the same bound for the change in increment of readings over the original context.

**Which readings to use.** For the deficit estimate of Section 6.6 we need probes of known capacity whose readings pass through multiplication gates. For a fresh variable of sector $I$ in a ring of size $q$ tapped only at $0$, a tap at $1$ has increment $\omega(I)\log q$. For rings obtained by reduction in a valued field, Section 7 asks what the increment is if we send powers of a rescaled lift to the second point instead.

<!-- page 71 -->

## Part II. From powers to windows

## 7. The Bose law for powers in a valued field

Let $x$ be integral in a valued field and tapped at $A$. How much does it cost to send $((ux)^i)_{i\ge0}$ to $B$, with $s=\operatorname{val}(u)>0$? We can share the index $i$ between the two points with coefficient $u^i$, then use the tap at $A$ to supply the factor $x^i$. For $d=\|B-A\|>0$ this gives the bound

$$
d\log\sum_{i\ge0}e^{-is/d}.
$$

For a fresh variable ranging over increasingly precise finite rings with growing residue fields, we will show that the capacities summed over all directions tend to this bound.

There are two obstacles. First we must lift the ring variable to the valued field. The lifts need not respect addition, so we correct the powers to obtain a probe with the required shear symmetry. Second, we must determine the capacity on each sector from the sum over all directions. Moving $B$ higher across a sector can only increase the capacity there. We show that this order condition, together with angular additivity and the sums for all displacements $B-A$, determines the capacity. The formula in Theorem 7.12 integrates $(\xi\cdot(B-A)-s)_+$ over vectors $\xi$, called *momenta*, in the sector.

### 7.1. Sending powers

Use a tensor functional on a valued field as in Section 1.1, and write $\mathcal O$ for its valuation ring. We assume that scalars with the specified valuations are available.

**Definition 7.1 (Sending powers at a given score).** In a sum over assignments let $x$ take values in $\mathcal O$. To *send powers* of $x$ to $B$ at *score* $s>0$ means to include in each summand the one-leg factor

$$
\big((ux)^i\big)_{i\ge 0}\quad\text{at }B,
  \qquad \operatorname{val}(u)=s,
$$

where $u$ is independent of the assignment.

The decay condition of Section 3.1 holds with exponent $s$. Changing $u$ to another scalar of the same valuation scales the entries by units, an invertible integral operation at $B$.

Projection onto $i=0$ removes this factor. The linear map $(c_i)_i\mapsto(c_{i+j})_{i,j}$ makes two copies of the sequence of powers. A finite target rectangle requires the source only up to the largest sum of its indices. We can therefore keep a copy while using another in a calculation. Multiplying entry $i$ by $c^i$ for a nonzero integral scalar $c$ gives powers of $cx$ at score $s$, or equivalently powers of $x$ at score $s+\operatorname{val}(c)$. For powers of $x_1,\ldots,x_m$ at $B$ with respective multipliers $u_j$ of scores $s_j$, selecting the entries with all indices equal gives powers of the product at score $\sum_j s_j$, since

$$
\prod_j (u_jx_j)^i=\left(\prod_j u_j\right)^i
                              \left(\prod_j x_j\right)^i.
$$

We first compute the bound from sharing $i$ and estimate the loss from keeping finitely many powers.

<!-- page 72 -->

**Definition 7.2 (Bound for sending powers).** For distance $d\ge0$ and score $s>0$, put

$$
b_d(s)=-d\log(1-e^{-s/d})\quad(d>0),\qquad b_0(s)=0.
$$

**Lemma 7.3 (Increase in value and recovery of powers).** For ordinary values take a nonzero sum with an explicit tap of $x$ at $A$. For cone values take a context supplying this tap. Put $d=\|B-A\|$. Sending powers of $x$ to $B$ at score $s$ increases the value by an amount in $[0,b_d(s)]$. Truncating the sequence to $0\le i<k$, where $k$ is a positive integer, loses at most $b_d(ks)$ in value. If the full sequence is present and $x$ takes values in a set of $q$ elements with pairwise distinct residues in the residue field, adding a tap of $x$ at $B$ increases the value by at most $(q-1)s$.

*Proof.* Consider the diagonal array with indices at $B,A$ and entries $\mathbf 1_{i=j}u^i$. By the direct sum rule its ordinary value for $d>0$ is

$$
d\log\sum_{i\ge0}e^{-is/d}=b_d(s),
$$

using increasing finite truncations. At $d=0$ the largest coefficient value is zero. Tensor with this array and contract at $A$ against $x^j$, using the tap there. On finite truncations these are integral maps. This proves the upper bound, and projection onto index zero gives the lower bound. To obtain all powers from the first $k$, send powers of $x^k$ at score $ks$ using multiplier $u^k$. For $i=kl+j$ with $0\le j<k$, the two sequences give $(u^kx^k)^l(ux)^j=(ux)^i$.

To recover a tap at $B$ we must undo the decay on the first $q$ powers. Make a copy and multiply entry $i$ of the copy by $u^{q-1-i}$ for $0\le i<q$. The resulting vector is $u^{q-1}$ times $(x^i)_{0\le i<q}$. The Vandermonde determinant of the $q$ possible values is a unit, so an integral map produces the tap times $u^{q-1}$. Removing that scalar increases the value by $(q-1)s$. All computations leave any other factors in the summands unchanged. A supplied tap can be inserted for free with or without the new factors by Section 4.3. ∎

### 7.2. A query on a finite ring

For $N>0$ let $\mathfrak a_N=\{z\in\mathcal O: \operatorname{val}(z)\ge N\}$ and take a finite subring $R$ of $\mathcal O/\mathfrak a_N$ containing $1$. Choose integral lifts $\widetilde x$ of the elements $x\in R$. To obtain a probe on $R$ we must implement the shear $(x,y)\mapsto(x,x+y)$ of Section 4.1. The difficulty is that $\widetilde x+\widetilde y$ can differ from the chosen lift of $x+y$.

Fix $\eta$ of valuation $N$. Two lifts of one element differ by $\eta t$ with $t\in\mathcal O$. If we use the formal expression $\widetilde x+\eta z$, the change of lift amounts to the substitution $z\mapsto z+t$. This is an integral linear operation on polynomial coefficients. We place the coefficient index at $A$, where the tapped arguments determine the required correction.

**Definition 7.4 (Corrected power query).** Fix $N>0$, the subring $R\subseteq\mathcal O/\mathfrak a_N$ and the lifts above. Choose points $A,B$ and a score $s>0$. For any port sector, the *query* $Q_A(B,s)$ on the additive group of $R$ has port $x$, no seed variables, a tap of $x$ at $A$, and a factor with entries

$$
[z^j]\big(u(\widetilde x+\eta z)\big)^i,\qquad i,j\ge0,
  \qquad \operatorname{val}(u)=s>0,\quad
  \operatorname{val}(\eta)=N . \tag{7.1}
$$

The index $i$ is at $B$ and $j$ is at $A$. Here $[z^j]$ denotes coefficient extraction.

The column $j=0$ consists of the raw powers of $u\widetilde x$.

The entries have valuation at least $si+Nj$. Changing $u$ or $\eta$ at fixed valuation just rescales the corresponding index by units. Even without seed variables, the query has a seed value, namely the value of this array at port zero.

<!-- page 73 -->

**Lemma 7.5 (Symmetries and cost of the lift correction).** The query is a probe whose symmetries act at $A,B$. It is independent up to equivalence of the chosen lifts. Its seed value is $b_d(s+N)$ for $d=\|B-A\|$. In any context let $\Pi_{\rm corr}$ be the cone value after attaching the query and $\Pi_{\rm raw}$ the cone value after attaching just the floor tap of $x$ and the raw powers of $\widetilde x$ at score $s$. Before seed subtraction,

$$
0\le\Pi_{\rm corr}-\Pi_{\rm raw}\le b_d(s+N).
$$

The same inequalities hold for ordinary values of nonzero sums with the indicated factors.

*Proof.* *Symmetries.* For $m$ instances of (7.1), collect the ports into $x\in R^m$ and the formal variables into a vector $z$. We show that we can replace $x$ by $y=Mx+h$ for $h\in R^m$ and $M\in\mathrm{GL}_m(\mathcal O)$ reducing to an invertible matrix over $R$. This includes the shifts, sign and shear of Section 4.1.

The indices at $B$ select monomials and the indices at $A$ give their coefficients in $z$. The map at $B$ must be independent of $x$ when $B\ne A$. Choose any integral lift $\widetilde h$ of the fixed shift $h$. We can form all monomials in

$$
M\big(u(\widetilde x+\eta z)\big)+u\widetilde h
$$

by integral linear combinations. The correction that depends on $x$ is made entirely at $A$, by substituting

$$
z\ \longmapsto\
 M^{-1}\left(z+\frac{\widetilde y-M\widetilde x-\widetilde h}{\eta}\right).
$$

The quotient is integral by reduction modulo $\mathfrak a_N$, and the taps at $A$ determine it. The monomials now have argument $u(\widetilde y+\eta z)$. Replace the taps by those of $y$. For output monomials of total degree at most $D$ we used only source monomials through degree $D$. All of these have degree at most $D$ in $z$, so the substitution needs no higher coefficients. Thus the maps are valid even with the two infinite indices, including when $A=B$. For a change from $\widetilde x$ to $\widehat x$ take $M=1$, $h=0$ and $\widetilde h=0$. The substitution at $A$ is $z\mapsto z+(\widehat x-\widetilde x)/\eta$, with inverse given by the opposite translation. Even if the lifts depend on the assignment, this works whenever taps at $A$ determine both lifts. The maps keep these taps.

*Size of the correction.* Use the zero lift at zero. Then the query at fixed port zero has just the diagonal array $\mathbf 1_{i=j}(u\eta)^i$ besides a constant tap, which gives the asserted seed value. Projecting onto $j=0$ yields the raw powers. Conversely tensor the raw powers with this diagonal array and use the binomial expansion at $B$. For output index $i$ use raw index $i-j$ and array index $j$, with multiplier $\binom ij$, for $0\le j\le i$. The other end of the array carries the coefficient index. This proves both inequalities. ∎

### 7.3. Recovering an ordinary value from the circle

Keep the ring $R$ and $N$ fixed. On any closed arc $I$ of length in $(0,\pi)$ write

$$
E_I=|Q_A(B,s)|_A
$$

for the capacity above the tap $T_A$ with port sector $I$. We keep the coordinates of the rear square fixed. Each arc can use its own vertical, since the cone value is independent of the vertical for fixed sectors and points (Section 3.3). The query restricts by changing just its port sector. Thus $E_I$ is additive under cutting arcs by Section 5.2. In particular, its sum over a finite partition of the circle into such arcs is independent of the partition.

<!-- page 74 -->

The floor tap and the shift symmetry give

$$
T_A\le Q_A(B,s)\le T_A\vee T_B .
$$

Indeed, with copies of the port tap available at both points we can shift the argument of the query to zero, leaving only the seed value. The tap formula therefore gives

$$
0\le E_I\le \log|R|\int_I \big(n\cdot(B-A)\big)_+\,\frac{d\theta}{2}, \tag{7.2}
$$

where $n$ denotes the unit vector of angle $\theta$.

**Proposition 7.6 (Sum around the circle).** Write $\Pi_{\rm ord}(Q)$ for the ordinary value of the sum over all port values of $Q=Q_A(B,s)$, including the floor tap and with no rear taps. For any partition as above and $d=\|B-A\|$,

$$
\sum_I E_I = \Pi_{\rm ord}(Q)-b_d(s+N).
$$

If $R$ has at least $k\ge1$ distinct images in the residue field, then

$$
b_d(s)-b_d(ks)\ \le\ \Pi_{\rm ord}(Q)
 \le\ b_d(s)+b_d(s+N). \tag{7.3}
$$

*Proof.* Translate the floor to $A=0$, which preserves the ordinary value and capacity. Put $E_{\rm ord}=\Pi_{\rm ord}(Q)-b_d(s+N)$. For $B\ne0$, (7.2) confines the capacity to the semicircle facing $B$. The open semicircle itself is too wide to be a sector. We will show that replacing $E_{\rm ord}$ by $E_I$ costs at most the capacity of the two taps at $0,B$ outside $I$, and then let $I$ exhaust the semicircle.

Since the port is already tapped at zero, Proposition 3.5 bounds the increase from the rear taps by the subtraction in (3.1). The floor tap has cone value zero, so subtracting the common seed value gives $E_I\le E_{\rm ord}$.

To bound the difference $E_{\rm ord}-E_I$, add one tap of the port at $B$. This makes both values explicit, since the taps at $0,B$ together supply the query. The point is that adding this tap can only *increase* the difference between the two values.

Write $c$ for the increase in ordinary value from the new tap and $c_I$ for the increase in cone value. To prove $c_I\le c$, write $Q(x)$ for the body term and $U(x)$ for the rear taps of $x$ at a fixed size of the rear square. Take the ordinary product

$$
\left(\sum_x U(x)Q(x)\right)\left(\sum_y Q(y)\right).
$$

The second copy has no rear taps. By Lemma 3.4, tapping $x+y$ at $B$ increases the value at least as much as tapping $x$ there. The mixed tap increases it by exactly $c$. Indeed, substitute $y-x$ for $y$ and apply the reversible shear of Lemma 7.5 to the two query factors. This gives

$$
\sum_{x,y} U(x)Q(x)Q(y-x)[y]_B
 \ \longleftrightarrow\
 \left(\sum_x U(x)Q(x)\right)\left(\sum_y Q(y)[y]_B\right).
$$

The rear taps are unchanged. Thus the cost of tapping $x$ at $B$ is at most $c$ at every size of the square. The rear subtraction cancels in this difference, giving $c_I\le c$ in the limit.

<!-- page 75 -->

With the taps at $0,B$ we can shift the query argument to zero while retaining both taps. The zero query separates as a product. After seed subtraction the ordinary value is $\|B\|\log|R|$ and the cone value is $W_I(\{0,B\})\log|R|$ by (3.2). Therefore

$$
\begin{aligned}
  (E_{\rm ord}+c)-(E_I+c_I)
    &=\log|R|\int_{I^c}(n\cdot B)_+\,\frac{d\theta}{2},\\
  0\le E_{\rm ord}-E_I
    &\le\log|R|\int_{I^c}(n\cdot B)_+\,\frac{d\theta}{2}.
 \end{aligned}
$$

By partition independence we may take $I$ as a piece of the partition. Applying (7.2) on the remaining pieces places the full sum between $E_I$ and $E_I$ plus this same error. For $B\ne0$ take arcs $I$ increasing to the open semicircle $n\cdot B>0$. The error tends to zero here because we are still working with a fixed finite ring $R$. For $B=0$ it is already zero. This proves the identity for the full sum.

For the upper bound in (7.3), the ordinary value of the floor tap alone is zero, so apply Lemmas 7.3 and 7.5. For the lower bound we use Vandermonde inversion again, now at the floor, where we have the labels themselves. Project to raw powers, restrict the indices at $B$ to $0,\ldots,k-1$ and at $A$ keep just $k$ labels with distinct residues. At $A$ the vectors of lift powers in these $k$ labels form a basis over $\mathcal O$, since every difference of distinct lifts is a unit. Sending these vectors to the coordinate basis at $A$ leaves the coefficients $u^i$ at $B$ intact. We obtain the diagonal array with entries $1,u,\ldots,u^{k-1}$, of value $b_d(s)-b_d(ks)$ by the finite geometric sum, also at $d=0$ by our convention. ∎

### 7.4. The local limit system

Two errors remain in (7.3). We will let the precision $N$ tend to infinity to remove the lift correction $b_d(s+N)$, and increase the number of distinct residues to remove $b_d(ks)$. We do both while making any fixed finite collection of locally integral algebraic numbers available.

Fix a local tensor functional at $v\mid p$ with scale $\lambda>0$ as in Section 1.2. In particular, we may use any pair in the support of the corresponding law of Theorem 1.3. For formal variables of arbitrary real weights use the Gauss extension specified by the coefficient formula (2.4) in Proposition 2.5. Its finite-place construction works for every local functional. Adjoining further variables preserves all previous tensor values, since the formula is unchanged on polynomials in the old variables and we can clear denominators. We call this rational function field over $\overline{\mathbb Q}$, with the chosen Gauss valuation, the valued coefficient field. Here $\mathcal O$ is its valuation ring. On the algebraic numbers the valuation is $-\lambda\log|\cdot|_v$ for the chosen $v\mid p$.

**Definition 7.7 (Local limit system).** For positive integers $N$, choose increasing number fields $K_N$ exhausting $\overline{\mathbb Q}$ and a fixed, possibly empty, finite list of elements $d_1,\ldots,d_m$ of strictly positive valuation in the valued coefficient field. These elements may involve the formal variables. Put

$$
R_N=\operatorname{im}\left(
   (K_N\cap\mathcal O)[d_1,\ldots,d_m]
    \longrightarrow \mathcal O/\mathfrak a_N
 \right).
$$

A *local limit system* uses these data with a fixed nonprincipal ultrafilter on the positive integers $N$, following the conventions of Sections 5.5–5.6.

Each $R_N$ is finite. Monomials in the $d_j$ of sufficiently large degree vanish at the given precision, and the coefficients reduce to a finite set since the completion of $K_N$ at the chosen place is a finite extension of $\mathbb Q_p$. The number of distinct residues tends to infinity. Indeed for any $q$ prime to $p$, all $q$-th roots of unity eventually belong to $K_N$. They have distinct residues since $X^q-1$ remains separable modulo the maximal ideal.

<!-- page 76 -->

**Definition 7.8 (Scalars of a local limit system).** Write $R$ for this sequence of rings. The *scalars of the system* are the elements of

$$
(\overline{\mathbb Q}\cap\mathcal O)[d_1,\ldots,d_m].
$$

They reduce into $R_N$ for all sufficiently large $N$, and in particular act on $R$ by multiplication. The multipliers $u$ and $\eta$ in (7.1) need only belong to the valued coefficient field. We may thus use indeterminates of weights $s$ and $N$ for them without enlarging the rings $R_N$.

For a query we fix $A,B,s$ and the sector across the sequence. Lemma 7.5 makes the query independent of our choices of lifts and multipliers. It translates and restricts by translating its points and restricting its sector, respectively. The comparisons in Section 7.3 bound it above and below by taps at fixed real temperatures, since the sector lies inside the open upper semicircle. The seed value $b_d(s+N)$, with $d=\|B-A\|$, tends to zero. Write $E_{I,N}$ for the finite-ring capacity and $k_N$ for the number of distinct residues. After seed subtraction, Proposition 7.6 gives, for every fixed partition,

$$
0\le b_d(s)-\sum_I E_{I,N}\le b_d(k_Ns)+b_d(s+N).
$$

We have already exhausted the semicircle at each $N$. In particular the factor $\log|R_N|$ in the arc estimate plays no role in this limit. The error tends to zero, giving

$$
\sum_I |Q_A(B,s)|_A=b_{\|B-A\|}(s) \tag{7.4}
$$

over any fixed partition of the circle. In particular, every capacity in this sum is real, even though the separate tap lengths in its definition may be unbounded.

### 7.5. Calculus of queries

The correction in (7.1) was needed for the shear. We can now compute query increments using raw powers alone. Let $x$ be an $R$-value of the given sector type tapped at $A$. The lift used in defining the query is a function of $x$, so the same tap gives this lift. We may also use a lift $\widetilde x$ depending on the assignment, provided it too is tapped at $A$.

In any extension insert both taps explicitly. Lemma 7.5 lets us use $\widetilde x$ in the query. With the taps present at index $N$, let $\Delta_N$ be the increase from sending the raw powers of $\widetilde x$, and $c_N$ the query increment. Then

$$
\Delta_N-b_d(s+N)\le c_N\le\Delta_N,\qquad d=\|B-A\|.
$$

Indeed the correction adds at most the seed value, which the increment then subtracts in full. The error tends to zero uniformly over extensions. By supply, inserting the taps costs zero in the ordered space of Section 5.5 both before and after either operation. Thus the two increases agree there even without the inserted taps. In particular, supply of the query is equivalent to sending these powers for free in every extension.

**Proposition 7.9 (Operations on queries).** In a local limit system the following rules hold.

(i) If $x$ is tapped at both $A$ and $A'$, the readings of $Q_A(B,s)$ and $Q_{A'}(B,s)$ on $x$ are equivalent. In particular if $A'$ is no lower than $A$ across the sector, then

$$
Q_{A'}(B,s)=Q_A(B,s)\vee T_{A'} .
$$

<!-- page 77 -->

(ii) For a nonzero scalar $c$ of the system with valuation $k$, the pull by multiplication by $c$, taken at floor $A$, satisfies

$$
c^* Q_A(B,s)=Q_A(B,s+k).
$$

(iii) For fixed $m\ge 1$, if $Q_A(B,s_i)$ is supplied on $x_i$ for $1\le i\le m$, then $Q_A(B,\sum_i s_i)$ is supplied on $\prod_i x_i$. The input sectors may differ, and the output sector can be any sector containing all of them.

(iv) Suppose a lift of $x$ tapped at $A$ takes values in a set of $q$ elements with distinct residues, with $q$ fixed. Given supply of $Q_A(B,s)$ on $x$, tapping $x$ at $B$ adds at most $(q-1)s$.

(v) If $B'$ is no higher than $B$ across the sector, then $Q_A(B',s)\le Q_A(B,s)$.

*Proof.* For (i) use a lift that is a function of $x$, hence tapped at both points. When $A'$ is no lower, its tap supplies the tap at $A$, so the equality follows by comparing supplies. For (ii) both sides supply the tap of $x$ at $A$, by the definition of pull in Section 4.7 and the floor of the query. With this tap we can choose a lift $\widetilde x$ as a function of $x$ and tap $c\widetilde x$ at $A$, even if $cx$ alone does not determine this lift. The raw powers for $cx$ are now those of $\widetilde x$ with multiplier $uc$ of valuation $s+k$.

For (iii) choose each lift as a function of the corresponding input and send the raw powers of all inputs in any extension. This is free by the supplied readings, which also supply the input floor taps. The input taps determine both the product in $R$ and its lift $\prod_i\widetilde x_i$ at $A$. Selecting matching indices gives its powers, as in Section 7.1, with no further increase. Thus the product powers alone are free, proving supply.

In (iv) the distinct residues ensure that $x$ and its lift determine one another, since $x$ determines the residue of the lift. Send the powers for free, recover the tap at $B$ by Lemma 7.3 and project away the powers. For (v) put $v=B'-B$. Translation by $v$ can only decrease the query in the order by Section 5.2. We have therefore obtained $Q_{A+v}(B',s)\le Q_A(B,s)$. Join with $T_A$ and use (i). ∎

We need a second comparison of queries which allows simultaneous changes of position and score. It will be used to bound the portion of a capacity between two successive floor heights.

**Lemma 7.10 (Interpolation).** For any probe $F\ge T_A$ on the same group and sector, the function

$$
(B,s)\longmapsto D(Q_A(B,s)\mid F),\qquad
 B\in\mathbb R^2,\quad s>0,
$$

is finite, jointly convex and continuous. In particular, for a point $C$ and $0<\alpha<1$,

$$
Q_A\big(\alpha B+(1-\alpha)C,\alpha s\big)
 \le Q_A(B,s)\vee T_C. \tag{7.5}
$$

*Proof.* The defect is nonnegative and at most the capacity by (4.2), since $D(T_A\mid F)=0$. The capacity is finite by (7.4).

At each index use the port of $F$ to test the defect. First consider the increase in cone value *before* subtracting the query seed value. Fix the lifts and $\eta$, and use a new indeterminate of weight $s$ for $u$ in (7.1). This leaves the original values unchanged by Section 7.4, and unit scaling identifies the query at each weight with the one using any other multiplier of that valuation. On every finite truncation the entries become polynomials after clearing denominators independent of the new variable. Hence the increase is jointly convex in $B,s$ by the observation following Proposition 3.15.

<!-- page 78 -->

The subtracted seed value $b_{\|B-A\|}(s+N)$ also varies with $B,s$. At the three points of any convexity inequality the seed values tend separately to zero. Thus the defect is convex in the limit. Finiteness on the open domain gives continuity.

Now take $F=Q_A(B,s)\vee T_C$. The defect vanishes at $(B,s)$ and at $(C,s')$ for every $s'>0$, since $T_A\vee T_C$ dominates $Q_A(C,s')$. Take the indicated convex combination and let $s'$ decrease to zero. The limiting score is still positive. This proves (7.5). ∎

### 7.6. The Bose measure and its angular decomposition

The total in (7.4) is rotationally invariant. We have assumed no such symmetry of the tensor functional. To recover the sector capacities, we first construct a rotationally invariant measure giving the correct total, then use the order on each sector to prove uniqueness. For a displacement $w=B-A$ of unit length, we want

$$
\int(\xi\cdot w-s)_+\,d\nu(\xi)
   =b_1(s)=\int_s^\infty\frac{dz}{e^z-1}.
$$

The left side is the integral from $s$ to infinity of the projection tail $\nu\{\xi:\xi\cdot w>z\}$. Thus we seek a rotationally invariant measure with tail $1/(e^z-1)=\sum_{m\ge1}e^{-mz}$ for $z>0$.

The factor $1/(e^z-1)$ is the mean number of light quanta per cell in Bose's calculation [3, p. 181]. Here it is the negative logarithmic derivative of $\sum_{i\ge0}e^{-iz}$, the geometric sum in Lemma 7.3. For symmetric algebras, OpenAI [23, Section 7.4] obtains the same projection law using a Gaussian scale mixture. For the corresponding calculation with exterior powers and tail $1/(e^z+1)$ see [20, Theorem B.1].

It suffices to realize the exponential tail and then rescale. We use the fact that a coordinate of a uniform point on the unit sphere in $\mathbb R^3$ is uniform on $[-1,1]$. This choice will also give a direct calculation of the radial density.

**Definition 7.11 (Bose measure on the momentum plane).** Let $X$ be the orthogonal projection onto the plane of a random vector in $\mathbb R^3$ with uniform direction independent of its length, the latter having density $te^{-t}$ for $t>0$. Define a measure on nonzero momenta $\xi\in\mathbb R^2$ by

$$
\nu=2\sum_{m\ge1}\operatorname{Law}(X/m).
$$

Each summand is rotationally invariant and gives measure zero to every ray.

**Theorem 7.12 (Bose law).** In any local limit system, on a sector $I$, the capacity at floor $A$ of the query at $B$ with score $s>0$ is

$$
|Q_A(B,s)|_A
 =\int_{\arg\xi\in I}\big(\xi\cdot(B-A)-s\big)_+\,d\nu(\xi). \tag{7.6}
$$

The projection tail will give the right total over the circle. To pass from the total to the identity on each sector, we isolate the uniqueness principle needed here.

**Lemma 7.13 (Determining capacities from their sum).** Fix $s>0$. For every closed arc $I$ of length in $(0,\pi)$ let $F_I\colon\mathbb R^2\to[0,\infty)$ be continuous. Suppose the functions add under subdivision, sum to $b_{\|v\|}(s)$ at each $v$ over every partition of the circle into such arcs, and satisfy

$$
\big(n\cdot v\le n\cdot v'\text{ for every }n\in I\big)
 \quad\Longrightarrow\quad F_I(v)\le F_I(v'). \tag{7.7}
$$

Then there is at most one such family.

<!-- page 79 -->

*Proof.* To see how the full sum determines the contributions of the arcs, consider a narrow arc centered on a unit vector $u$. On this arc the projections of $v$ are close to those of $(u\cdot v)u$. For homogeneous functions, (7.7) would thus let us estimate each contribution from its value at $u$, with an error tending to zero as the arc narrows. We use a Mellin transform to obtain homogeneity, then identify the weights by Fourier analysis on the circle.

For each real nonintegral $\alpha>1$ define

$$
f_I(v)=\int_0^\infty t^{-\alpha}F_I(tv)\,\frac{dt}{t}.
$$

The full sum for $tv$ decays faster than any power of $t$ at zero and is $O(t\log(2t))$ at infinity, locally uniformly in $v$. Thus the integrals are finite and continuous in $v$. They retain (7.7) and satisfy $f_I(tv)=t^\alpha f_I(v)$ for $t>0$. For a unit $v$ their full sum is the positive constant

$$
C_\alpha=\int_0^\infty t^{-\alpha}b_t(s)\,\frac{dt}{t}.
$$

*Determining the angular measure.* On an arc $I$ of small width $h$, let $u_I$ be its central direction and $w_I=f_I(u_I)$. For every unit $v$,

$$
f_I(v)=w_I\big((u_I\cdot v)_+^\alpha+O_\alpha(h)\big). \tag{7.8}
$$

Indeed, let $m,M$ be the extrema on $I$ of $(n\cdot v)/(n\cdot u_I)$. The denominator is positive. Comparison with $m u_I$ and $M u_I$ in (7.7) gives

$$
w_I m_+^\alpha\le f_I(v)\le w_I M_+^\alpha.
$$

For a nonpositive coefficient we used $f_I(0)=0$ and monotonicity, and for a positive coefficient we used homogeneity. Both extrema differ from $u_I\cdot v$ by at most $\tan(h/2)$, by resolving $n$ along $u_I$ and its perpendicular. The estimate follows since $x\mapsto x_+^\alpha$ is Lipschitz on bounded intervals.

For a partition $\mathcal P$ of the circle with mesh $\delta$, let $\theta_I$ be the angle of $u_I$ and set $\sigma_{\mathcal P}=\sum_I w_I\delta_{u_I}$. Summing (7.8) over the partition, with $v$ of angle $\theta$, gives

$$
C_\alpha=\sum_I w_I(\cos(\theta-\theta_I))_+^\alpha
                 +O_\alpha\left(\delta\sum_I w_I\right).
$$

The main term is a convolution with the kernel $(\cos\theta)_+^\alpha$, the nonsymmetric $L_\alpha$ cosine transform on the circle up to normalization. We need the Fourier coefficients of this kernel. For ambient dimensions at least three see Haberl and Schuster [14, (26)], who credit Rubin with the calculation of the multipliers.

For each integer $j\ge0$, put

$$
c_j=\int_{-\pi/2}^{\pi/2}(\cos\theta)^\alpha
                            \cos(j\theta)\,d\theta .
$$

Multiplying the convolution formula by $e^{\mathrm i j\theta}$ and integrating over the circle, we obtain by evenness of the kernel

$$
c_j\sum_I w_I e^{\mathrm i j\theta_I}
   =2\pi C_\alpha\mathbf 1_{j=0}
         + O_\alpha\left(\delta\sum_I w_I\right).
$$

We have $c_0,c_1>0$, and integration of the derivative of $(\cos\theta)^{\alpha+1}\sin((j+1)\theta)$ gives

$$
(\alpha+j+2)c_{j+2}=(\alpha-j)c_j\qquad(j\ge0).
$$

<!-- page 80 -->

Thus every $c_j$ is nonzero because $\alpha$ is nonintegral. At $j=0$ the Fourier identity gives $\sum_I w_I\to 2\pi C_\alpha/c_0$ as $\delta\to0$. The error therefore vanishes and all the nonconstant Fourier coefficients of $\sigma_{\mathcal P}$ tend to zero. By uniform density of trigonometric polynomials and boundedness of the masses, $\sigma_{\mathcal P}$ converges weakly to $d\sigma=(C_\alpha/c_0)\,d\theta$.

*Recovering the sector capacities.* For a fixed sector $J$, take partitions respecting its endpoints. Sum (7.8) just over its subarcs and let the mesh tend to zero. Since the limiting measure has no atoms at the endpoints,

$$
f_J(v)=\int_J(u\cdot v)_+^\alpha\,d\sigma(u)
 \qquad(\|v\|=1).
$$

This uniquely determines the Mellin integral for each real nonintegral $\alpha>1$. By the same bounds on the full sum, the integral is holomorphic for $\operatorname{Re}\alpha>1$, hence determined there. On a vertical line $\operatorname{Re}\alpha=\gamma>1$ it is the Fourier transform of the integrable function $x\mapsto e^{-\gamma x}F_J(e^xv)$, by the change of variable $t=e^x$. Uniqueness of the Fourier transform and continuity determine $F_J(tv)$ for every $t>0$. At zero all contributions vanish by nonnegativity and the total $b_0(s)=0$. ∎

*Proof of Theorem 7.12.* For a unit vector $w$ in the plane, conditional on the length $t$ of the original vector, $X\cdot w$ is uniform on $[-t,t]$ by the area formula for spherical zones. The unconditional density at $x$ is $\tfrac12\int_{|x|}^\infty e^{-t}\,dt=e^{-|x|}/2$. Hence

$$
\nu\{\xi:\xi\cdot w>z\}=\sum_{m\ge1}e^{-mz}
              =\frac{1}{e^z-1}\qquad(z>0). \tag{7.9}
$$

With $d=\|B-A\|>0$, the integral over all directions is $d\int_{s/d}^\infty (e^z-1)^{-1}\,dz=b_d(s)$. At $d=0$ both expressions vanish.

We can now apply Lemma 7.13 to the two sides of (7.6) as functions of $v=B-A$. On the integral side, rays have measure zero, so subdivision preserves the sum. The integral is finite and convex in $v$, hence continuous. It satisfies (7.7) pointwise in the integrand. On the query side, translation invariance lets us take $A=0$ and $B=v$. Angular additivity and (7.4) give the required sum on the circle. Lemma 7.10 with $F=T_0$ gives continuity, and Proposition 7.9(v) gives (7.7). Uniqueness proves the formula. ∎

### 7.7. Momentum coordinates and the logarithmic measure

We now separate the effect of moving a point from the effect of changing the score. The natural radial coordinate for this purpose is the vertical component of momentum.

**Definition 7.14 (Radius and capacity measure).** Return to a fixed vertical $e$. For $n\cdot e>0$ use $n'=n/(n\cdot e)$ and $d\omega(n)=(n\cdot e)d\theta/2$ as in Section 5.4. Write

$$
\xi=r n',\qquad r=\xi\cdot e>0,\qquad d\mu(\xi)=r\,d\nu(\xi).
$$

We call $r$ the radius, reserving $\|\xi\|$ for Euclidean length.

The formula of Theorem 7.12 becomes

$$
|Q_A(B,s)|_A
  =\int_{\arg\xi\in I}
     \big(n'\cdot B-s/r-n'\cdot A\big)_+\,d\mu(\xi). \tag{7.10}
$$

The integrand is the excess of the temperature $n'\cdot B-s/r$ above the floor $n'\cdot A$. We will use the fact that near zero momentum the measure of a radial interval depends to first order only on the ratio of its endpoints.

<!-- page 81 -->

**Lemma 7.15 (Logarithmic density at small radii).** We have

$$
d\mu(\xi)=\phi(\|\xi\|)\,d\omega(n)\,\frac{dr}{r},
$$

where $\phi$ is positive and continuous on $[0,\infty)$, with $\phi(0)=1$ and exponential decay at infinity. In particular $\mu\{r\ge r_0\}<\infty$ for every $r_0>0$.

*Proof.* Let $a$ be the length of the planar projection of a uniform unit vector in $\mathbb R^3$. It has the law of $\sqrt{1-z^2}$ for $z$ uniform on $[-1,1]$, so $\mathbb E a=\pi/4$. The projected angle is uniform and independent of $a$. In the law of $X/m$, conditional on $a$, the Euclidean length $y$ is $a/m$ times a variable of density $te^{-t}$. Thus $\nu$ is uniform probability in angle times a measure with density in $dy$ given by

$$
2\sum_{m\ge1}\mathbb E\!\left[(m/a)^2 y e^{-my/a}\right]
  =\pi y^{-2}\phi(y),\qquad
  \phi(y)=\frac2\pi\,\mathbb E\!\left[a\,g(y/a)\right],
$$

where

$$
g(t)=t^3\sum_{m\ge1}m^2 e^{-mt}
      =t^3\frac{e^{-t}(1+e^{-t})}{(1-e^{-t})^3}.
$$

This function extends continuously to $g(0)=2$ and decays exponentially at infinity. Since $0<a\le1$ almost surely, the properties of $\phi$ follow by dominated convergence and the formula for $\mathbb E a$. Finally $y=r/(n\cdot e)$, so multiplication by $r$ and the change of variables in $\pi y^{-2}\phi(y)\,dy\,d\theta/(2\pi)$ give the asserted formula. The tail bound follows from $y\ge r$. ∎

For instance, on any fixed sector $I$ and for $\rho>1$,

$$
\mu\{\arg\xi\in I,\ \delta<r<\rho\delta\}
 \longrightarrow \omega(I)\log \rho
 \qquad(\delta\downarrow0).
$$

Indeed $n\cdot e$ is bounded away from zero there, so $\phi(\|\xi\|)\to1$ uniformly on the indicated region.

**Powers on a fixed alphabet.** For powers sent from temperature $0$ to temperature $1$ the excess in (7.10) is $(1-s/r)_+$. Its integral gives the increment on a fresh variable ranging over the full ring $R$ of the limit system. Now consider the tap cost $\omega(I)\log q$ from the end of Section 6 for a *fixed* alphabet of size $q$. Take a fresh variable of sector $I$ tapped only at $0$, and represent the $q$ labels by scalars of the system with pairwise distinct residues. The increase $C_s$ from sending their powers to $e$ satisfies

$$
\omega(I)\log q-(q-1)s
 \ \le\ C_s\ \le\
 \min\{\omega(I)\log q,|Q_0(e,s)|_0\}.
$$

Indeed the tap at $e$ supplies the powers, and the query capacity bounds the increase by Section 4.5. Conversely, once the powers are present we can copy them freely in every extension. Thus the query is supplied by Section 7.5, and Proposition 7.9(iv) bounds the further increment for tapping the variable at $e$ by $(q-1)s$. Thus $C_s$ tends to the tap increment as $s$ decreases to zero.

More generally, at vertical points $A=ae$ and $B=be$ the excess is $(b-a-s/r)_+$. For $b>a$ it is positive precisely on $r>s/(b-a)$. A higher target at a higher score can give a larger excess at some radii and a smaller one at others. How much does it cost to read both queries on the same input?

<!-- page 82 -->

## 8. The lattice of momentum profiles

On a fixed sector $I$ take two queries at floor zero, with targets $e,2e$ and scores $1,3$, respectively. In this section write $u=1/r$ for the reciprocal radius. By (7.10) the excess temperatures are

$$
f(u)=(1-u)_+,\qquad g(u)=(2-3u)_+.
$$

The first gives the larger excess for $1<r<2$, the second for $r>2$. What is the largest increment of the second reading on an argument for which the first is supplied? By Proposition 4.13 this defect is attained on the port of the first query. It equals the capacity of the join minus the capacity of the first query. If the join takes the larger temperature at each radius, the defect should be

$$
\int(g-f)_+\,d\mu=\int_{0<u<1/2}(1-2u)\,d\mu.
$$

We will compute the defect exactly and extend the formula to readings with arbitrary bounded temperatures above the floor on measurable sets separated from zero momentum. In this family the pointwise maximum gives the joint reading, and the pointwise minimum gives the strongest reading that each supplies separately.

### 8.1. Profiles and their probes

Work in a local limit system as in Section 7.4, with vertical unit vector $e$ and ring $R$. On a fixed sector $I$ we use the coordinates and measure of Section 7.7,

$$
n\in I,\qquad n'=\frac{n}{n\cdot e},\qquad
  \xi=rn',\qquad r=\xi\cdot e>0,\qquad
  d\mu(\xi)=\phi(\|\xi\|)\,d\omega(n)\,\frac{dr}{r}.
$$

Thus $\mu$ is equivalent to Lebesgue measure on this domain, and $\mu\{r\ge\delta\}<\infty$ for every $\delta>0$. We write $T_a$ for the tap at $ae$ and $Q_a(B,s)$ for the query with floor at $ae$, target point $B$ and score $s>0$. All integrals in this section are over the indicated sector.

**Definition 8.1 (Momentum profile).** A *profile* at floor $a\in\mathbb R$ is a bounded measurable function $f\ge a$ on this domain such that $f=a$ for all sufficiently small $r$. We identify profiles equal almost everywhere. We use $\vee,\wedge$ for pointwise maximum and minimum as well as for join and meet of probes.

The excess $f-a$ is integrable since it is bounded and vanishes outside a set of finite measure. For a query, (7.10) gives

$$
|Q_a(B,s)|_a=\int(f-a)\,d\mu,\qquad
 f=a\vee(n'\cdot B-s/r).
$$

Here $n'$ is bounded on the closed sector $I$, so $f$ is a profile.

For a related comparison, OpenAI [23, Sections 7.1–7.2 and 7.6] uses powers of auxiliary polynomials to read a signal on piecewise linear profiles, with integral signals at finite places. A mask in that construction splits the signal into a sum and reads the summands separately. The cost is measured by pressure, an asymptotic value per tensor copy optimized over total degrees. For a new mask with profile strictly below the available profile at zero momentum, the mask theorem bounds the increase in pressure, after subtraction at zero input, by the integral of the positive part of the profile difference against $\nu$. Here we weight the difference of temperatures by $d\mu=r\,d\nu$ and obtain equality for the maximum increment.

<!-- page 83 -->

**Theorem 8.2 (Profile theorem).** In a local limit system, on every sector $I$ there are probes $\mathcal W_a[f]$ on the additive group of $R$, one for each real floor $a$ and profile $f$ at that floor, with the following properties.

1. They lie above $T_a$. At a common floor the map $f\mapsto\mathcal W_a[f]$ preserves joins and meets, and

$$
\begin{aligned}
  |\mathcal W_a[f]|_a&=\int(f-a)\,d\mu,\\
  D(\mathcal W_a[g]\mid\mathcal W_a[f])&=\int(g-f)_+\,d\mu.
 \end{aligned}
$$

In particular it reflects almost-everywhere order and identifies probe distance with the $L^1(\mu)$ distance of the excesses.

2. For every point $B$ and $s>0$,

$$
Q_a(B,s)=\mathcal W_a\big[a\vee(n'\cdot B-s/r)\big].
$$

3. For $h\ge a$,

$$
\mathcal W_a[f]\vee T_h=\mathcal W_h[f\vee h].
$$

In particular $f\le h$ implies $\mathcal W_a[f]\le T_h$.

4. Restricting the probe to a subsector gives the probe of the restricted function. For every $t\in\mathbb R$,

$$
\mathcal W_a[f]+te=\mathcal W_{a+t}[f+t].
$$

5. For every nonzero scalar $c$ of the system with valuation $k$, the pull by multiplication by $c$ at floor $a$ satisfies

$$
c^*\mathcal W_a[f]=\mathcal W_a\big[a\vee(f-k/r)\big].
$$

**Definition 8.3 (Reading a profile).** Use the family constructed in the proof of Theorem 8.2. Reading $f$ on a value $x$ of type $I$ in $R$ means attaching $\mathcal W_a[f](x)$. Supply of the profile means supply of this reading, with the same floor $a$.

In part (5) we have $k\ge0$ because scalars of the system are integral. Thus the new profile still equals $a$ near zero radius. In view of Sections 4.5 and 4.7, if $x$ is tapped at $a$, then reading $f$ on $cx$ is equivalent to reading $a\vee(f-k/r)$ on $x$. If $x$ is tapped even at $h\ge a$, we can also use part (3) to change the floor of a reading on $x$.

**How the profiles arise.** First treat *radial* profiles, those depending only on $r$. In the variable $u=1/r$ a vertical target $be$ gives the clipped line $a\vee(b-su)$. We start with finite maxima and minima of such lines. At each height $h\ge a$ their strict superlevel sets are initial intervals in $u$. A single query with the same superlevel set will bound the capacity between $h$ and the next height. The length valuation makes the resulting integral bound sharp for both joins and meets. A second comparison with a single line will give the floor and scalar rules. This step is necessary because neither operation is yet known to preserve meets.

Taking maxima, minima and limits of decreasing lines still leaves us with profiles nonincreasing in $u$. In particular we cannot yet ask for a positive excess confined to a band $0<r_1<r<r_2<\infty$. The scalar rule suggests a way past this obstruction. Subtracting $ku$ makes any Lipschitz function of $u$ nonincreasing for large $k$. We will lower the floor to keep the excess from being lost, then invert the pull on a suitable interval of the probe lattice. Approximation and angular decomposition will give the general result.

<!-- page 84 -->

### 8.2. Capacity of a lattice expression in vertical queries

Write $Q_a(b,s)$ for $Q_a(be,s)$. We first ask whether the capacity of a join or meet can be computed directly on the lines in the variable $u=1/r$.

**Definition 8.4 (Vertical query expression).** A vertical query expression $F$ at floor $a$ is a finite expression in the queries $Q_a(b,s)$ using joins and meets. Its function $f$ is obtained by replacing each query by $a\vee(b-su)$ and each operation by the corresponding maximum or minimum. In integrals against $\mu$ we evaluate $f$ at $u=1/r$.

These representatives are nonincreasing and Lipschitz on $u>0$, with Lipschitz constant at most the largest score in the expression. They equal $a$ for all large $u$.

**Proposition 8.5 (Capacity of a vertical query expression).** Every vertical query expression $F$ at floor $a$ with function $f$ satisfies

$$
|F|_a=\int(f-a)\,d\mu .
$$

*Proof.* We first prove an upper bound for every expression. At height $h$ we will dominate the whole expression above that floor by a single query. Its line may be much steeper than any of the original lines, but it rises above $h$ on precisely the same interval as $f$. This suffices to bound the capacity in a thin layer above $h$.

*Comparison at a fixed floor.* For $h\ge a$, put

$$
x_h(f)=\sup\{u>0:f(u)>h\},
 \qquad \sup\varnothing=0.
$$

The set is the initial interval $0<u<x_h(f)$. Choose $S$ larger than every score occurring in the expression. We claim that

$$
F\vee T_h\ \le\ Q_h\big(h+Sx_h(f),S\big). \tag{8.1}
$$

For a single query, raising the floor gives $Q_h(b,s)$ on the left by Section 7.5. If $b\le h$, both sides equal $T_h$ by the tap upper bound of Section 7.3. Otherwise $x_h(f)=(b-h)/s$. Lemma 7.10 applies with weight $s/S$ on the right-hand query and complementary weight on the tap at $h$, since

$$
(s/S)(h+Sx_h(f))+(1-s/S)h=b.
$$

This proves the claim for one query. The widths $x_h$ combine by maximum and minimum because their initial intervals are nested. The query on the right of (8.1) increases with the width by Proposition 7.9(v). Joining with $T_h$ preserves joins and sends a meet to at most the meet of the images. Induction therefore proves (8.1).

*The capacity between two floors.* Set $L_h(F)=|F\vee T_h|_h$, the capacity still needed once the tap at $h$ is supplied. It is finite by the comparison. For $j\ge h$ apply the length valuation of Proposition 4.22 to $F\vee T_h$ and $T_j$. Their join is $F\vee T_j$, so

$$
L_h(F)-L_j(F)=\big|(F\vee T_h)\wedge T_j\big|_h .
$$

Here we cancel $\ell(T_j)$ in the ordered space of Section 5.5, where subtraction is valid even when $|T_j|_h$ is unbounded. The meet on the right increases with its first argument. Put $Q=Q_h(h+Sx_h(f),S)$. By (8.1) and the same valuation identity applied to $Q$,

$$
L_h(F)-L_j(F)\le |Q\wedge T_j|_h=L_h(Q)-L_j(Q).
$$

<!-- page 85 -->

We know both $L_h(Q)$ and $L_j(Q)$ by Sections 7.5–7.7. Subtracting them clips the excess above $h$ at $j-h$, giving

$$
\begin{aligned}
  L_h(F)-L_j(F)
    &\le \int\min\{S(x_h(f)-u)_+,j-h\}\,d\mu\\
    &\le (j-h)\,\mu\{f>h\}.
 \end{aligned}
$$

Choose $H>\sup f$. We have $L_H(F)=0$ by (8.1) and $L_a(F)=|F|_a$. Summing along partitions of $[a,H]$ and taking the mesh to zero gives

$$
|F|_a\le \int_a^H \mu\{f>h\}\,dh=\int(f-a)\,d\mu.
$$

Indeed the integrand in the first integral is nonincreasing and bounded by $\mu\{u<x_a(f)\}<\infty$.

*Equality for joins and meets.* The upper bound is exact for each query. If it is exact for two expressions, the two upper bounds for their join and their meet add up to the sum of the original capacities. This follows on the probe side by the length valuation and on the function side by $(f\vee g)+(f\wedge g)=f+g$. Each of the two bounds must therefore be exact. Induction proves the proposition. ∎

Applying Proposition 8.5 to $F\vee G$ and $F$ and subtracting gives $D(G\mid F)=\int(g-f)_+\,d\mu$. Thus any two expressions for the same profile agree in the probe lattice. Denote the resulting class by $\mathcal W_a[f]$. This proves part (1) on these expressions and the vertical case of part (2). Restriction and vertical translation satisfy part (4) because they act as asserted on single queries and commute with both lattice operations by Sections 5.1–5.2 and 5.6.

### 8.3. A single comparison query and monotone profiles

The defect formula settles the example at the start of the section. We now need to know how it changes under a scalar pull and a rise of the floor. Both operations preserve joins. On a meet they give at most the meet of the images. To prove equality we compare our expression with a single query whose defect accounts exactly for its excess capacity after the two operations.

**Lemma 8.6 (Pull and change of floor for vertical expressions).** Let $F=\mathcal W_a[f]$ be a vertical query expression as in Section 8.2. For $h\ge a$ and a nonzero scalar $c$ of the system of valuation $k$, put $M(F)=(c^*F)\vee T_h$, using the pull at floor $a$. Then

$$
M(F)=\mathcal W_h[h\vee(f-ku)].
$$

*Proof.* The identity for a single query follows from Section 7.5, with the score changing from $s$ to $s+k$. The transformation on functions preserves maxima and minima. In particular the right side is defined by a vertical query expression at floor $h$. The map $M$ is monotone and preserves joins, so induction gives the order bound

$$
M(F)\le \mathcal W_h[h\vee(f-ku)].
$$

If $f-ku\le h$ everywhere, the upper bound is $T_h$, which $M(F)$ already supplies. Otherwise we seek a matching lower bound on capacity. For any single vertical query $Q$ at floor $a$ with profile $g$,

$$
|M(Q)|_h-|M(F)|_h\le D(M(Q)\mid M(F))\le D(Q\mid F),
$$

<!-- page 86 -->

since the defect bounds the difference of capacities and both operations in $M$ contract directed defects by Corollary 4.23 and (4.6). The single-query rule and Section 8.2 give

$$
|M(F)|_h\ge \int\big((g-ku-h)_+-(g-f)_+\big)\,d\mu.
$$

We want $g\ge f$ where $f>h+ku$, so that subtracting $g-f$ leaves exactly $f-ku-h$. Elsewhere $g\le f$ will make both terms vanish.

Use the steep line of (8.1), now at the crossing of $f$ with $h+ku$. Let $u_0$ be the right endpoint of the interval where $f>h+ku$. It is positive and finite, with $f(u_0)=h+ku_0$. For $S$ greater than every score in the expression, take

$$
Q=Q_a\big(f(u_0)+Su_0,S\big),\qquad
 g(u)=a\vee\big(f(u_0)+S(u_0-u)\big).
$$

The Lipschitz bound on $f$ gives the desired comparisons on both sides of $u_0$ (Figure 8.1). Thus

$$
(g-ku-h)_+-(g-f)_+=(f-ku-h)_+ .
$$

![Figure 8.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-8.1.png)

**Figure 8.1.** The comparison at $u_0=2$ for $a=0$, $f(u)=\max\{4-2u,(5-u)/2,0\}$, $h=k=1/2$ and $S=3$. The full shaded height is $(g-ku-h)_+$. Subtracting the light part $(g-f)_+$ leaves the dark part $(f-ku-h)_+$. Heights are integrated against the momentum measure $\mu$.

It follows that

$$
|M(F)|_h\ge \int(f-ku-h)_+\,d\mu
          =|\mathcal W_h[h\vee(f-ku)]|_h .
$$

Comparable probes of equal capacity agree, proving the lemma. ∎

Taking $c=1$ or $h=a$ yields part (3) or (5), respectively, for the vertical query expressions.

**Passing to limits.** Suppose profiles $f_j$ in the class already constructed converge to a profile $f$ at the same floor in the distance $\int|f_j-f|\,d\mu$. This compares excesses, since a nonzero constant floor itself has infinite integral in absolute value. By part (1) the associated probes are Cauchy. They converge by Proposition 5.12, and interleaving any two approximating sequences shows that their limits agree. We take this common limit for $\mathcal W_a[f]$.

<!-- page 87 -->

Capacities and defects pass to the limit by the defect triangle inequality. With auxiliary data fixed, the operations are contractions in each profile argument. For instance, the two images under $f\mapsto h\vee(f-ku)$ differ pointwise by at most the original absolute difference. The corresponding operations on probes are continuous by Proposition 5.12. Thus the identities extend by taking limits on both sides.

We first extend the rules to every radial profile nonincreasing in $u$. To approximate the step of value $b>a$ on $0<u<L$ and value $a$ elsewhere, take the minimum of two clipped lines, one nearly horizontal starting at $b$, the other steep and reaching the floor at $L$. The corresponding probes are

$$
Q_a(b,\delta)\wedge Q_a(a+SL,S),
 \qquad \delta\downarrow0,\quad S\to\infty.
$$

Their excesses above $a$ are bounded by $b-a$ and supported in $0<u<L$, a set of finite measure. Finite maxima approximate all nonincreasing steps, and rounding the values of a nonincreasing profile down to a fine mesh starting at $a$ gives such steps. The rounded excesses are all supported in a common finite-measure range. These approximations prove the required density.

### 8.4. Inverting a scalar pull on an interval

We now remove the monotonicity condition. Consider, for example, the profile $f(u)=(1-|u-2|)_+$ at floor zero. For $k\ge1$ the function $f(u)-ku$ is nonincreasing, but clipping it at zero would erase the entire profile. On $0<u\le4$ we can instead use the floor $-4k$. There we have

$$
-4k\le -ku\le f(u)-ku\le 1-ku .
$$

The two bounding lines are separated by exactly the original temperature range. Extending all three functions by the new floor for $u>4$ gives nonincreasing profiles of finite capacity. We shall use the preservation of this separation to reverse the pull.

**The interval of probes.** Let $f$ be radial and Lipschitz in $u$, at floor $a$. Choose $H\ge\sup f$ and $L>0$ such that $f=a$ for $u>L$. Take $c=p^m$ for a nonnegative integer $m$, where $p$ is the prime of the limit system. As $\operatorname{val}(p)>0$, we can make $k=\operatorname{val}(c)$ large enough that $f-ku$ is nonincreasing. Choose an auxiliary floor $b\le a-kL$. For a bounded nonincreasing function $v\ge b$ on $0<u\le L$, write $\langle v\rangle$ for the probe

$$
\langle v\rangle=\mathcal W_b[\bar v],
 \qquad
 \bar v(u)=
 \begin{cases}
 v(u)&0<u\le L,\\
 b&u>L.
 \end{cases}
$$

These probes are available by Section 8.3. When $b<a$ the full tap $T_a$ has unbounded capacity above $b$, since $\log|R_N|\to\infty$. The probe $\langle a\rangle$ reads the height $a$ only on the range containing the excess $f-a$, at finite capacity $(a-b)\mu\{0<u\le L\}$.

At floor $b$, the pull by $c$ induces an isomorphism of intervals

$$
c^*\colon
 [\langle a\rangle,\langle H\rangle]
 \longrightarrow
 [\langle a-ku\rangle,\langle H-ku\rangle]. \tag{8.2}
$$

The intervals here consist of *all* probe classes between the indicated endpoints. We will invert the pull there without having to divide any ring element by $c$.

Indeed, the scalar rule (5) for nonincreasing profiles gives the stated images of the endpoints, since $a-ku\ge b$ throughout $0<u\le L$. The length increase from bottom to top on each side is $(H-a)\mu\{0<u\le L\}$. Lemma 4.28, valid in the limit by Proposition 5.11, now gives the isomorphism, preserving length increments throughout.

<!-- page 88 -->

**Recovering the profile.** Since $f-ku$ is nonincreasing and lies between $a-ku$ and $H-ku$ on the truncated range, its probe belongs to the right interval. Thus there is a unique probe $U$ in the left interval with

$$
c^*U=\langle f-ku\rangle .
$$

The transfer construction of Proposition 4.27 realizes $U(y)$ by a witness $x$ with readings $\langle f-ku\rangle(x)$ and $\langle H\rangle(y-cx)$. We return from the auxiliary floor $b$ to the original floor $a$ by setting

$$
\mathcal W_a[f]=U\vee T_a. \tag{8.3}
$$

For a nonincreasing $f$, the inverse is $\langle f\rangle$, so the floor rule already proved shows agreement with the previous definition.

**Independence of the choices.** First fix $H,L,m$ and raise the auxiliary floor from $b$ to another admissible $b'$. Joining with $T_{b'}$ takes both pairs of endpoints in (8.2) and the prescribed image of $U$ to their counterparts at $b'$, by the floor rule for nonincreasing profiles. It also commutes with the pull when we change the floor of the pull accordingly, by Section 4.7. Thus the new inverse is $U\vee T_{b'}$. Joining with $T_a$ absorbs $T_{b'}$, so (8.3) is unchanged.

Now increase any or all of $H,L,m$ to $H',L',m'$, using a common floor $b\le a-k'L'$, where $c'=p^{m'}$ and $k'=\operatorname{val}(c')$. Write $\langle\cdot\rangle'$ for truncation at $L'$. Since $U\le\langle H\rangle\le\langle H'\rangle'$, the probe $U\vee\langle a\rangle'$ belongs to the new interval. With $d=p^{m'-m}$, composition of pulls gives

$$
\begin{aligned}
 (c')^*(U\vee\langle a\rangle')
    &=d^*\langle f-ku\rangle\vee\langle a-k'u\rangle'\\
    &=\langle f-k'u\rangle\vee\langle a-k'u\rangle'
      =\langle f-k'u\rangle'.
 \end{aligned}
$$

Indeed, pulling by $d$ subtracts $(k'-k)u$ on the original range without crossing the floor $b$. On $L<u\le L'$ we have $f=a$. Thus $U\vee\langle a\rangle'$ is the new inverse. Since $\langle a\rangle'\le T_a$, the final probe is unchanged. Any two choices can be compared by first lowering $b$ enough and then increasing the other parameters to common values.

**Capacity and the lattice operations.** For finitely many Lipschitz profiles at the same floor we may now use common choices. To compute the capacity of $U\vee T_a$ above $T_a$, we need the length increment from $\langle a\rangle$ to $U$ to survive the change of floor. Joining with $T_a$ maps the two endpoints on the left of (8.2) to $T_a$ and the probe at floor $a$ of the step equal to $H$ on $0<u\le L$. Thus the full length increment remains $(H-a)\mu\{0<u\le L\}$. Joining with a fixed probe contracts length increments on comparable pairs by Corollary 4.23, so splitting the interval at $U$ shows that both increments are preserved. Computing the corresponding increment from $\langle a-ku\rangle$ to $c^*U$ on the right of (8.2) gives

$$
|\mathcal W_a[f]|_a
   =\int_{0<u\le L}\big((f-ku)-(a-ku)\big)\,d\mu
   =\int(f-a)\,d\mu .
$$

Taking maxima commutes with subtracting $ku$, the interval isomorphism preserves joins, and the final join with $T_a$ also preserves joins. This proves the join assertion and hence monotonicity. The probe of the minimum is therefore a lower bound for the two probes. By the length valuation and the capacity and join formulas it has the capacity of their meet, proving equality. The defect formula follows by subtraction as before.

Restriction takes $U$ into the corresponding interval on the subsector, since it preserves order and restricts the two endpoints. It also preserves the defining equation for $U$, since it commutes with the pull. Translation by $te$ works in the same way with $a+t,b+t,H+t$ and $f+t$, translating the floor of the pull as well. Uniqueness of the inverse proves part (4).

<!-- page 89 -->

**The pull and floor rules.** To compare pulls at different floors, write $d_b^*$ for a pull by $d$ at floor $b$. We keep $c^*$ at the auxiliary floor $b$. To check compatibility with a second scalar $d\ne0$ of valuation $m_d$, take $h\ge a$ and put $g=h\vee(f-m_du)$. This is Lipschitz and equals $h$ for $u>L$. Use common $c,b,L,H$ for $f$ and $g$, with $H\ge h$. At the auxiliary floor $b$ put

$$
U'=d_b^*U\vee\langle h\rangle .
$$

Then $\langle h\rangle\le U'\le\langle H\rangle$, since the scalar rule (5) for nonincreasing profiles gives $d_b^*\langle H\rangle\le\langle H\rangle$. The pulls commute, so

$$
\begin{aligned}
 c^*U'
  &=d_b^*\langle f-ku\rangle\vee\langle h-ku\rangle\\
  &=\langle g-ku\rangle .
 \end{aligned}
$$

In the second line the maximum on $0<u\le L$ is that of $b,f-ku-m_du,h-ku$, and $h-ku\ge b$ there. Thus $U'$ is the inverse defining $\mathcal W_h[g]$. Joining with $T_h$ and using $\langle h\rangle\le T_h$ yields

$$
\mathcal W_h[g]=U'\vee T_h=(d_b^*U)\vee T_h
   =\big(d_a^*\mathcal W_a[f]\big)\vee T_h .
$$

Indeed, the change-of-floor rule of Section 4.7 gives $d_a^*(U\vee T_a)=(d_b^*U)\vee T_a$, and $T_a\le T_h$. This gives both parts (3) and (5).

**Measurable radial profiles.** Every radial profile at floor $a$ is approximable in the profile metric by Lipschitz ones. On a finite-measure range $0<u\le L$ containing the support of $f-a$, approximate by interval steps and replace the jumps by short linear ramps, returning to the floor at the right endpoint. The errors tend to zero because the radial measure is absolutely continuous. The limit argument of Section 8.3 now gives all the rules for radial profiles, with part (2) so far for vertical points. The two extensions agree on nonincreasing profiles since the functions representing the vertical query expressions of Definition 8.4 are Lipschitz.

### 8.5. Angular dependence and arbitrary points

*Conclusion of the proof of Theorem 8.2.* First take a finite partition of $I$ into subsectors, with a radial profile on each piece. Splice the corresponding probes using Sections 5.2–5.3. The restriction rule shows that refining the partition does not change the result. The product decomposition of the lattice, with additivity of length and defect, gives all the rules already proved on each piece. Such piecewise radial profiles are dense in the profile metric. Indeed on $0<u\le L$ the measure is finite and rectangles formed from subsectors and $u$-intervals generate the measurable sets up to completion. Approximating by simple functions on finite unions of rectangles and refining the angular partition proves the assertion. Each splice uses a fixed finite partition in the local limit system, so Proposition 5.11 applies. We refine the partition only in the resulting metric space. The metric extension of Section 8.3 gives the rules for arbitrary profiles.

It remains to identify the probe of a query at a general point $B$. For an angular partition take the minimum $b_-$ and maximum $b_+$ of $n'\cdot B$ on each closed piece separately. On that piece, Proposition 7.9(v) bounds the query below and above by the vertical queries at the two constant heights $b_-,b_+$. Splicing the bounds gives

$$
\mathcal W_a[a\vee(b_--su)]
 \ \le\ Q_a(B,s)\ \le\
 \mathcal W_a[a\vee(b_+-su)] .
$$

We now regard $b_-,b_+$ as step functions, choosing either incident value at a shared endpoint since the profiles are taken up to null sets. As the mesh tends to zero, both step functions converge uniformly to $n'\cdot B$ by continuity on the compact sector. The two clipped profiles equal $a$ outside a common range $0<u\le L$ since $s>0$. Thus they converge in the profile metric to $a\vee(n'\cdot B-su)$. Order is closed under metric limits by Section 5.6, so both inequalities force the desired identity. ∎

<!-- page 90 -->

## 9. Multiplication of profiles

Queries on the factors of a product with a common floor and target point give a query on the product at the same point, with the scores added (Proposition 7.9(iii)). What takes the place of this rule for arbitrary profiles? We will give a sufficient condition for a reading on the product by considering all ways to split its momentum among the factors. When a factor occurs several times, the valuations of multinomial coefficients allow a stronger conclusion.

### 9.1. Momentum inequalities for products and powers

Work in a local limit system as in Section 7.4, with ring $R$, prime $p$ and vertical $e$. We allow any factor to contribute zero momentum.

**Definition 9.1 (Cone of momenta).** For a sector $I$ put

$$
\Gamma_I=\{r n' : r\geq 0,\ n\in I\},
 \qquad n'=\frac{n}{n\cdot e}.
$$

This cone is closed under addition. For positive total radius the direction in the $n'$ coordinate is the average of the input directions weighted by their radii, so it lies in the interval for $I$ on the line of Section 5.4. If the total radius vanishes, all the momenta are zero.

A momentum test uses the temperature weighted by the radius. It involves values at individual points, even though profiles determine probes only up to changes on null sets. Throughout these tests choose bounded representatives everywhere at least their floors and equal to their floors at all sufficiently small radii.

**Definition 9.2 (Energy of a profile).** For a profile $f$ at floor $a$ on $I$, set

$$
E_f(\xi)=r f(\xi)\quad (r=\xi\cdot e>0),
 \qquad E_f(0)=0.
$$

We call $E_f$ the *energy* of $f$ and $E_f(\xi)-ar$ its excess above the floor.

Boundedness of $f$ gives continuity of $E_f$ at zero. As in Definition 8.3, supply of $f$ on $x$ means supply of $\mathcal W_a[f](x)$. In particular $x$ is tapped at $a$.

The energy of a query at point $B$ and score $s>0$ is $\max\{ar,\xi\cdot B-s\}$. Compare the affine term for the product at momentum $\xi$ with the affine terms for the factors at momenta $\xi_i$. At a common point $B$ their difference is

$$
\left(\xi\cdot B-\sum_i s_i\right)-\sum_i(\xi_i\cdot B-s_i)
   =\left(\xi-\sum_i\xi_i\right)\cdot B .
$$

Unless $\sum_i\xi_i=\xi$, we can make the difference arbitrarily large by choosing $B$. At equality the affine terms add exactly. The difficulty is that a suitable $B$ may depend on *all* the input momenta. We will split each input into a sum so that different terms of the expanded product can use different points.

The infimum of the sum of the input energies over all splittings of the output momentum is their *infimal convolution*. For the piecewise linear profiles in [23, Sections 7.2 and 8.2], OpenAI obtains this bound when the infimal convolution is finite by decomposing each factor into summands with convex profiles and matching the points of the two factors. Here we treat measurable profiles and account for the coefficients in the expansion of a monomial.

<!-- page 91 -->

Consider the square of a sum, $(y+z)^2=y^2+2yz+z^2$. The two copies of $y$ in $y^2$ can use the same momentum. The mixed term can involve different momenta, and its coefficient $2$ contributes $\mathrm{val}(2)$ to the available energy by the scalar rule of Theorem 8.2. For input profile $f$ and target $g$ the resulting tests are

$$
E_g(2\xi)\le 2E_f(\xi),\qquad
 E_g(\xi+\eta)\le E_f(\xi)+E_f(\eta)+\mathrm{val}(2).
$$

At $p=2$ the second test is automatic if the target excess never exceeds $\mathrm{val}(2)$. This is the simplest instance of the Frobenius rule below. In the general expansion the parts $d_{ij}$ record the multiplicities of the summands and $\beta$ records the valuation of the coefficient.

**Theorem 9.3 (Monomials).** Work in a local limit system at $p$ with vertical $e$. Let $x_i$ be $R$-values of types $I_i$ in the same context, $1\leq i\leq l$, where $l\geq 1$. Let $I$ be a sector containing the $I_i$. Let $f_i$ on $I_i$ and $g$ on $I$ be profiles at a common floor $a$, and suppose $f_i$ is supplied on $x_i$ for every $i$. Fix positive integers $m_i$. For each choice of decompositions $m_i=\sum_{j=1}^{t_i} d_{ij}$ into positive integers, put

$$
\beta=\mathrm{val}\left(\prod_i
       \frac{m_i!}{\prod_j d_{ij}!}\right).
$$

Suppose that for every such choice and all $\xi_{ij}\in\Gamma_{I_i}$, including zero momenta,

$$
E_g\left(\sum_{i,j}d_{ij}\xi_{ij}\right)
 \leq \beta+\sum_{i,j}d_{ij}E_{f_i}(\xi_{ij}). \tag{9.1}
$$

Then $g$ is supplied on $\prod_i x_i^{m_i}$ of type $I$.

We prove the theorem in Section 9.3. We record the two rules we will use most often.

**Corollary 9.4 (Products and multiplication gates).** With the inputs and profiles of Theorem 9.3, the profile $g$ is supplied on $\prod_i x_i$ if

$$
E_g\left(\sum_i\xi_i\right)\leq\sum_i E_{f_i}(\xi_i)
 \qquad (\xi_i\in\Gamma_{I_i}). \tag{9.2}
$$

Now consider a gate given by multiplication in $R$, with input sectors $I_1,I_2$ and output sector $J$ strictly between them. Suppose the profiles $f_1,f_2$ are supplied on the respective input terms. For a profile $g$ on $J$ at the same floor $a$, it suffices to check (9.2) for sums in $\Gamma_J$ to obtain supply of $g$ on the output term.

*Proof.* The first assertion takes $m_i=1$ for all $i$. For the second, work in any extension with a realization of the gate. The input readings are supplied on the realized values by Definition 6.14. Extend $g$ by $a$ to a sector containing both input sectors and $J$. Write $r_i=\xi_i\cdot e$. Off $\Gamma_J$ the left side of (9.2) is $a(r_1+r_2)$, which the right side always dominates. Thus the extended profile is supplied on the raw product. By restriction and splicing (Sections 8.1 and 5.3), this probe is the splice of the profile on $J$ and the floor tap on the remaining sectors. It is bounded by Theorem 8.2(3), so Lemma 6.7(iii) gives the conclusion on the output fragment. ∎

<!-- page 92 -->

In the gate case a nonzero sum in $\Gamma_J$ forces both input radii to be positive. Dividing by the output radius $r$ turns the sum into the equilibrium $n'=(r_1/r)n_1'+(r_2/r)n_2'$ of Section 6.3. In terms of the shares $\lambda_i=r_i/r$ the test at the gate reads

$$
g(rn')\leq
 \lambda_1 f_1(\lambda_1 r n_1')+
 \lambda_2 f_2(\lambda_2 r n_2').
$$

Each share specifies both the radius at which to use its input profile and the weight of that profile in the bound. Section 12 will exploit this dependence to give a lower bound for reading a product when the factors have only floor taps.

**Corollary 9.5 (Frobenius).** Let $q=p^v$ with $v$ a positive integer. Let $g$ be a profile at floor $a$ on $I$ such that

$$
r\bigl(g(\xi)-a\bigr)\leq\mathrm{val}(p)
 \qquad (\xi\in\Gamma_I,\ r>0).
$$

If $\xi\mapsto g(q\xi)$ is supplied on an $R$-value $x$ of type $I$, then $g$ is supplied on $x^q$.

*Proof.* Use one input and exponent $q$ in Theorem 9.3. For a single part, the output momentum is $q\xi$ and (9.1) is equality since $E_g(q\xi)=qr\,g(q\xi)$ for $r>0$. For two or more parts the multinomial coefficient is divisible by $p$, as follows by expanding the $q$th power of a sum of indeterminates modulo $p$. Hence $\beta\geq\mathrm{val}(p)$, while the input energies with multiplicities already give at least $ar$ at output radius $r$. Together these bounds cover the entire energy allowed in the hypothesis. ∎

**Remark 9.6 (Reducing the tests to powers of $p$).** It suffices in (9.1) to test parts that are powers of $p$, including $1$. Indeed, split a part $d$ according to its base-$p$ digits, repeating the associated momentum on all the new parts. The total momentum and the input energy are unchanged. To check the valuation, write $s_p(d)$ for the digit sum. Counting multiples of powers of $p$ in $d!$ gives

$$
\frac{\mathrm{val}(d!)}{\mathrm{val}(p)}
 =\sum_{j\geq 1}\left\lfloor\frac{d}{p^j}\right\rfloor
 =\frac{d-s_p(d)}{p-1},
$$

where the last identity follows by summing the contribution of each digit. The subdivision preserves the sum of the digit sums, hence also $\beta$. For $N$ parts in total, all powers of $p$, one has

$$
\beta=\frac{N-\sum_i s_p(m_i)}{p-1}\,\mathrm{val}(p).
$$

Starting from the digit expansions of the $m_i$, one obtains every such collection of parts by repeatedly replacing $p^j$ by $p$ copies of $p^{j-1}$ for $j\geq1$. This follows by reversing ordinary carrying in each collection. Each replacement adds $\mathrm{val}(p)$ to $\beta$. Consequently, if $E_g(\xi)-ar\leq L\,\mathrm{val}(p)$ for a positive integer $L$, one need only test collections obtained in fewer than $L$ replacements, allowing arbitrary momenta on their parts.

### 9.2. Decomposing a value by momentum cells

The monomial test compares energies one tuple of momenta at a time. To turn such comparisons into queries, write each input as a sum indexed by cells of its momentum cone. A related decomposition in [23, Sections 10.2 and 10.4] gives each summand a reading above a prescribed threshold outside its own cell. Here a bound $\xi\cdot B-s<E_f(\xi)$ on just one cell will give a query at a shifted score on the corresponding witness, valid on the *whole* sector.

<!-- page 93 -->

The meet construction explains how this is possible. Asking for a witness $w$ with separate readings on $y-w$ and $w$ imposes their pointwise minimum on $y$. At each momentum it therefore suffices to bound one of the two profiles. We will also need to allow $s\le0$ on cells away from zero. For a summand $cw$ we can impose the query on $w$ at a shifted score $s+\mathrm{val}(c)>0$. We first compute the effect of $c$ on the minimum.

Here we write a profile in place of its probe. Let $F,G$ be profiles on one sector $I$ at floor $b$, and let $c$ be a nonzero scalar of the system with valuation $k\geq0$. The compound probe

$$
C(y)=\bigl(\exists w,\ F(y-cw),\ G(w)\bigr),
$$

with $w$ of the same type as $y$, equals the profile

$$
H(\xi)=\min\{F(\xi),G(\xi)+k/r\}\qquad(r>0). \tag{9.3}
$$

In fact $b\leq H\leq F$ ensures boundedness and reversion to the floor near zero. Its pull by $c$ is $\max\{b,H-k/r\}\leq G$ by Theorem 8.2. Since $H\leq F$, the maximality assertion of Proposition 4.27 gives $H\leq C$. Its length formula gives

$$
\begin{aligned}
 |C|_b
  &= |F|_b-D(c^*F\mid G)\\
  &= \int_{\Gamma_I\setminus\{0\}}
     \bigl(F-b-(F-k/r-G)_+\bigr)\,d\mu
   = |H|_b .
 \end{aligned}
$$

Here $G\geq b$ removes the floor from the positive part. The capacities are finite, so equality of lengths for these comparable probes proves (9.3).

**Lemma 9.7 (Decomposition).** Suppose a profile $f$ at floor $a$ is supplied on an $R$-value $x$ of type $I$. Partition $\Gamma_I$ into finitely many cells $C_0,\ldots,C_t$, with $C_0$ containing a neighborhood of zero. For each $C_j$ specify finitely many pairs $(B,s)$ of a point and a real number satisfying

$$
\xi\cdot B-s<E_f(\xi)\qquad(\xi\in C_j). \tag{9.4}
$$

For every sufficiently low real $b\leq a$, after attaching a supplied reading we have a decomposition

$$
x=\sum_{j=0}^t c_j w_j
$$

where each $c_j$ is a nonzero scalar of the system with valuation $k_j$ and each $w_j$ has type $I$ and is tapped at $b$. For each pair on $C_j$ we have $s+k_j>0$ and the query $Q_b(B,s+k_j)$ is supplied on $w_j$ throughout sector $I$.

*Proof.* Take $c_0=1$, since (9.4) at zero forces $s>0$. For $j>0$ choose $c_j$ a sufficiently high power of $p$ that $s+k_j>0$ for every pair on $C_j$. The sector lies strictly inside the upper semicircle, so $r$ is comparable to $\|\xi\|$ on $\Gamma_I$. Thus $r$ is bounded away from zero outside $C_0$. We can take $b$ so low that $b+k_j/r\leq a$ on every $C_j$ at positive radius.

Let $F_j$ be the join of $T_b$ and the queries $Q_b(B,s+k_j)$ for the pairs on $C_j$. Using their pointwise profiles, we have

$$
F_j(\xi)+k_j/r
 =\max\left(\{b+k_j/r\}\cup
     \{n'\cdot B-s/r : (B,s)\text{ specified on }C_j\}\right)
 \leq f(\xi)
$$

for $\xi\in C_j$ with $r>0$, by (9.4). Consider the probe with witnesses $w_1,\ldots,w_t$ and readings

$$
F_0\left(x-\sum_{j=1}^t c_j w_j\right),
 \qquad F_j(w_j)\quad(1\leq j\leq t).
$$

<!-- page 94 -->

The displayed arguments jointly determine the port and the witnesses. Iterating (9.3), starting with $F_0$, gives the profile $\min_{0\leq j\leq t}(F_j+k_j/r)$ for this probe. Indeed, nesting the existential constructions gives exactly the displayed readings, and compound probes respect equivalence by Section 4.6. At each nonzero momentum the term from its own cell bounds this minimum by $f$. Even after joining with $T_a$ the probe is therefore at most the profile $f$ at floor $a$, by the floor rule of Theorem 8.2. We may attach the probe as a supplied reading. Its occurrences give all the required readings on the witnesses and on the residual $w_0=x-\sum_{j=1}^t c_jw_j$. ∎

### 9.3. Proof of the monomial theorem

*Proof of Theorem 9.3.* Write $z=\prod_i x_i^{m_i}$. We already have a tap at $a$ on $z$ by computation on the floor taps. We first work with lower semicontinuous input profiles on the punctured cones, so that each $E_{f_i}$ is lower semicontinuous on the whole cone. We use this assumption to pass from one tuple of momenta to a product of neighborhoods. At the end we remove it using the defect formula. No continuity will be required of $g$.

*A local target.* Fix $\xi_*\in\Gamma_I$ of radius $r_*>0$ and a number $a<h<g(\xi_*)$. We will supply a profile on $z$ equal to $h$ in some relatively open neighborhood $U$ of $\xi_*$ bounded away from zero, and equal to $a$ elsewhere. The neighborhood need not lie in $\{g>h\}$.

To prove the local claim we seek one finite partition of each input cone as in Lemma 9.7. We must allow for every term that can arise when we expand $z$ after splitting the inputs. Thus, for every splitting $(d_{ij})$ of the exponents and every assignment of a cell $C_{ij}$ in the $i$th partition to each part, we want a common point $B$ and real scores $s_{ij}$ such that

$$
\begin{aligned}
\xi_{ij}\cdot B-s_{ij}&< E_{f_i}(\xi_{ij})
      &&(\xi_{ij}\in C_{ij}), \qquad \text{(9.5)} \\
\beta+\xi_*\cdot B-\sum_{i,j}d_{ij}s_{ij}&>r_*h. \qquad \text{(9.6)}
\end{aligned}
$$

The point can vary with the assignment and the splitting. Inequalities (9.5) will let us impose all the corresponding queries on the same decomposition. Inequality (9.6) will supply the required energy for each term of the expansion.

*One tuple of momenta.* Fix a splitting and momenta $\eta_{ij}\in\Gamma_{I_i}$. At those momenta (9.5) asks only that $s_{ij}$ exceed $\eta_{ij}\cdot B-E_{f_i}(\eta_{ij})$. Substituting these lower bounds in (9.6) shows that the scores exist precisely when

$$
\beta+\sum_{i,j}d_{ij}E_{f_i}(\eta_{ij})
   +\left(\xi_*-\sum_{i,j}d_{ij}\eta_{ij}\right)\cdot B>r_*h.
$$

If the vector in parentheses is nonzero, taking $B$ a sufficiently large positive multiple of that vector works. Only tuples whose weighted sum equals $\xi_*$ can constrain the target. For these tuples (9.1) and $h<g(\xi_*)$ give the strict inequality for every $B$. Choose the scores just above their lower bounds, retaining (9.6). Lower semicontinuity makes (9.5) valid in a neighborhood of each $\eta_{ij}$.

*A common finite partition.* To use compactness we first treat all tuples with at least one large radius. Write $M=\sum_i m_i$ and choose $R_0>M+r_*(h-a+1)$. For these tuples take $B=(a-1)e$, so $\xi\cdot B-E_{f_i}(\xi)\le -r$ on every cone. Assign score $1-R_0$ to one component in the tail $r>R_0$ and $1$ to every other component. These scores satisfy (9.5) on the entire tail for the chosen component and on the entire cone for each other component. Since $\sum d_{ij}s_{ij}\le M-R_0$, the left side of (9.6) is at least $r_*(a-1)-M+R_0>r_*h$. The negative score here explains the scalar shifts in Lemma 9.7.

<!-- page 95 -->

For each splitting the product neighborhoods constructed above cover the product of the truncated cones $0\le r\le R_0$. The cones are closed and $\|\xi\|$ is bounded by a sector-dependent multiple of $r$, so these products are compact. With the maximum of the Euclidean distances on the components, the finitely many covers have a common positive Lebesgue number. Partition each truncated cone into finitely many sets of smaller diameter, taking a small neighborhood of zero as the first cell and making a finite cover of the remainder disjoint by successive differences. Each product of such cells lies in one of the neighborhoods for its splitting. Add the tail of each cone as a final cell. We can now select one point and list of scores for every splitting and assignment of cells.

The left side of (9.6) is affine in the target momentum and the right side is linear in it. There are only finitely many strict inequalities. Hence we can take a single neighborhood $U$ of $\xi_*$ bounded away from zero such that all these choices satisfy

$$
\beta+\xi\cdot B-\sum_{i,j} d_{ij}s_{ij}>rh
 \qquad(\xi\in U). \tag{9.7}
$$

*Expanding the monomial.* Apply Lemma 9.7 to the inputs at a common sufficiently low floor $b$, including all the pairs just selected. Each cell carries only finitely many pairs because the partitions and the lists of splittings are finite. Write $\mathcal C_i$ for the partition of the $i$th cone. After the supplied attachments we have

$$
x_i=\sum_{C\in\mathcal C_i} c_{i,C}w_{i,C}.
$$

In one term of the multinomial expansion of $z$, list the cells used for $x_i$ as $C_{ij}$ with positive multiplicities $d_{ij}$. Abbreviate $c_{i,C_{ij}},w_{i,C_{ij}}$ to $c_{ij},w_{ij}$ and put $k_{ij}=\mathrm{val}(c_{ij})$. This term is $cw$, where

$$
c=\left(\prod_i\frac{m_i!}{\prod_j d_{ij}!}\right)
        \prod_{i,j}c_{ij}^{d_{ij}},
 \qquad w=\prod_{i,j}w_{ij}^{d_{ij}} .
$$

Choose the point and scores associated to these multiplicities and cells. The query $Q_b(B,s_{ij}+k_{ij})$ is supplied on each $w_{ij}$. By Proposition 7.9(iii), on $w$ we obtain the query $Q_b(B,S)$ with

$$
S=\sum_{i,j}d_{ij}(s_{ij}+k_{ij})>0.
$$

Repeated inputs are permitted by the copying rule of Section 7.1. The score shifts from the decomposition cancel against the same shifts in the scalar valuation $K=\mathrm{val}(c)=\beta+\sum_{i,j}d_{ij}k_{ij}$. In fact on $U$ the query energy is at least

$$
\xi\cdot B-S
 =\beta+\xi\cdot B-\sum_{i,j}d_{ij}s_{ij}-K>rh-K
$$

by (9.7). Thus the query dominates the pull by $c$ of the profile equal to $h$ on $U$ and $b$ elsewhere. Indeed the pull has value $\max\{b,h-K/r\}$ on $U$ and $b$ off $U$ by Theorem 8.2. Since $w$ is tapped at $b$, the summand $cw$ has the reading of height $h$ on $U$ and floor $b$ elsewhere.

The same profile is supplied on every summand. Addition gives it on $z$, where the original tap at $a$ lets us raise the floor to $a$. The cut rule of Section 4.3 removes the supplied attachments, since $z$ uses only the original variables. This proves the local claim.

*Recovering the target profile.* For each rational $h>a$, second countability gives a countable selection of the neighborhoods above covering $\{g>h\}$. Replace each associated profile by its minimum with $g$. This only weakens the reading, so all these profiles are still supplied on $z$. Enumerate the profiles from all rational levels together. Their finite maxima, starting with the floor, can be taken in a sequence increasing pointwise to $g$. Since $g-a$ is integrable for $\mu$, dominated convergence gives convergence in the probe metric of Theorem 8.2. Supply is closed in this metric by Section 5.6.

<!-- page 96 -->

*Measurable inputs.* For any $\delta>0$ we can choose lower semicontinuous majorants $F_i\geq f_i$ at the same floor with $\sum_i\int_{\Gamma_{I_i}\setminus\{0\}}(F_i-f_i)\,d\mu<\delta$. Indeed, for each input the set where $f_i>a$ lies in a region $r>\rho_i$ with $\rho_i>0$ and finite measure by Section 7.7. Round the values there upward to a finite mesh, keeping the floor fixed. Enlarge each above-floor level set of the rounded function to a relatively open set in $r>\rho_i$ with arbitrarily small additional measure, by outer regularity. Take the maximum of the corresponding heights on these open sets and the floor everywhere. This is lower semicontinuous, and the rounding and enlargement errors can each be made arbitrarily small in integral.

The majorants preserve (9.1). In any extension of the original context the increment of attaching their readings on the $x_i$ is at most the sum of the defects relative to the supplied $f_i$, hence less than $\delta$ by Section 4.4 and Theorem 8.2. After these attachments $g$ is supplied on $z$ by the result just proved. Comparing the two orders of attachment as in Section 4.5 shows that attaching $g$ on $z$ alone has increment less than $\delta$ in the given extension. As $\delta$ is arbitrary, this increment vanishes in every extension, which proves supply. ∎

## 10. Windows and the logarithmic circle of a finite field

Let $q$ be a positive power of $p$. The interval $[L,qL)$, $L>0$, has logarithmic length $\log q$, the entropy of a uniform label in $\mathbb F_q$. At small radii the capacity measure approaches a translation-invariant measure in $\log r$. After rescaling we shall show that reading a constant temperature on this interval is equivalent to tapping a residue label at that temperature. Every smaller window on a fresh label then attains its full capacity.

The period $\log q$ comes from $x^q=x$ in the field. Corollary 9.5 moves a reading forward by $\log q$ in logarithmic radius on passing from $x$ to $x^q$, provided the target excess energy is at most $\mathrm{val}(p)$. To recover a tap at *any* height we raise the temperature in small steps, each within this bound. We can also make the steps small enough to allow arbitrary lifts of the field elements.

To combine readings from several periods under the field operations, we will choose lifts that respect these operations modulo $pR$. At sufficiently low excess energy the readings descend to this quotient. On the field the joint reading then takes the maximum height along each orbit of dilation by $q$. Section 14 uses both the single-period and the periodic formulas to compare products in $R$ and in $\mathbb F_q$.

### 10.1. Rescaling the momentum

Fix a vertical $e$ and a prime $p$. By Lemma 7.15, the density of the capacity measure relative to $d\omega(n)\,dr/r$ tends to one at small radii. To study this range we use the iterated limit of Section 5.6. We keep the precision limit that gave the Bose law and introduce a second index to bring a fixed range of radii towards zero.

**Definition 10.1 (Rescaled limit system and rescaled valuation).** For each positive integer $b$, the *rescaling index*, take a local limit system as in Section 7.4, with scale $\lambda_b>0$ at $p$. We require $b\lambda_b$ to remain bounded. First take the inner limit in the precision $N$, then the outer ultralimit in $b$ (Definition 5.13). All limits in $b$ below use this convention unless stated otherwise. We call the resulting setting a *rescaled limit system*. We continue to write $R$ for the sequence of rings. A scalar $c$ of this system is a sequence of scalars $c_b$ of the inner systems. Its *rescaled valuation* is

$$
k(c)=\lim_b b\,\mathrm{val}(c_b)\in[0,+\infty].
$$

<!-- page 97 -->

Keep the sectors fixed. For a direction $n$ in a sector $I$ put $n'=n/(n\cdot e)$ as before. Write $\xi=rn'$ for the new momentum, so that the old momentum is $\xi/b$. In these coordinates the capacity measure at index $b$ and its limit on compact intervals of positive radii are

$$
d\mu_b(\xi)=\phi(\|\xi\|/b)\,d\mu_*(\xi),
 \qquad d\mu_*(\xi)=d\omega(n)\,\frac{dr}{r}.
$$

Indeed the old radius is $r/b$ and $d(r/b)/(r/b)=dr/r$. Points stay fixed, while scores and valuations in the momentum formulas must be multiplied by $b$. For example, the query $Q_a(B,s/b)$ at fixed $b$ has profile

$$
a\vee(n'\cdot B-s/r).
$$

This profile can stay above the floor as $r\to\infty$. At fixed $b$ the tail has finite $\mu_b$-measure by Lemma 7.15, whereas every radial tail has infinite $\mu_*$-measure. We therefore restrict the profiles used in the outer limit.

**Definition 10.2 (Window and window probe).** A *window* on $I$ at floor $a\in\mathbb R$ is a bounded measurable function $f(\xi)\ge a$ equal to $a$ outside some range $l\le r\le u$ with $0<l<u<\infty$. The window probe $\mathcal W_a[f]$ on $R$ is obtained by using this same profile in the new coordinates at every $b$.

In each inner system choose a representative of the probe given by Theorem 8.2. Any two choices have zero distance there, hence also in the iterated limit by Definition 5.13.

**Theorem 10.3 (Window rules).** In a rescaled limit system let $f,g$ be windows on a sector $I$ at floor $a$. The probe $\mathcal W_a[f]$ lies above $T_a$, and

$$
\begin{aligned}
|\mathcal W_a[f]|_a&=\int(f-a)\,d\mu_*,\\
 D(\mathcal W_a[g]\mid\mathcal W_a[f])&=\int(g-f)_+\,d\mu_*.
\end{aligned}
$$

Joins and meets correspond to maxima and minima. Restriction to sectors restricts the profile, and translation by $te$ adds $t$ to the floor and the profile. For $h\ge a$ and a scalar $c$ of the system we have

$$
\begin{aligned}
\mathcal W_a[f]\vee T_h&=\mathcal W_h[f\vee h],\\
 c^*\mathcal W_a[f]&=\mathcal W_a[a\vee(f-k(c)/r)] .
\end{aligned}
$$

An infinite valuation gives the floor probe in the second formula. The first gives $\mathcal W_a[f]\le T_h$ if $f\le h$.

The product rule of Corollary 9.4, including its consequence for gates, holds for windows with the pointwise representative convention of Section 9.1. If $b\lambda_b=\kappa>0$ is fixed, the Frobenius rule holds with $\mathrm{val}(p)$ replaced by $\kappa\log p$. In particular, for a positive power $q$ of $p$ and a window $g$ satisfying

$$
r(g(\xi)-a)\le \kappa\log p,
$$

supply of the window with profile $g(q\xi)$ on an $R$-value $x$ of type $I$ implies supply of $g$ on $x^q$.

<!-- page 98 -->

*Proof.* On a fixed sector $n\cdot e$ is bounded away from zero. Hence on every compact radial range in $(0,\infty)$ the density of $\mu_b$ relative to $\mu_*$ tends uniformly to $1$ by Lemma 7.15. The range has finite $\mu_*$-measure. This proves the integral formulas from Theorem 8.2 and gives the same lattice, restriction and translation identities in the limit. For the scalar rule the inner profile uses $k_b=b\,\mathrm{val}(c_b)$. On $[l,u]$ the two clipped profiles differ by at most $|k_b-k(c)|/l$ when the valuations are finite. If $k(c)=+\infty$, the inner pull is just the floor for an outer-large set of $b$, since $u\sup(f-a)$ is finite. The case $c_b=0$ follows directly from the definition of pull. The integrated distances therefore tend to zero.

For multiplication, a decomposition $\xi=\sum_i\xi_i$ becomes $\xi/b=\sum_i\xi_i/b$ in the inner system. Each energy in (9.2) is then divided by $b$, so the inequality is unchanged. The Frobenius condition there reads $(r/b)(g(\xi)-a)\le\lambda_b\log p$, as required. We use pointwise representatives in these inequalities as in Section 9.1. Given supplies in the iterated limit, first attach representatives of the finitely many input readings. Their occurrences give supply in each inner system, so the rules there give the desired output supply. This passes to the iterated limit by Section 5.6. The cut rule removes the input attachments. The gate assertion now follows from the product rule and the same sector restriction as in Section 9.1. ∎

### 10.2. Reading a residue label from one period

**Definition 10.4 (Residue labels).** Let $q$ be a fixed positive power of $p$. At each $b$ choose $q$ locally integral elements of $\overline{\mathbb Q}$ representing the elements of the residue subfield $\mathbb F_q$ of the residue field of $\overline{\mathbb Q}$, one per element. We call them *residue labels*.

To see that the subfield exists, first note that the residue field is algebraic over $\mathbb F_p$. For a locally integral algebraic number, a primitive integral polynomial vanishing at it reduces to a nonzero polynomial vanishing at its residue. The residue field is algebraically closed as well. Lift a monic polynomial to the valuation ring, factor it over $\overline{\mathbb Q}$ and reduce the factorization, using the integrality of every root. Thus there is a unique subfield of order $q$. The labels are distinct in $R$ for all sufficiently large inner indices. They need not be multiplicative representatives. In this subsection we need only $\lambda_b>0$ at each $b$ and the boundedness of $b\lambda_b$.

**Definition 10.5 (Band and rectangular window).** A $q$-band is a radial interval $[L,qL)$, $L>0$, with all directions of the sector understood. A rectangle of height $h\ge a$ on a measurable set in a compact range of positive radii has profile $h$ there and $a$ elsewhere.

A $q$-band has measure $\omega(I)\log q$. By Theorem 10.3 the capacity of its rectangle is $(h-a)\omega(I)\log q$, the increment for raising a fresh $q$-valued tap from $a$ to $h$. We show that the rectangle supplies the tap, even if the label depends on other variables.

The same argument allows the interval to vary with direction, as will be useful in Section 14. More generally, we can choose one representative per orbit of dilation by $q$. Here and below, a condition holds on almost every orbit if it holds on the orbits of $\mu_*$-almost all points of one $q$-band, equivalently of any $q$-band by dilation invariance.

The Frobenius read of [23, Section 7.7] recovers a prime-field label from a compact set of positive frequencies meeting every orbit of dilation by the prime, with pressure error bounded by a constant times the reciprocal scale. Section 8.1 of [23] gives equality of the limiting probe increment and the cost of a copy when the profile is bounded by the required height and reaches it throughout a polygonal shell whose inner radius can vary with direction. We use the same dilation and Vandermonde argument for fields of prime power order, controlling the errors in lifting Frobenius to characteristic zero.

<!-- page 99 -->

**Theorem 10.6 (Residue saturation).** Fix a power $q$ of $p$ as in Definition 10.4. In any rescaled limit system take a sector $I$, a floor $a$, and a $q$-band $S$. The following assertions also hold if $S$ is any measurable set in a compact radial range meeting almost every orbit $\{q^j\xi:j\in\mathbb Z\}$ in the sector exactly once.

(i) On an $R$-value of type $I$ taking values in the residue labels, reading the rectangle of height $h\ge a$ on $S$ is equivalent to tapping the value at $h$.

(ii) On a fresh variable of sector $I$ ranging over the labels with only its tap at $a$, a window $f$ at floor $a$ equal to $a$ off $S$ has increment $\int_S(f-a)\,d\mu_*$.

*Proof.* The tap at $h$ supplies the rectangle by the floor rule. For the converse let $x$ be the label value. At $h=a$ the rectangle is the floor tap itself, so suppose $h>a$. Attach the rectangle of height $h$ on $S$. Fix $b$ and work in an arbitrary extension of this inner context.

For a prescribed radius $D$ we will use Frobenius to extend the reading up to $D$. As $D$ increases, the energy bound forces us to divide the rise from $a$ to $h$ into ever smaller steps. The key is to bound the cost of each step in proportion to its height, so that the number of steps drops out of the total.

**The effect of a single rise in temperature.** For $S=[L,qL)$ put $A=L$. For a general set $S$ take $A>\sup_{\xi\in S}r$. Fix an integer $d\ge1$ and put $D=q^d A$. The annulus $A\le r<D$ is covered up to a null set by finitely many dilates $q^j S$ with $j\ge0$. For a band one uses $0\le j<d$. In general, almost every point of the annulus has an orbit representative in $S$ at a smaller radius, and the positive lower bound for radii in $S$ bounds the required $j$.

Suppose we already have a tap on $x$ at $t\in[a,h)$. For sufficiently small $\eta>0$ with $t+\eta\le h$ we claim that raising this tap to $t+\eta$ has increment at most

$$
\eta\,\mu_b\{r\ge D\}+(q-1)\eta A/b , \tag{10.1}
$$

where the measure is taken on the sector $I$. To obtain the tap from the Vandermonde estimate of Proposition 7.9(iv) we will use the query with floor $t$, point $(t+\eta)e$ and score $\eta A/b$. Its profile in the rescaled coordinates is

$$
t\vee(t+\eta-\eta A/r).
$$

It equals the floor below $A$. We will use Frobenius to supply the query up to $D$, as in Figure 10.1. This leaves only the tail of the query and the Vandermonde bound, the two terms in (10.1).

![Figure 10.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-10.1.png)

**Figure 10.1.** One increment for $q=2$ and $D=q^3 A$. The three rectangles obtained from the initial band cover the query curve up to $\log D$. The curve continues for all $r\ge D$ and approaches $t+\eta$. The tail contributes at most $\eta\,\mu_b\{r\ge D\}$.

<!-- page 100 -->

**Propagation to larger radii.** Each label satisfies $x^q=x$ in the residue field. At the fixed index $b$ choose a nonzero scalar $\tau$ of positive valuation in the inner system such that all differences $x^q-x$ on the finite list of labels are divisible by $\tau$ in the local valuation ring. A sufficiently high root of $p$ will do. Since $X^q-X$ divides $X^{q^j}-X$ in $\mathbb Z[X]$, we also have

$$
x^{q^j}-x=\tau w_j,\qquad j\ge1 .
$$

We take the quotients in $\overline{\mathbb Q}$ before reduction to $R$. Each $w_j$ is a function of $x$ and so is tapped at $t$. Choose $\eta$ small enough that

$$
D\eta\le \min\{b\,\mathrm{val}(p),b\,\mathrm{val}(\tau)\}. \tag{10.2}
$$

This bound is uniform in $t$ and the inner precision index. It may depend on both $b$ and $d$. Thus even if $b\lambda_b$ tends to zero, at each fixed $b,d$ we can still take a positive step.

Join the original rectangle with $T_t$ and lower its height on $S$ to $t+\eta$. This supplies the rectangle on $S$ at floor $t$. For the portion $q^j S\cap\{A\le r<D\}$ let $g$ be the rectangle of these same temperatures. For $j>0$ its profile $g(q^j\xi)$ exceeds the floor only in $S$, so it is supplied on $x$. At the inner radius $r/b$ the excess energy of $g$ is at most $D\eta/b$. Thus (10.2) lets us apply Corollary 9.5 with the power $q^j$ to obtain $g$ on $x^{q^j}$. The same bound makes the pull of $g$ by $\tau$ the floor, so the tap on $w_j$ supplies $g$ on $\tau w_j$. Subtraction gives $g$ on $x$. For $j=0$ this is already available. Taking the finite join gives the rectangle on $A\le r<D$, since $\mu_b$ and $\mu_*$ have the same null sets there.

**Recovering the tap and taking the limits.** The query exceeds the supplied profile by at most $\eta$ on $r\ge D$ and nowhere else. Thus attaching it has increment at most $\eta\mu_b\{r\ge D\}$ by Theorem 8.2 and Proposition 4.13. The lift to the given labels is a function of $x$, hence tapped at $t$, and the labels have pairwise distinct residues. We can use the Vandermonde matrix on all $q$ labels even if $x$ takes only some of them. With the query attached, Proposition 7.9(iv) gives the tap at $t+\eta$ for at most $(q-1)\eta A/b$ more. The tap alone costs at most this joint increment by Section 4.5, proving (10.1).

Starting with the floor tap from the original rectangle, divide $[a,h]$ into equal increments satisfying (10.2) and apply this step successively. Since (10.1) is linear in $\eta$, the bounds sum to the same expression with $\eta$ replaced by $h-a$. By nonnegativity the final tap alone contributes at most

$$
(h-a)\left(\mu_b\{r\ge D\}+(q-1)A/b\right).
$$

The cost of the final tap given the original rectangle is independent of $d$. We can therefore let $d\to\infty$ at fixed $b$, even though the number of intermediate taps depends on $d$. The tail for $\mu_b$ tends to zero by Lemma 7.15, whereas the tail for $\mu_*$ would be infinite. The remaining bound $(h-a)(q-1)A/b$ holds in every extension with the rectangle attached, and tends to zero as $b\to\infty$. By Section 5.6 the tap is therefore supplied after the attachment, proving (i).

For (ii), $\mu_*(S)=\omega(I)\log q$ by partitioning $S$ among the translates of a band in logarithmic radius and translating the pieces back. On the fresh variable, the tap increment is $(h-a)\omega(I)\log q$ by Section 3.3, exactly the rectangle's capacity. Its deficit is therefore zero by (i). Every window in the statement lies below such a rectangle with the same floor, so its deficit is zero by Section 4.5. ∎

In particular, a window supported above its floor on a set meeting almost every orbit *at most* once also attains its full capacity on fresh labels. Indeed, if $S$ is its above-floor set and $B$ is a $q$-band, adjoin $B\setminus\bigcup_{j\in\mathbb Z}q^jS$ to $S$ and use Theorem 10.6(ii). Moreover, if $x$ is such a fresh label and $y$ is an old $R$-value of the same type tapped at the floor, the same window on $x+y$ still has increment equal to its capacity. Decoupling in Section 4.4 gives the lower bound from $x$, and the floor tap gives the upper bound.

<!-- page 101 -->

### 10.3. Quotients and finite-field windows

Theorem 10.6 allows arbitrary lifts of the labels. To combine readings under field addition we want to replace a sum of lifts by a lift of the sum. We will arrange that their difference belongs to $pR$ and that on floor-tapped arguments the reading depends only on the image in $R/pR$. First we give the general criterion for a probe to descend to a quotient. All pulls in this subsection are at a common floor $a$ on a common sector, as in Section 4.7.

**Definition 10.7 (Descent of a probe).** Let $\alpha:X\to Y$ be a surjective homomorphism of finite abelian groups, or a sequence of such homomorphisms on a large set in the limiting setting. A probe $F$ above the floor on $X$ descends to $Y$ if $F=\alpha^*G$ for a probe $G$ above that floor with the same sector. Equality is equality of probe classes in the sense of Definition 4.15 or, in the limit, Definition 5.10.

**Lemma 10.8 (Descent of probes).** In the limit calculus let $\alpha:X\to Y$ be a sequence of homomorphisms, surjective on a large set of indices. On probes above the floor $T_a$, pull by $\alpha$ preserves capacities and defects and reflects order. Suppose $T_a\le F\le T_h$ on $X$, with $h\ge a$. Then $F=\alpha^*G$ for a unique $G$ on $Y$ between the same taps if and only if $F$ is supplied on every floor-tapped kernel value of the given type in every context.

*Proof.* Compute the capacity of $\alpha^*G$ on a fresh $X$-variable $x$ tapped at $a$. At each index where $\alpha$ is surjective, choose a set-theoretic section $s$ and reindex $x=s(y)+z$ using independent variables in $Y$ and $\ker\alpha$. This is allowed by Section 3.6. The floor tap becomes equivalent to the two floor taps. The $z$-variable is independent of the reading on $\alpha x=y$, so its value cancels in the increment. This proves capacity preservation. Since pull preserves joins, it also preserves defects and hence reflects order.

A pulled probe is supplied on the indicated kernel values because their image is zero. Conversely suppose the kernel condition holds. Given a floor tap on $x$ and a tap at $h$ on $\alpha x$, we can tap $s(\alpha x)$ at $h$. Thus $F$ is supplied on this lift, and also on $x-s(\alpha x)$ by the kernel condition. Addition gives $F$ on $x$, so $F\le\alpha^*T_h$. Since pull preserves the capacity of $T_h$, Lemma 4.28 identifies the interval $[T_a,T_h]$ on $Y$ with $[T_a,\alpha^*T_h]$ on $X$. This gives existence and uniqueness. ∎

**Field operations modulo $pR$.** For the rest of this section fix $b\lambda_b=\kappa>0$, so $k(p)=\kappa\log p$. Use compatible identifications of the finite fields of characteristic $p$ with residue subfields at every $b$, as in Definition 10.4.

**Definition 10.9 (Teichmüller lift of a residue).** For $z\in\mathbb F_q$ take $\widetilde z$ to be the root of $X^q-X$ in $\overline{\mathbb Q}$ with residue $z$ at the chosen place.

The roots are zero and the $(q-1)$st roots of unity. Their residues are distinct by separability of the reduction, proving existence and uniqueness.

The lifts are multiplicative. For additivity modulo $pR$, equality in the residue field alone is insufficient, since positive valuation can be smaller than $\mathrm{val}(p)$. Put $\delta=\widetilde x+\widetilde y-\widetilde{x+y}$. In the local valuation ring we have $\delta^q-\delta\equiv0\pmod p$ by the Frobenius identity modulo $p$. Since $\delta$ has positive valuation, $1-\delta^{q-1}$ is a unit, so $\delta/p$ is locally integral and is a scalar of the system. This proves additivity modulo $pR$. The distinct residues give injectivity, so the lifts induce a ring embedding $\mathbb F_q\hookrightarrow R/pR$. These verifications involve only finitely many scalars at fixed $q$ and $b$, so they hold for all sufficiently large inner indices.

<!-- page 102 -->

**Corollary 10.10 (Descent of windows).** Fix $b\lambda_b=\kappa>0$. For $L$ a positive integer, a window $f$ at floor $a$ descends to $R/p^L R$ whenever

$$
r(f(\xi)-a)\le Lk(p) . \tag{10.3}
$$

The descended probe commutes with sector restriction and is bounded above by $T_h$ whenever $f\le h$. For $L=1$ we may pull it further to $\mathbb F_q$. On a floor-tapped field value its reading is equivalent to the original window reading on the Teichmüller lift, or on any floor-tapped lift of the same type and image in $R/pR$.

*Proof.* Every floor-tapped kernel value can be written $p^L w$ with $w$ tapped at the floor, by choosing a preimage as a function of the value. The scalar rule and (10.3) reduce the pull to the floor. Apply Lemma 10.8, using the upper tap bound of Theorem 10.3. Restriction commutes with pull, hence with descent by uniqueness. Pulling a tap gives a probe bounded above by the same tap on the source. The assertion on lifts follows from the definition of pull on floor-tapped arguments. ∎

**Combining periods.** Frobenius lets a reading on a $q$-band $B$ supply the same heights on $q^j B$ for $j\ge1$, provided the dilated window still meets the energy bound. For a fresh field variable the two readings have equal increments by Theorem 10.6. This will make the implication reversible, allowing us to bring all the readings down to a single band and take their pointwise maximum.

**Definition 10.11 (Finite-field probe and periodic maximum).** For a window satisfying (10.3) with $L=1$, let $P_f$ be the pull to $\mathbb F_q$ of its descent to $R/pR$ along the embedding above. The *periodic maximum* of $f$ is the function

$$
f^\circ(\xi)=\max_{j\in\mathbb Z} f(q^j\xi).
$$

The maximum is periodic in $\log r$ with period $\log q$. On any one $q$-band only finitely many of the functions can exceed the floor.

**Theorem 10.12 (Finite-field profiles).** Fix $b\lambda_b=\kappa>0$. Let $f,g$ be windows on $I$ at the same floor $a$ satisfying (10.3) with $L=1$. For their probes on $\mathbb F_q$ and any $q$-band $B$, we have

$$
|P_f|_a=\int_B(f^\circ-a)\,d\mu_*,
 \qquad
 D(P_g\mid P_f)=\int_B(g^\circ-f^\circ)_+\,d\mu_*.
$$

In particular, the probe depends exactly on the periodic maximum up to equality almost everywhere.

*Proof.* Both integrals are independent of the band by periodicity. Take $B$ sufficiently low that $f$ and $g$ equal $a$ below $B$. Split $f$ as the maximum of windows $f_j$ obtained by retaining it on $q^jB$ and setting it to $a$ elsewhere, using finitely many $j\ge0$. Descent preserves joins by Lemma 10.8 since pull preserves joins and reflects order. Pull to the field also preserves joins. Thus $P_f$ is the join of the $P_{f_j}$.

The window $u_j(\xi)=f_j(q^j\xi)$ is supported above the floor on $B$. Its excess energy is $q^{-j}$ times that of $f_j$ at $q^j\xi$, so (10.3) still holds. Supply of $P_{u_j}$ on a field value gives its floor tap and hence the floor tap of its Teichmüller lift. By Corollary 10.10 we also obtain $u_j$ on the lift. For $j>0$, Theorem 10.3 gives $f_j$ on its $q^j$th power, which equals the lift itself. Applying Corollary 10.10 again gives $P_{f_j}\le P_{u_j}$.

To pass from this implication to equality we use saturation. On a fresh field variable these two probes have increments equal to their respective window capacities by Theorem 10.6. The capacities agree by dilation invariance of $\mu_*$. Comparable probes of equal capacity coincide, so $P_{f_j}=P_{u_j}$, also trivially for $j=0$. Taking the join now gives a single window on $B$ with profile $f^\circ$ there. Theorem 10.6 gives the capacity formula. Apply it to $f\vee g$ and subtract the capacity of $P_f$ to obtain the defect formula. ∎

<!-- page 103 -->

For example, take a constant height $h>a$ on two consecutive $q$-bands and the floor elsewhere, with the bands low enough for (10.3) at $L=1$. The capacity on $R$ is $2(h-a)\omega(I)\log q$. On $\mathbb F_q$ the two readings coincide and the capacity is $(h-a)\omega(I)\log q$. More generally, any bounded measurable profile above $a$ on the circle $\mathbb R/(\log q)\mathbb Z$ of logarithmic radii, possibly depending on $n$, can be used on $\mathbb F_q$. Place one copy on a band sufficiently low for (10.3) with $L=1$, using the floor elsewhere. The choice of band has no effect on the probe.

## 11. Realizing a window by a polynomial tensor

The window probes of Section 10.1 are constructed one prime at a time. To apply the adelic comparison of Proposition 3.21 we need a polynomial tensor common to all the places under consideration. We will realize a family of windows by such tensors and compute their contribution to the cone value in each local limit system. For linear forms we will then return to the adelic comparison to compute a limit of geometric values.

A query sent to $T$ at score $A/b$ gives the temperature $T-A/r$ clipped from below at the floor. This temperature increases with the radius, so we still need an upper cutoff in radius. We perturb the input by a fresh variable tapped at $-T$, with a multiplier of valuation $B/b$. The tap lets us remove the perturbation up to temperature $-T+B/r$. The smaller of the two temperatures gives the desired reading.

**Definition 11.1 (Tent window).** On a sector $I$, for $T>0$, $-T<a<T$ and $A,B>0$, the tent with floor $a$ and scores $A,B$ is the radial window

$$
f(r)=\max\{a,\min(T-A/r,-T+B/r)\}.
$$

The tent rises above its floor only where $A/(T-a)<r<B/(T+a)$. If this interval is empty, only the floor tap remains. We shall show that the rest of the query contributes exactly as much as sending powers of the fresh variable alone at score $(A+B)/b$. This term is independent of the input, so it cancels when comparing two inputs.

### 11.1. The sensor and its contribution

The sensors of OpenAI [23, Section 11.1] use an auxiliary variable to give a reading with profile the minimum of two piecewise linear functions. The pressure of the sensor at zero input is subtracted. Here we realize the two slopes by a single alphabet and a polynomial that work at several finite places at once. Fix a finite nonempty set $\mathcal P$ of rational primes. We need the fresh variable to have many distinct residues at each of these primes and to take unit values everywhere. We give it a separate slot for each prime and multiply the slot values together.

**Definition 11.2 (Sensor alphabet).** For each positive integer $b$ and each $p\in\mathcal P$ choose a power $m_p$ of $p$ with

$$
b^2\le m_p\le p b^2,\qquad m_p\ge 2.
$$

The $p$-th slot has $m_p$ symbols. Assign to $m_p-1$ of them the distinct $(m_p-1)$-st roots of unity and to the last an additional copy of $1$. Let $\Lambda_b$ be the product of these alphabets. The numerical value of $w\in\Lambda_b$ is the product of its slot values. We use the same letter $w$ for this number, but a tap of $w$ always records the entire tuple, distinguishing even the two copies of $1$.

<!-- page 104 -->

All the numbers used in this alphabet have modulus one at every place. The extra copy will let us compare a slot with the full residue field of size $m_p$ while adding little entropy.

**Definition 11.3 (Sensor).** Fix a sector $I$, a temperature $T>0$ and scores $A,B>0$. At each index $b$, work in the valued coefficient field at the given prime. Take assignment-independent scalars $u,d$ of inner valuations $A/b,B/b$, respectively, and two functions $x,c$ on the assignments with values in that field (usually $c=1$). Make the following extension, called a *sensor*. Introduce a fresh variable $w$ of sector $I$ ranging over $\Lambda_b$, tap it at $-T$, and add one leg at $T$ with entries

$$
\bigl(u(x+dcw)\bigr)^i,\qquad 0\le i<b^2. \tag{11.1}
$$

We call $w$ the seed of the sensor. The change in cone value is the value after adjoining the sensor, including its seed tap, minus the initial value.

For the adelic comparison fix the same assignments and separating taps at every place, with $x,c$ fixed algebraic integer functions of these assignments. Taking $u,d$ as formal indeterminates gives the common polynomial expansion

$$
u^i\sum_{j=0}^i \binom ij x^{i-j}c^j w^j d^j .
$$

Each coefficient is integral at every finite place, and for fixed $x,c$ the degrees in $u,d$ are each at most $b^2-1$. At each finite stage one number field contains the input values and all the roots of unity in the alphabet. At a chosen place we can give $u,d$ the Gauss weights $A/b,B/b$ and include $d$ among the generators in Definition 7.7. This provides the required multipliers for the local calculation. The tensor uses the whole alphabet at every place. The choice of which slot to examine will enter only in the proof. The local calculation below also applies to $x,c$ chosen separately at each place.

**Definition 11.4 (Sensor baseline).** Use rescaled coordinates $\xi=r n'$ and the measures $\mu_b,\mu_*$ of Section 10.1. All momentum integrals in this section are over the sector $I$ unless otherwise specified. For $D>0$ put

$$
\begin{aligned}
S_b(I,T,D)&=\int(2T-D/r)_+\,d\mu_b, \qquad \text{(11.2)} \\
\beta_b(I,T,D)&=-T\omega(I)\log|\Lambda_b|+S_b(I,T,D). \qquad \text{(11.3)}
\end{aligned}
$$

We call $\beta_b$ the *baseline*.

The first term is the cone value of the isolated seed tap at $-T$ by (3.2). It is negative. The second is the capacity of a query from $-T$ to $T$ at score $D/b$. Both terms may grow in absolute value with $b$. We retain their sum as a sequence, taking differences before passage to limits as in Section 5.5.

**Theorem 11.5 (Change in cone value due to a sensor).** Work in a rescaled limit system at any $p\in\mathcal P$. Use the sensor of Definition 11.3 with fixed $I,T,A,B$, multipliers $u,d$ of valuations $A/b,B/b$ and $d$ a scalar of the system. Suppose $x,c$ have type $I$, are locally integral with reductions in $R$, and are tapped at a fixed temperature $a$ with $-T<a<T$. Assume $c$ has valuation zero on every assignment. In the final ordered space of Definition 5.13, the change from (11.1), including the seed tap, is

$$
\beta_b(I,T,A+B)
 +c_{\mathcal C}\bigl(\mathcal W_a[f](\bar x)\bigr),
 \qquad
 f(\xi)=a\vee\min\{T-A/r,-T+B/r\},
$$

<!-- page 105 -->

where $\bar x$ is the reduction of $x$ in $R$. The second term is the reading increment in the initial context $\mathcal C$.

At a fixed $b$ consider the two profiles at floor $-T$

$$
Q=(-T)\vee(T-A/r),\qquad F=Q\wedge(-T+B/r).
$$

The query on $x+dcw$ has profile $Q$. We will recover $F$ on $x$ by subtracting the perturbation, then use the tap at $a$ to obtain $f=a\vee F$. Figure 11.1 shows how the gap $Q-F$ accounts for the rest of the query.

![Figure 11.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-11.1.png)

**Figure 11.1.** The two slopes of the sensor, shown for a nonempty band. The vertical gap $Q-F$ integrates against $\mu_b$ to give the query term of the baseline. The tent height $f-a$ integrates against $\mu_*$ to give the window capacity.

### 11.2. Separating the tent from the seed

The integral of $Q-F$ bounds the additional increment after the tent reading. For a matching lower bound we will move the taps of $x,c$ up to $T$. There we can undo the affine change $udw\mapsto ux+c(udw)$, leaving powers of the seed alone. The following estimate, proved just after the theorem, shows that the seed attains the query capacity in the limit.

Recall from Definition 7.2 that $b_d(z)=-d\log(1-e^{-z/d})$ for $d,z>0$.

**Lemma 11.6 (Capacity on the seed alphabet).** At a prime $p\in\mathcal P$ take the context consisting of $w\in\Lambda_b$ of type $I$ with its tap at $-T$. Write $C$ for the increment at fixed $b$ from sending all powers of its numerical value to $T$ at score $D/b$ for fixed $D>0$. Let $m=m_p$ and $H_{\rm bin}(t)=-t\log t-(1-t)\log(1-t)$. Then

$$
0\le S_b(I,T,D)-C
 \le b_{2T}(mD/b)+2T\omega(I)H_{\rm bin}(1/m).
$$

In particular the increment equals $S_b(I,T,D)$ in the final ordered space.

*Proof of Theorem 11.5.* *Passage to a query.* First attach explicit taps of $x,c$ at $a$. These are supplied in the final calculus, so they have zero increment there both before and after the sensor, and also in the presence of the tent. We retain them throughout to make computations in the inner systems as in Section 5.6.

<!-- page 106 -->

Now add $w$ with its tap. By products this accounts for the first term of (11.3). At each index the taps of $x,c$ give their taps at $-T$ by Section 3.5. Together with the tuple tap of $w$ they supply taps at $-T$ of $cw$, of

$$
z=x+dcw
$$

and of its reduction in $R$. On this reduction we use the query $Q=Q_{-T}(T,A/b)$. In fact the truncated leg in (11.1) can be replaced with vanishing error by the full powers, since the loss is at most $b_{2T}(bA)$ by Section 7.1. The increase from the full powers equals the increment of $Q$ by Section 7.5 in each inner system where the data are defined. Both comparisons apply also with the tent on $x$ attached.

*Upper bound after reading the tent.* Use the profiles $Q,F$ of Figure 11.1 in each inner system. The query can stay above the floor out to infinity, so we use Theorem 8.2 here. We have $F\le Q$ and the pull of $F$ by $d$ is the floor, because $F-B/r\le -T$. The tap of $cw$ at $-T$ therefore supplies $F$ on $dcw$. By additivity, reading $F$ on $z$ is equivalent to reading it on $x$. Raising the floor on $x$ to $a$ gives exactly the tent $f$ of the theorem. Here and below readings on these values use their reductions.

It follows that when evaluating $Q$ on $z$ we may first attach the tent on $x$ without changing the joint increment. This attachment leaves the seed independent. Its increment in the final calculus is the one in the original context, since the explicit taps of $x,c$ can be removed there. The remaining query increment is bounded by the defect given $F$, which is

$$
D(Q\mid F)=\int(Q-F)\,d\mu_b
 =\int(2T-(A+B)/r)_+\,d\mu_b=S_b(I,T,A+B). \tag{11.4}
$$

The formula holds at each $b$ in the inner calculus. It therefore gives a bound in the final ordered space even if $S_b$ grows.

*Lower bound by translation.* With the tent in place, return to the full power leg by the first comparison. Translate all body legs of the old context and the attached tent, including its auxiliary factors, by $te$. Keep the sensor seed tap and the power leg fixed. The value before the query changes affinely by the translation law and independence of the seed. Thus by Section 3.4 the residual increment $C(t)$ of the powers is convex in $t$. At every distance greater than $T-a$, the values $x,c$ are tapped at $T$. There the affine change

$$
uz=ux+c\,(udw)
$$

converts these powers to those of $udw$ and conversely. The coefficients of both binomial maps are integral since $ux$ is integral and $c$ is a unit on every assignment. The conversion works on every truncation. The powers of $udw$ then separate from the translated factors and have increment $S_b(I,T,A+B)$ by Lemma 11.6. For fixed $T-a<t_1<t_2$, convexity gives

$$
C(0)\ge\frac{t_2 C(t_1)-t_1 C(t_2)}{t_2-t_1}=S_b(I,T,A+B)
$$

in the sequence convention of Section 5.5. This and (11.4) give equality for the remaining increment. Removing the initial taps of $x,c$ gives the asserted change in the original context. ∎

It remains to prove the estimate on the seed. Its alphabet grows with $b$, so the saturation theorem for a fixed alphabet (Theorem 10.6) does not apply. At each $b$ we use the sum over the circle from Section 7.3 to bound the deficit on our sector by the total deficit.

<!-- page 107 -->

*Proof of Lemma 11.6.* Fix $b$ and put $s=D/b$. The increment $C$ is a real number independent of the inner index, since the entries use only a fixed alphabet and the multiplier can be changed by a unit. The numerical value and its reduction are known from the tap. The raw-power comparison of Section 7.5 in the inner system and the capacity bound of Section 4.5 give

$$
0\le C\le S_b(I,T,D).
$$

*Reduction to one slot.* Use the translation argument from the proof of Theorem 11.5 to isolate the $p$-th slot. Split the variable into slots by Lemma 3.20 and raise all tap positions except the $p$-th by the same vertical distance. The value before sending varies affinely, so the increment is convex in that distance. Once the raised taps are at or above $T$, the product of the corresponding slot values is a known unit there. Multiplying entry $i$ by the $i$th power of its inverse converts the leg to powers of the $p$-th slot alone, and the change is reversible. The other slots then separate as a product. Thus the increment is constant from this point on, equal to the one-slot increment. Convexity bounds $C$ below by this constant. The conclusion also holds if there were no other slots.

Change the numerical value of the additional symbol in the $p$-th slot from $1$ to $0$. The indicator of this symbol is known at $-T$ and has probability $1/m$ of being $1$. Tapping it at $T$ has increment at most

$$
2T\omega(I) H_{\rm bin}(1/m)
$$

by Section 3.5, either before or after the change. With the indicator present, binomial translation of the powers at $T$ is integral in both directions. The two one-slot increments therefore differ by at most the displayed amount.

*Recovery of the capacity.* The changed symbols are the Teichmüller representatives of $\mathbb F_m$. We keep $b$ fixed while dilating the points and score by a real number $\tau>0$. On a sector $J$ write $C_J(\tau)$ for the increase on sending their powers from $-\tau Te$ to $\tau Te$ at score $\tau s$. The points are fixed across all sectors, even when we choose a different vertical to define the cone for $J$. Let $E_J(\tau)$ be the corresponding query capacity in the inner system. As above, $0\le C_J(\tau)\le E_J(\tau)$. For a partition of the circle into sectors including $I$, Section 7.4 gives

$$
\sum_J E_J(\tau)=b_{2\tau T}(\tau s),
 \qquad E_I(\tau)=\tau S_b(I,T,D).
$$

The second identity follows from the profile formula.

For a lower bound on $\sum_J C_J(\tau)$ we use a second query at the fixed threshold $N_0=\lambda_b\log p>0$, independent of the precision index of the inner system. The representatives form a subring of size $m$ upon reduction modulo $\{\mathrm{val}\ge N_0\}$. Indeed, the argument for Teichmüller lifts in Section 10.3 proves additivity modulo $p$ for each fixed field and each positive scale. At the present $b$ use that argument for $\mathbb F_m$. The representatives are pairwise distinct even modulo the maximal ideal. By Lemma 7.5 the correction of the raw powers adds at most the seed value of the corrected query. After subtracting that seed value, the query capacity on this finite ring is therefore at most $C_J(\tau)$. Applying Proposition 7.6 with $k=m$, precision $N_0$ and distance $2\tau T$ gives

$$
\sum_J C_J(\tau)\ \ge\
 b_{2\tau T}(\tau s)-b_{2\tau T}(m\tau s)
                    -b_{2\tau T}(\tau s+N_0).
$$

All the gaps $E_J(\tau)-C_J(\tau)$ are nonnegative. Bounding the one for $I$ by their sum and using $b_{\tau d}(\tau z)=\tau b_d(z)$ yields

$$
0\le S_b(I,T,D)-\frac{C_I(\tau)}{\tau}
 \le b_{2T}(ms)+b_{2T}(s+N_0/\tau).
$$

<!-- page 108 -->

The first error term is small because the alphabet is large. For the second, $N_0$ itself may be small, but we can make $N_0/\tau$ arbitrarily large. To transfer the resulting bound back to $\tau=1$, observe that $C_I$ is convex. Take a new formal variable as multiplier, using the Gauss extension of Proposition 2.5 with weight $\tau s$. At each $\tau$ the ratio to any other multiplier of that valuation is a unit, so this gives $C_I(\tau)$. Finite truncations have polynomial entries and the powers decay for every $\tau>0$. Joint convexity in positions and weights from Section 3.4 applies, and the subtracted floor value is affine in $\tau$. The bound by $E_I(\tau)$ gives $C_I(0+)=0$, so $C_I(\tau)/\tau$ is nondecreasing. Hence

$$
0\le S_b(I,T,D)-C_I(1)
 \le \lim_{\tau\downarrow0}\bigl(b_{2T}(ms)+b_{2T}(s+N_0/\tau)\bigr)
 = b_{2T}(ms).
$$

Restoring the duplicate symbol costs at most the entropy term, and restoring the other slots can only increase the increment. This gives the stated estimate. Both errors tend to zero since $m\ge b^2$. ∎

### 11.3. Applying the sensor formula

The band of the tent is the interval

$$
\frac{A}{T-a}<r<\frac{B}{T+a}. \tag{11.5}
$$

Endpoints do not affect capacity. Suppose $x$ ranges over fresh residue labels for $\mathbb F_q$ with only its tap at $a$. If the upper endpoint is at most $q$ times the lower endpoint, Theorem 10.6 gives the full tent capacity $\int(f-a)\,d\mu_*$ for the window term in Theorem 11.5. If $x$ is tapped at two floors $-T<a_1<a_2<T$, the two tent readings on $x$ are equivalent. Indeed the second profile is the maximum of the first and $a_2$, so apply the rule for raising floors in Theorem 10.3.

For a fixed finite list of sensors on values of the initial context, use separate seed variables. The total change is the sum of the baselines plus the joint increment of the tent readings. To see the two seed contributions separately, choose a representative $W$ of $\mathcal W_a[f]$. Write $\Pi$ for the local cone value and $\mathcal C'$ for the extension by one sensor. Then Theorem 11.5 reads

$$
\Pi(\mathcal C')
   =\Pi(\mathcal C[W(\bar x)])-s(W)+\beta_b(I,T,A+B).
$$

The two terms involving $W$ can depend on its representative, but their difference is independent of the choice. The baseline $\beta_b$ accounts for the sensor seed. Apply this identity one sensor at a time in the presence of the remaining sensors and the tents already substituted. No other factor may use the fresh seed of the sensor being replaced. The resulting probe seed subtractions give exactly the joint increment of Definition 4.17 above the initial value.

For sensors on $R$-valued terms, first take a joint evaluation as in Section 6.4. Use locally integral lifts of the realized values satisfying the tap and type hypotheses of Theorem 11.5. For instance, given a floor tap on a realized value, we can choose a lift as a function of that value and use $c=1$. Relative to the evaluated context, the sensors contribute the sum of their baselines plus the joint increment of the tent readings on the original terms, by Proposition 6.19. Relative to the original context, the combined change due to evaluation and sensors includes in addition the seed values of the evaluation, whose reading increments are zero.

<!-- page 109 -->

### 11.4. Sensitivity to changes of the scores and the floor

**Definition 11.7 (Bound for a sensor at full capacity).** Fix $I,T$ and the seed alphabet throughout. For $A,B>0$ and $-T<a<T$, define the *sensor bound* by

$$
L(A,B,a)=\beta_b(I,T,A+B)+\int(f-a)\,d\mu_* ,
$$

with $f$ as in Theorem 11.5.

Since the input is tapped at $a$, its tent reading costs at most the capacity. Thus $L$ bounds the change in Theorem 11.5 and is attained on fresh residue labels of sufficiently large fixed cardinality. Both the baseline and the tent vary with the scores. Their sum admits an explicit formula for differences, even across the transition to an empty band.

Write $u_0=T-a$ and $v_0=T+a$ for the distances from the floor to the two points $T$ and $-T$. Define

$$
K(A,B,a)=
 \begin{cases}
 u_0\log(u_0/A)+v_0\log(v_0/B),& A/u_0<B/v_0,\\
 2T\log\bigl(2T/(A+B)\bigr),& A/u_0\ge B/v_0 .
 \end{cases}
$$

For any two fixed triples with positive scores and floors in $(-T,T)$,

$$
\lim_{b\to\infty}(L_2-L_1)=\omega(I)(K_2-K_1), \tag{11.6}
$$

where the subscripts denote evaluation at the two triples. To prove this, first replace $\mu_*$ by $\mu_b$ in the integral of $f-a$. This costs $o(1)$ by uniform convergence of the density on the band. Write $X=u_0-A/r$, $Y=v_0-B/r$. When the band is nonempty $X<0<Y$ is impossible, and

$$
(X+Y)_++\min(X,-Y)_+=X_++Y_+ .
$$

Thus, apart from the common seed tap, the combined integrand for the baseline and the tent is $X_++Y_+$. For an empty band it is simply $(X+Y)_+$. The difference of the two combined integrands vanishes near zero and is $O(1/r)$ at infinity, so the density bound of Section 7.7 permits passage to $\mu_*$ by dominated convergence. For $c,d>0$ and $R_0\ge d/c$ we have

$$
\int_0^{R_0}(c-d/r)_+\frac{dr}{r}
 = c(\log R_0-1)+c\log(c/d)+d/R_0 .
$$

Thus in both cases the radial integral of a single combined integrand up to a sufficiently large $R_0$ is

$$
2T(\log R_0-1)+K(A,B,a)+(A+B)/R_0.
$$

Taking the difference, letting $R_0\to\infty$ and integrating over $I$ proves (11.6).

On a band of logarithmic length $\log q$, raising the floor by $\Delta$ at fixed scores reduces the tent capacity to first order by $\omega(I)\Delta\log q$. The baseline is unchanged. We give a uniform estimate that also allows the scores to vary.

**Lemma 11.8 (Sensitivity of the sensor bound).** Suppose $q\ge2$, $s>0$, $|a|\le T/2$, and take the band endpoints $s,qs$, so that

$$
A_0=(T-a)s,\qquad B_0=(T+a)qs.
$$

For perturbations satisfying $h=|\Delta|+|\alpha|/s+|\gamma|/(qs)\le T/20$ we have

$$
\begin{aligned}
&\lim_{b\to\infty}
 \bigl(L(A_0+\alpha,B_0+\gamma,a+\Delta)-L(A_0,B_0,a)\bigr)\\
 & =\omega(I)\left(
 -\frac{\alpha}{s}-\frac{\gamma}{qs}
 -\Delta\log q+O(h^2/T)\right).
\end{aligned}
$$

The error term is nonnegative and the implied constant is absolute.

<!-- page 110 -->

*Proof.* Along the segment of perturbation each endpoint varies by a factor in $[9/11,11/9]$, since each numerator and denominator changes by at most one tenth in relative value. As $q\ge2$, the first branch of $K$ applies throughout. Its gradient in $(A,B,a)$ at the starting point is $(-1/s,-1/(qs),-\log q)$. Its second differential is

$$
\frac{(du_0-u_0\,dA/A)^2}{u_0}
 +\frac{(dv_0-v_0\,dB/B)^2}{v_0}.
$$

On the perturbation vector this is $O(h^2/T)$ since $u_0,v_0$ are comparable to $T$ and the two ratios $u_0/A,v_0/B$ are comparable to $1/s,1/(qs)$. Apply Taylor's formula and (11.6). ∎

Suppose one summand of the input acquires an additional scalar of negative valuation. A higher tap on just that summand compensates for the change, even when the modified input itself is no longer locally integral.

**Lemma 11.9 (Extra weight on one summand).** Under the assumptions of Theorem 11.5 let the input be $x+y$, with both summands satisfying the input requirements at $a$. Let $v$ be a scalar of the system with ordinary valuation $\delta/b$ where $0<\delta<A$. If $x$ is tapped at

$$
a+\delta(T-a)/A ,
$$

the change in cone value due to the sensor on $v^{-1}x+y$ is still at most $L(A,B,a)$.

*Proof.* In the valued coefficient field, before reduction, the identity

$$
u(v^{-1}x+y+dcw)=(u/v)\bigl((x+vy)+(vd)cw\bigr)
$$

lets us use Theorem 11.5 on the integral input $x+vy$ with multipliers $u/v,vd$. The new scores are $A-\delta,B+\delta$, so the baseline is unchanged. Put

$$
m(r)=\min\{T-A/r,-T+B/r\},\qquad
 f'=a\vee(m(r)+\delta/r),\qquad
 g=f'\wedge(a+\delta/r).
$$

Since $g\le a+\delta/r$, its pull by $v$ is the floor and the tap of $y$ supplies $g$ on $vy$. Wherever $g>a$,

$$
g-a\le\min\{T-a-(A-\delta)/r,\delta/r\}\le\delta(T-a)/A .
$$

Indeed the two bounds meet at $r=A/(T-a)$, one increasing and one decreasing. Thus $g$ is supplied also on $x$ by its higher tap, and hence on $x+vy$. By the defect bound, reading the new tent $f'$ has increment at most $\int(f'-g)\,d\mu_*$. The integrand is $(m(r)-a)_+=f-a$, proving the assertion. ∎

### 11.5. Joint increments of linear readings

To test sharpness in Lemma 11.9 we need the exact increment of reading one linear form given two coordinate taps. More generally, suppose we read a list of linear forms. At a fixed momentum, one form may be recoverable from the others. For example, if $y_3=y_1+y_2$, readings of height $t$ on $y_1,y_2$ already give that height on $y_3$. If the relation involves nonunits, the scalar rule shifts the heights by valuations divided by $r$. Determinants record all the shifts needed to compare one form with a basis of forms.

**Definition 11.10 (Determinant maximum for window readings).** Let $C$ be a finite matrix with $n$ columns of scalars of the rescaled system, including the $n$ coordinate rows. Give its rows profiles $t_i$ on a common region of positive radii. For a set $B$ of $n$ rows, let $C_B$ be the corresponding square submatrix. The *determinant maximum* at momentum $\xi$ is

$$
P(\xi)=\max_{|B|=n}
 \left(\sum_{i\in B}t_i(\xi)-\frac{k(\det C_B)}{r}\right).
$$

<!-- page 111 -->

Compute determinants before reduction, with $k$ the rescaled valuation. Infinite valuation, including $k(0)$, gives score $-\infty$. The coordinate rows give a finite competitor.

For linear forms in symmetric algebras, [23, Section 7.5] computes a pressure by maximizing over bases. Its finite-place formula assumes that reduction preserves the bases. We use the same strategy of adding forms one at a time and completing the list with coordinate readings. Here Cramer's rule with denominators cleared allows us to account for determinants of positive valuation.

**Proposition 11.11 (Joint capacity of linear readings).** Fix $n\ge1$ and a sector $I$. Let $x_j$ ($1\le j\le n$) be $R$-values of type $I$ tapped at $h_j\ge a$. Read a finite list of windows $f_i$ on $y_i=\sum_j c_{ij}x_j$ with scalars $c_{ij}$ of the system. Assume all windows have floor $a$ and equal $a$ off $E=\{l\le r<u\}$, $0<l<u<\infty$. Append the coordinate rows to $C=(c_{ij})$ with heights $h_j$ on $E$, and use their heights and the $f_i$ to form the determinant maximum $P$. The joint increment is at most

$$
\int_E\left(P-\sum_{j=1}^n h_j\right)d\mu_* .
$$

Equality holds when the $x_j$ are independent fresh variables with just their taps, each ranging over residue labels for $\mathbb F_{q_j}$ as in Section 10.2, for fixed powers $q_j\ge u/l$ of the chosen prime.

**Example 11.12 (A change of maximizing rows).** Take $b\lambda_b=1/\log p$, so $k(p)=1$. Let $x,y$ be independent fresh residue labels for $\mathbb F_q$, with $q$ a power of $p$ and $q\ge4$, each tapped only at zero in $I$. On the band $1/2\le r<2$ read

$$
x+y\quad\text{at height }2,\qquad
 x+(1+p)y\quad\text{at height }1
$$

with floor zero elsewhere. The best pair using a coordinate has score $2$, attained by the first form and $y$. The pair of forms has determinant $p$ and score $3-1/r$. The pair of forms wins for $r>1$, ties at $r=1$ and falls below the best score for $r<1$. Thus adding the second form increases the maximum by $(1-1/r)_+$. The remaining height $1\wedge(1/r)$ is already supplied. Indeed, the difference of the forms is $py$, on which the floor tap of $y$ supplies height $1/r$ within the band. Add the first form, already available at height $2$. Proposition 11.11 gives the exact joint increment

$$
\omega(I)\left(2\log 4+
        \int_1^2(1-1/r)\,\frac{dr}{r}\right)
 =\omega(I)\left(2\log 4+\log 2-\frac12\right).
$$

*Proof of Proposition 11.11.* *Raising one row.* Write $y_i$ for the form of any row of the augmented matrix. First take an arbitrary list of window heights $t_i$ on $E$, extended by the floor elsewhere. In a context with these readings attached, how much can it cost to raise $t_s$ to $t_s'\ge t_s$? Write $P'$ for the new maximum. Each finite basis score gains either $t_s'-t_s$ or zero. Thus

$$
0\le P'-P\le t_s'-t_s,\qquad
 t_s\le g:=t_s'-(P'-P)\le t_s'.
$$

We claim that the old readings already supply $g$ on $y_s$. The claim will bound the additional increment by the integral of $t_s'-g=P'-P$.

<!-- page 112 -->

Partition $E$ measurably by a maximizing old basis $B$, breaking ties in fixed order. It suffices to supply $g$ on each piece with the floor elsewhere and then take the join over the pieces.

If $s\in B$ the same basis gains the whole increase $t_s'-t_s$, so $g=t_s$. Otherwise put $D=\det C_B$ and let $D_i$ be the determinant obtained by replacing row $i$ of $C_B$ in its position by row $s$ of $C$. Testing this replacement in the new maximum gives

$$
P'\ge P-t_i+t_s'+\frac{k(D)-k(D_i)}r .
$$

Rearranging gives the height comparisons for the terms in Cramer's rule,

$$
D y_s=\sum_{i\in B} D_i y_i,\qquad
 g+k(D)/r\le t_i+k(D_i)/r \quad(i\in B).
$$

Clearing the denominator gives an identity in $R$ even if $D$ is a nonunit. Set $H=g+k(D)/r$ on the piece and $H=a$ elsewhere. This is bounded since $r\ge l$ on the piece and a maximizing basis has $k(D)<\infty$. For each $i\in B$ the pull of $H$ by $D_i$ has profile $a\vee(H-k(D_i)/r)\le t_i$, including when $k(D_i)=+\infty$. Addition therefore supplies $H$ on $D y_s$. Since $y_s$ has a floor tap, pulling back by $D$ supplies precisely the desired reading of $g$ on the piece.

By Theorem 10.3 and Proposition 4.13, the additional increment is at most $\int_E(P'-P)\,d\mu_*$. Start with the coordinate rows at heights $h_j$ and every other row at floor. These readings are supplied by the taps and $P=\sum_j h_j$, since all determinants are integral. Raise each of the other rows to its prescribed height in turn. The bounds telescope to give the assertion.

*Equality for fresh labels.* Compare two ways of completing the list. Raise all coordinate windows to a common height $M$ on $E$ dominating every profile. The coordinate basis now gives the maximum $nM$. If we raise the coordinate windows first, we can use the floor $h_j$ for the $j$th coordinate by Theorem 10.3. Since $E$ lies in one band $[l,q_j l)$ for every $j$, the increment is $\int_E(nM-\sum_j h_j)d\mu_*$ by Theorem 10.6 and independence. The remaining readings are now supplied by scalar pull and addition, since all coefficients are integral. In the opposite order, let $C_{\rm forms}$ be the joint increment of the original forms. Raising the coordinates last and using the bound for one row at a time gives

$$
\int_E\left(nM-\sum_j h_j\right)d\mu_*
 \le C_{\rm forms}+\int_E(nM-P)\,d\mu_* .
$$

This is the required reverse inequality. ∎

**Valuated matroids.** For a fixed momentum the scores in Definition 11.10 are logarithmic basis weights in a valuated matroid. At index $b$ the multiplicative weights are

$$
w_b(B)=\exp\left(\sum_{i\in B}t_i(\xi)
           -b\,\mathrm{val}(\det C_{B,b})/r\right),
$$

where $C_{B,b}$ denotes the submatrix at that index. Given two bases and a row of the first absent from the second, we can exchange it with some row of the second absent from the first to obtain two bases whose product of weights is at least the original product. This follows from the Grassmann–Plücker identities by the determinant construction of Dress and Wenzel [10, items 2 and 3(ii)]. The row factors cancel because the exchange preserves the combined list of rows. Since there are only finitely many possible exchanges, the inequality passes to the ultralimit. A determinant of infinite rescaled valuation gives weight zero, and the coordinate basis retains positive weight.

<!-- page 113 -->

**Sensors on linear forms.** Take the fresh labels and taps of Proposition 11.11 and form the $y_i$ on their lifts before reduction. Put a sensor on each form with separate seeds and parameters $T_i,A_i,B_i$ satisfying Theorem 11.5 at the common floor $a$. If the tents are at floor off $E$, the total change in cone value is

$$
\sum_i\beta_b(I,T_i,A_i+B_i)
  +\int_E\left(P-\sum_j h_j\right)d\mu_* ,
$$

where the heights of the noncoordinate rows are the tents. Indeed, the taps at $h_j\ge a$ supply all the forms at $a$. The substitution of Section 11.3 leaves exactly the joint reading evaluated in the proposition.

**Sharpness of the tap temperature.** Return to the input $x+vy$ and the modified tent $f'$ in the proof of Lemma 11.9. Take $x,y$ to be independent fresh residue labels tapped only at $a+H,a$ respectively, with $H\ge0$. To cover the modified band choose both alphabet sizes at least $(B+\delta)(T-a)/((A-\delta)(T+a))$. Take $E$ to be this band with its left endpoint included. If the modified band is empty we may take any $E$ fitting in a single period for both alphabets. The three bases use both coordinates, replace the first coordinate by the row of $x+vy$, or replace the second by that row. Thus

$$
P-(2a+H)=\max\{0,f'-a-H,f'-a-\delta/r\}
          =\bigl(m-a+(\delta/r-H)_+\bigr)_+ .
$$

The last expression vanishes off $E$ because $f'=a$ there. Its integral against $\mu_*$ gives the exact increment of the reading, which dominates the original tent capacity. When the original band is nonempty and $H<\delta(T-a)/A$, we have both $m>a$ and $\delta/r>H$ just to the right of its lower endpoint $A/(T-a)$. The inequality is then strict. Since the two sensors have the same baseline, the tap temperature in Lemma 11.9 is sharp in this case.

### 11.6. Geometric values of sensors on linear forms

We can now compute a limit of differences of geometric cone values for polynomial contexts. The local computation takes place at one prime. To compare it with the geometric difference, we use the same sample from Theorem 1.3 at every scale.

**Corollary 11.13 (Geometric limit for linear forms).** Fix a prime $p\in\mathcal P$, a sector $I$, a floor $a$ and $E=\{\xi\in\Gamma_I:l\le r<u\}$ with $0<l<u<\infty$. Let $C=(c_{ij})$ be an $m\times n$ matrix of algebraic integers, $m,n\ge1$. For each $1\le j\le n$ fix a positive power $q_j$ of $p$ with $q_j\ge u/l$. The initial context consists of independent variables $x_j$ of sector $I$, ranging over zero and the $(q_j-1)$st roots of unity, with just their taps at fixed heights $h_j\ge a$.

For $1\le i\le m$ choose fixed sensor parameters $T_i>|a|$ and $A_i,B_i>0$ whose tents $f_i$ at floor $a$ equal $a$ off $E$. At index $b$ adjoin a sensor with $c=1$ to each $y_i=\sum_j c_{ij}x_j$, using separate seeds in $\Lambda_b$. Use distinct formal indeterminates $u_i,d_i$ for their multipliers, with weights $A_i/b,B_i/b$ respectively, and denote the whole weight vector by $\mathbf t_b$. Write $\mathcal C_b$ for this context and $\mathcal C_b^0$ for the one obtained by replacing all $y_i$ by zero in the power legs, keeping the variables, taps and multipliers unchanged.

Append the coordinate rows to $C$. On $E$ assign heights $t_i(\xi)=f_i(\xi)$ to the original rows and $t_{m+j}(\xi)=h_j$ to the coordinate rows. For the functional $H$ of Theorem 1.3, extended to polynomial contexts as in Proposition 3.21, we have the ordinary limit

$$
\lim_{b\to\infty}\bigl(H_{\mathbf t_b}(\mathcal C_b)
                   -H_{\mathbf t_b}(\mathcal C_b^0)\bigr)
 =\int_E\left(
      \max_{\substack{|B|=n\\\det C_B\ne0}}\sum_{i\in B}t_i(\xi)
       -\sum_{j=1}^n h_j\right)d\mu_* .
$$

<!-- page 114 -->

*Proof.* Write $\Delta_b^H$ for the geometric difference and $\Delta_b^P$ for the same difference evaluated locally at $p$ with the same weights $\mathbf t_b$ on both contexts. Use the scale $\lambda_b=b^{-4}$ and one random pair $(v,P_1)$ from the law at $p$ in Theorem 1.3, taking $P_{\lambda_b}$ by (1.1) before extending by the Gauss weights.

Both bodies have integral polynomial entries. To bound their Frobenius norms on the unit tori put $M_i=\max_\sigma \sum_j|\sigma(c_{ij})|$, with $\sigma$ running over the embeddings of a number field containing the coefficients. For either body, the square of the norm is at most

$$
\left(\prod_j q_j\right)|\Lambda_b|^m b^{2m}
      \prod_i(1+M_i)^{2(b^2-1)}.
$$

Indeed the input and seed taps separate the assignments. Each power leg has $b^2$ entries, and the input labels have modulus at most one and the seed values modulus one in every embedding. Thus both log norms are $O(b^2)$, since $\mathcal P$ is fixed and $|\Lambda_b|\le\prod_{\ell\in\mathcal P}(\ell b^2)$.

By Proposition 3.21 and Theorem 2.11 with empty chains, the loss at $p$ on each context is nonnegative and has expectation $O(\lambda_b b^2)$. The absolute difference of the two losses is $|\Delta_b^H-\Delta_b^P|$. Consequently

$$
\mathbb E_{1,p}\sum_{b\ge1}|\Delta_b^H-\Delta_b^P|
       =\sum_{b\ge1}\mathbb E_{1,p}|\Delta_b^H-\Delta_b^P|<\infty
$$

by Tonelli's theorem and $\lambda_b b^2=b^{-2}$. Fix a pair in the support for which the series converges. Then $\Delta_b^H-\Delta_b^P\to0$.

At this place the $q_j$ roots of $X^{q_j}-X$ have distinct residues by separability modulo $p$. Thus at each scale the input alphabets are residue labels as in Definition 10.4. Here $b\lambda_b\to0$, which is allowed in Theorem 10.6 and in the sensor formula. For each $b$ include the $d_i$ among the generators in Definition 7.7. The taps supply the forms at $a$. Apply Theorem 11.5 to both lists of sensors as in Section 11.3. Their baselines agree, and every tent on zero has zero increment. Thus in the iterated limit $\Delta_b^P$ equals the joint increment on the forms. The finite polynomial contexts themselves are independent of the inner precision index.

Proposition 11.11 computes this increment. For each fixed nonzero determinant $D$ of the augmented matrix, $b\,\mathrm{val}(D)=-b\lambda_b\log|D|_v\to0$. Thus every nonsingular basis has zero valuation penalty in the limit, giving the displayed integral. This proves convergence to that number along every nonprincipal outer ultrafilter. If ordinary convergence failed, an infinite set of indices staying a fixed distance away would belong to some such ultrafilter, a contradiction. ∎

<!-- page 115 -->

## Part III. Products, polynomials and jets

## 12. A lower bound for reading increments on products

For linear forms in a common sector, Proposition 11.11 gives the joint increment on fresh residue labels of sufficient size by maximizing over bases of rows. How can we obtain a lower bound for the increment of a window on $x_1x_2$? Suppose the inputs are fresh, with only their floor taps, and allow them to lie in different sectors. Even a window in a sector disjoint from both inputs can have an increment close to capacity.

A bound for one multiplication also helps with repeated products. Consider a chain at a common floor, with a fresh first input at each gate. Use the same reading on each intermediate output and on the second input of the next gate. Under the supply hypothesis of Lemma 6.25 at each step, the increase in deficit is at most the sum of the deficits for single gates with fresh inputs. There is a parallel with auxiliary polynomials over finite fields, where orders of vanishing add as factors are multiplied. Stepanov [28, Lemmas 1 and 2] constructs polynomials of controlled degree with roots of high multiplicity in a finite prime field.

We first study a single product over the rings of Section 10.1. Section 14 transfers the estimate to a tap at the output of a finite-field gate.

### 12.1. The harmonic mean of the input masses

Work in a rescaled limit system as in Section 10.1. Use the affine coordinate $n'=n/(n\cdot e)$ of Section 5.4 to identify each sector with an interval. We take weighted Minkowski sums of intervals in this coordinate. Write $\omega_i=\omega(I_i)$, where $d\omega(n)=(n\cdot e)\,d\theta/2$.

In the product rule of Section 9.1 a sum of momenta of radii $m_1r,m_2r$ has direction $m_1n'_1+m_2n'_2$ when $m_1+m_2=1$ and $r>0$. Suppose we can choose the shares so that every such direction lies in the output sector $J$.

**Theorem 12.1 (Harmonic mean bound).** Let $I_1,I_2,J$ be subsectors of $I$. Suppose that $m_1,m_2>0$, $m_1+m_2=1$, and

$$
m_1 I_1+m_2 I_2\subseteq J .
$$

Take independent fresh variables $x_i$ in sectors $I_i$, each uniform on the whole ring $R$ at every finite index and tapped at zero. On $x_1x_2$, of type $I$, read the window of height $T>0$ on $J\times(A,B)$, equal to its floor zero elsewhere, where $0<A<B$. Its increment is at least

$$
T\log(B/A)\left(\frac{m_1}{\omega_1}
                         +\frac{m_2}{\omega_2}\right)^{-1}.
$$

The window is a probe on $I$, with its positive heights confined to $J$. When $J$ lies strictly between the inputs, its reading on the raw product is equivalent to the restricted reading on the gate output by Lemma 6.7 and Example 6.22. The capacity is $T\log(B/A)\,\omega(J)$. Thus the bound gives a small relative deficit when both input masses are close to $\omega(J)$. One input mass may even be much smaller if its weight is sufficiently small and the other mass is close to $\omega(J)$.

**Using supply to prove a lower bound.** The product rule gives sufficient conditions for input readings to supply an output reading. We exploit this by increasing the two input energies and the output energy together along a ray. We choose the increases so that the input readings supply the added output profile at every scale. The increment of the modified output *after* the modified inputs then stays bounded by the capacity of the original window. We will prove that this increment is convex along the ray, hence nonincreasing. So a lower bound for the modified increment holds for the original increment as well.

<!-- page 116 -->

How should we choose the increases? Recall that the energy of a profile $f$ at $\xi$ is $r f(\xi)$, with $r=\xi\cdot e$. For a sum of two momenta with $r=r_1+r_2>0$, consider adding $r_i^2/m_i$ to the input energies and $r^2$ to the output energy. The difference is

$$
\frac{r_1^2}{m_1}+\frac{r_2^2}{m_2}-r^2
           =\frac{(r_1-m_1r)^2}{m_1m_2}.
$$

Multiplying the additions by a large common factor would let the inputs cover any fixed increase of the output energy except near the prescribed proportions. On a compact radial interval away from zero those exceptional sums have directions close to $J$. This is where we will use the given window, initially allowing a small angular margin.

Quadratic energies would give unbounded profiles. We use convex piecewise linear energies. Each nonzero line has the form $hr-c$ with $h,c>0$, hence gives a query. Raising the line decreases its score. Our task will be to measure the gain from lowering the scores of the product queries. For example, in $x_1^{d_1}x_2^{d_2}$ we can use the lower score for $x_1x_2$ exactly $\min(d_1,d_2)$ times. This explains why it will matter how the degrees are distributed among the input powers.

To match changes of slope in the piecewise linear energies we need only that the prescribed input radii increase with the output radius. This gives some freedom to follow a window whose angular support varies with $r$. For a monomial $\prod_i x_i^{a_i}$ we give each occurrence of $x_i$ the same radius $R_i(r)/a_i$, so the total radius assigned to $x_i$ is $R_i(r)$. The factor $1/a_i$ here will compensate for needing $a_i$ factors of $x_i$ for each copy of the monomial.

**Theorem 12.2 (Varying input radii).** For an integer $k\ge1$, let $x_i$, $1\le i\le k$, be independent fresh variables on $R$ in sectors $I_i\subseteq I$, tapped at zero, and let $a_i$ be positive integers. Fix $0<A<B$ and positive $C^1$ functions $R_i$ on $[A,B]$ such that

$$
R_i'(r)>0,\qquad \sum_{i=1}^k R_i(r)=r.
$$

For $r\in[A,B]$ set

$$
J(r)=\sum_{i=1}^k\frac{R_i(r)}r I_i .
$$

Let $T\ge0$ be bounded and measurable on $[A,B]$. Let $F$ be a window on $I$ at floor zero such that $F(rn')\ge T(r)$ for almost every $(n',r)$ with $A\le r\le B$ and $n'\in J(r)$. The increment of reading $F$ on $y=\prod_i x_i^{a_i}$ is at least

$$
\int_A^B
             \frac{r T(r)}{\displaystyle
                 \sum_i R_i(r)^2/(\omega_i R_i'(r))}\,dr . \tag{12.1}
$$

Taking $R_i(r)=m_i r$ gives the weighted harmonic mean times $\int_A^B T(r)\,dr/r$, independently of the exponents. In particular Theorem 12.1 follows by taking $k=2$, $a_1=a_2=1$, and constant $T$.

<!-- page 117 -->

We first add convex energies to the input and output profiles without increasing the subsequent increment on the output. We then use the window to lower the scores of selected output queries. Section 12.4 states the degree estimate that measures the resulting gain. Section 13 proves that estimate and converts the sum of the gains into the integral (12.1).

### 12.2. Adding convex functions to the energies

The additional profiles can stay positive at arbitrarily large radii. We therefore compare increments at a fixed rescaling index $b$, where the inner system allows such profiles. In the rescaled coordinates of Section 10.1 its measure is

$$
d\mu_b(\xi)=\phi(\|\xi\|/b)\,d\omega(n)\,\frac{dr}{r}.
$$

We compare profiles at floor zero. A query at temperature $h$ and score $c/b>0$ has energy $(hr-c)_+$.

**Definition 12.3 (Subsequent increment).** For the fresh inputs of Theorem 12.2, let $y$ be any fixed $R$-valued function of the inputs. Take profiles $f_i$ on $I_i$ and $G$ on $I$, all at floor zero. Write $C_b(f_1,\ldots,f_k;G)$ for the increment of reading $G$ on $y$ after attaching the readings of $f_i$ on $x_i$. Thus we subtract the increment of these input readings from the joint increment of the list.

The value $y$ has type $I$ and can be computed from the input taps at zero. Hence the floor tap for the last reading is free. By Proposition 4.13 and Theorem 8.2,

$$
0\le C_b(f_1,\ldots,f_k;G)\le\int G\,d\mu_b<\infty .
$$

Thus $C_b$ is real by Section 5.5. For several outputs the sum of their capacities gives the same conclusion.

**Lemma 12.4 (Convexity of the subsequent increment).** At fixed $b$ the subsequent increment $C_b$ is jointly convex in the input and output profiles. This holds also for a finite list of output readings $G_\ell$ on fixed functions $y_\ell$ of the inputs, with the input increment subtracted once.

*Proof.* The initial readings use independent fresh inputs. Their total increment is $\sum_i\int f_i\,d\mu_b$, by Sections 4.5 and 8.1. This is linear, so it suffices to prove convexity for the increment of attaching all the readings together.

First interpolate between two tuples of simple profiles. For each profile take a common partition for its two endpoint values, omitting pieces on which both vanish. Every remaining piece is bounded away from $r=0$. Let $M$ exceed all the heights. For a piece of interpolated height $u$, take a profile of height zero there and floor $-M$ elsewhere, and translate it up by $u$. Joining with the available tap at zero leaves height $u$ on the piece and zero elsewhere. By the translation, floor and join rules of Section 8.1, the whole reading is therefore equivalent to a list of translated probes. With fixed representatives of the probes, the value after attachment is convex in the translations and the subtracted seed values are affine by Section 3.4. The convexity inequality passes to the inner limit by Section 5.6.

For arbitrary profiles apply (4.3) in both directions, changing one reading at a time. The integral formula of Theorem 8.2 gives

$$
|\Delta C_b|
 \le 2\sum_i\|\Delta f_i\|_{L^1(\mu_b)}
               +\sum_\ell\|\Delta G_\ell\|_{L^1(\mu_b)} .
$$

Here the input differences enter twice because we subtract the increment of the initial readings. Simple approximation proves the lemma. ∎

<!-- page 118 -->

**Matching the changes of slope.** We return to $y=\prod_i x_i^{a_i}$. We want the sum of the added input energies to dominate the added output energy, with equality at the prescribed radii.

**Definition 12.5 (Matched changes of slope).** For each $i$ put $\rho_i(r)=R_i(r)/a_i$, the prescribed radius of one occurrence of $x_i$. Choose points

$$
A<v_0<\cdots<v_m<B
$$

and positive numbers $\Delta_0,\ldots,\Delta_m$. Define the convex functions

$$
\begin{aligned}
       g(u)&=\sum_{\ell=0}^m\Delta_\ell(u-v_\ell)_+,\\
       g_i(u)&=\sum_{\ell=0}^m\Delta_\ell(u-\rho_i(v_\ell))_+ .
 \end{aligned} \tag{12.2}
$$

If $r=\sum_{i,\nu} r_{i\nu}$, with $1\le\nu\le a_i$ and all radii nonnegative, then

$$
g(r)\le\sum_{i,\nu}g_i(r_{i\nu}). \tag{12.3}
$$

Indeed $\sum_i a_i \rho_i(v_\ell)=v_\ell$, so subadditivity of the positive part gives the inequality separately for each $\ell$. Equality holds when $r_{i\nu}=\rho_i(r)$ for all $i,\nu$ and $r\in[A,B]$, since then all differences $\rho_i(r)-\rho_i(v_\ell)$ have the same sign for each $\ell$.

For any window $W$ at floor zero consider the function of $z\ge0$ given by

$$
C_b\big((z g_i(r)/r)_{i=1}^k\ ;\
                                  W+z g(r)/r\big).
$$

These are profiles, since the quotients are bounded and vanish near zero. The product rule of Section 9.1, applied with $a_i$ copies of the same value $x_i$, and (12.3) show that after the input readings the profile $z g(r)/r$ is supplied on $y$. The defect of the requested profile over this supplied profile is just $\int W\,d\mu_b$. By Section 4.4 this bounds the increment for every $z$. Lemma 12.4 makes the increment a convex function bounded above on a ray, so it is nonincreasing. Comparing $z=0$ and $z=1$ gives

$$
C_b(0,\ldots,0;W)
       \ \ge\ C_b\big((g_i(r)/r)_i\ ;\ W+g(r)/r\big). \tag{12.4}
$$

We may scale all the jumps $\Delta_\ell$ by any common positive factor. We will choose this factor large enough to extract queries of lower score from the readings on the right. Lemma 12.8 will bound their increment from below, with an error tending to zero as $b\to\infty$ for fixed jumps. Only the window on the left needs to define a probe in the outer limit.

### 12.3. Extracting queries from a window

**The queries supplied by the inputs.** For $j=1,\ldots,m+1$ set

$$
h_j=\sum_{\ell<j}\Delta_\ell,\qquad
 c_{ij}=\sum_{\ell<j}\Delta_\ell \rho_i(v_\ell),\qquad
 c_j=\sum_{\ell<j}\Delta_\ell v_\ell=\sum_i a_i c_{ij}, \tag{12.5}
$$

where the sums start at $\ell=0$. Then $g_i(u)$ is the maximum of zero and the lines $h_j u-c_{ij}$. The line indexed by $j$ is active on

$$
B_{ij}=[\rho_i(v_{j-1}),\rho_i(v_j)]\qquad (1\le j\le m),
$$

<!-- page 119 -->

and the last line is active on $B_{i,m+1}=[\rho_i(v_m),\infty)$. This follows because each $\rho_i$ is strictly increasing. Likewise $g$ is the maximum of zero and the lines $h_j u-c_j$, with finite intervals of activity $[v_{j-1},v_j]$. Consequently the input profile $g_i(r)/r$ in (12.4) is the join of the queries

$$
Q_0(h_je,s_{ij}),\qquad s_{ij}=c_{ij}/b .
$$

We use all $m+1$ queries at each input. At the common point $h_je$ the inputs alone supply a query on $y$ at score

$$
\sum_i a_i s_{ij}=c_j/b
$$

by Proposition 7.9(iii). Its energy is $(h_jr-c_j)_+$. The join of these queries has profile $g(r)/r$.

**Reducing the scores.** First suppose $T$ is continuous. Fix $0<\tau<1$ and put

$$
e_j=\tau v_{j-1}\min_{[v_{j-1},v_j]} T\quad (1\le j\le m),\qquad
         \mathcal J=\{j:1\le j\le m,\ e_j>0\}.
$$

For $j\in\mathcal J$ we want to lower the score by $e_j/b$. This raises the line $h_jr-c_j$ by $e_j$, strictly less than the available window energy $rT(r)$ on $[v_{j-1},v_j]$. For large slope jumps the raised line can exceed $g$ only near that interval, as in Figure 12.1.

![Figure 12.1](../figures/SIMULTANEOUS_ADELIC_COMPARISON_AND_ARITHMETIC_TENSOR_GEOMETRY/figure-12.1.png)

**Figure 12.1.** Lowering a score by $e_j/b$ raises the query line by $e_j$. In the shaded region the new line lies above the convex function $g$. As the slope jumps grow in a fixed ratio, the projection of this region onto the radial axis shrinks to the active interval.

The difficulty is angular. The raised query asks for the same height in *every* direction of $I$, whereas we can count on height $T(r)$ only on $J(r)$. We will show that the inputs supply the raised query away from a small neighborhood of $J(r)$. For $\delta>0$ let $J_\delta(r)$ be the closed $\delta$-neighborhood of $J(r)$ in the affine line. If necessary, enlarge $I$ to contain these neighborhoods, extending the original window by zero. This leaves its reading unchanged because $y$ still has the original type, by Sections 5.1 and 10.1. In (12.4) take

$$
W(rn')=T(r)\mathbf 1_{J_\delta(r)}(n')
          \quad (A\le r\le B)
$$

and put $W=0$ outside this radial range. We will remove the angular margin at the end.

**Lemma 12.6 (Query extraction).** Assume as above that $T$ is continuous. Fix $\delta>0$, $0<\tau<1$ and the endpoints $A<v_0<v_m<B$. For any sufficiently fine mesh on $[v_0,v_m]$, choose arbitrary positive jumps $\Delta_\ell$. After scaling these jumps by a sufficiently large common factor, with the $e_j$ fixed, we have $c_j>e_j$ for all $j\in\mathcal J$, and the input readings $g_i(r)/r$ and the reading $W+g(r)/r$ on $y$ together supply, on $y$, every query

<!-- page 120 -->

$$
Q_0\big(h_je,(c_j-e_j)/b\big),\qquad j\in\mathcal J. \tag{12.6}
$$

The choices of mesh and common factor can be made independently of $b$.

*Proof.* Fix $j\in\mathcal J$. On the region $A\le r\le B$, $n'\in J_\delta(r)$, we claim that

$$
(h_jr-c_j+e_j)_+\le g(r)+rT(r)
$$

once the jumps have been scaled by a sufficiently large factor. Indeed, $rT(r)>e_j$ on a neighborhood of $[v_{j-1},v_j]$, by continuity and $\tau<1$. On the rest of the compact radial range the gap between $g(r)$ and its $j$-th line has a positive minimum before scaling. Thus the reading on $y$ supplies the part of the query supported on this region.

For the complement we use only the input readings. We check the product inequality pointwise, including zero momenta. Suppose a sum of momenta $\xi=\sum_{i,\nu}\xi_{i\nu}$, with $\xi_{i\nu}\in\Gamma_{I_i}$ and $r_{i\nu}=\xi_{i\nu}\cdot e$, violates

$$
(h_jr-c_j+e_j)_+
                    \le\sum_{i,\nu}g_i(r_{i\nu}).
$$

Since the right side is nonnegative, (12.5) gives

$$
\sum_{i,\nu}
       \big(g_i(r_{i\nu})-h_j r_{i\nu}+c_{ij}\big)<e_j . \tag{12.7}
$$

Every summand is nonnegative and vanishes precisely on $B_{ij}$. Outside any prescribed neighborhood of that interval its infimum before scaling is positive, since the slope increases at both endpoints. The extra unselected line $m+1$ ensures this also at the last finite interval. We can therefore force each $r_{i\nu}$ to lie within any prescribed distance of $B_{ij}$.

*Choosing the mesh and the scale.* For $v=v_{j-1}$ the vector of prescribed radii $(\rho_i(v))_{i,\nu}$ has every coordinate bounded away from zero and sum $v$. At that vector all barycenters of directions $n'_{i\nu}$ in $I_i$ lie in $J(v)$. The barycenter

$$
\frac{\sum_{i,\nu} r_{i\nu}n'_{i\nu}}
                     {\sum_{i,\nu}r_{i\nu}}
$$

depends uniformly continuously on the radii and the directions in a compact neighborhood of these data. The endpoints of $J(r)$ also vary continuously. As $v$ ranges over the compact interval $[v_0,v_m]\subset(A,B)$, a single sufficiently small perturbation of the radii thus keeps $r$ in $(A,B)$ and puts the barycenter in $J_\delta(r)$. First choose the mesh so that the variation of every $\rho_i$ on every subinterval is less than half this tolerance. Next scale the jumps so that (12.7) forces the radii to be within the remaining tolerance of their intervals. There are only finitely many pairs $i,j$, so one scaling suffices for all the gap estimates and for $c_j>e_j$ on the selected lines.

Any violation consequently has $A<r<B$ and $n'\in J_\delta(r)$. The product rule supplies the profile obtained by setting the query equal to the floor on the entire region $A\le r\le B$, $n'\in J_\delta(r)$ and leaving it unchanged elsewhere. Joining the two parts proves the assertion. ∎

Write $D_b$ for the joint increment of the queries (12.6) on $y$ after all the input queries have been attached. In that context, Lemma 12.6 and the list comparison of Section 4.5 give

$$
C_b(0,\ldots,0;W)
 \ \ge\ C_b\big((g_i(r)/r)_i\,;\,W+g(r)/r\big)
 \ \ge\ D_b .
$$

<!-- page 121 -->

The first inequality is (12.4). We have reduced the problem to estimating the gain from the score reductions $e_j/b$.

### 12.4. The degree estimate

In a monomial $\prod_i x_i^{q_i}$ at a given point we can use the lower score for $y$ once for each copy of $y$ we factor out. This gives $\min_i\lfloor q_i/a_i\rfloor$ uses. To measure the degrees that contribute to the value, observe that changing the score of a query by $t$ multiplies the entries at power index $q$ by a scalar of value $-tq$. We therefore look at the derivatives of the joint increment of the inputs in the individual scores.

**Definition 12.7 (Exposure of an input to a query).** For input $i$ and line $1\le j\le m+1$, let $B_{ij}$ be the interval of activity in Section 12.3. Put

$$
A_{ij}=b\int_{I_i\times B_{ij}}\frac{d\mu_b}{r}. \tag{12.8}
$$

Varying $s_{ij}$ alone, the derivative of the increment of all the input readings at the specified scores is $-A_{ij}$. To see this, use freshness and integrate the maximum of zero and the heights $h_j-bs_{ij}/r$ for input $i$. Except at the finitely many breakpoints the maximum is attained uniquely. Its derivative is $-b/r$ on the interval where the chosen line is active and zero elsewhere. All the scores are positive. Thus nearby profiles vanish below a common positive radius, and above it $b/r$ dominates the difference quotients and is integrable for $\mu_b$. This also covers the last line, whose interval of activity is unbounded.

**Lemma 12.8 (Degree estimate).** For the fresh inputs and monomial $y=\prod_i x_i^{a_i}$ of Theorem 12.2, attach all the input queries of Section 12.3 with the fixed positive parameters $h_j,c_{ij}$ of (12.5). Let $\mathcal J\subseteq\{1,\ldots,m\}$ and $0<e_j<c_j$ for $j\in\mathcal J$. In the inner system at rescaling index $b$, the subsequent increment $D_b$ of the queries (12.6) on $y$ satisfies

$$
D_b\ \ge\ \sum_{j\in\mathcal J}\frac{e_j}{b}
          \left[\prod_{i=1}^k(1+1/A_{ij})^{a_i}-1\right]^{-1}
          -o(1) \tag{12.9}
$$

as $b$ tends to infinity, with the mesh, slopes and $e_j$ fixed.

For a fixed $j$, let $G_i$ be independent geometric random variables on the nonnegative integers with means $A_{ij}$. Then the factor multiplying $e_j/b$ is

$$
\mathbb E\min_i\lfloor G_i/a_i\rfloor
   =\sum_{h\ge1}\prod_i(1+1/A_{ij})^{-a_i h},
$$

by summing the tail probabilities. For two inputs of exponent one this is $A_{1j}A_{2j}/(1+A_{1j}+A_{2j})$. To see the harmonic mean, take $k=2$, $a_1=a_2=1$ and fixed shares $R_i(r)=m_i r$. For a finite interval with endpoints $v_{j-1},v_j$, put $\Delta=1/v_{j-1}-1/v_j$. By (12.8) and the convergence of $\phi(\|\xi\|/b)$ to one on compact radial ranges,

$$
\frac{A_{ij}}b\longrightarrow \frac{\omega_i\Delta}{m_i},
 \qquad
 \frac{1}{b}\,\mathbb E\min(G_1,G_2)
 \longrightarrow \Delta\left(\frac{m_1}{\omega_1}
                         +\frac{m_2}{\omega_2}\right)^{-1}.
$$

Why should geometric random variables enter a bound for the tensor value? Across many copies of the input tensor, we will fix the total degree of each query and average uniformly over the ways of distributing that degree among the copies. For one copy this gives a geometric law in the limit. To justify the averaging, Section 13 uses integral changes of variables among the copies. Related operations on a register in [19, Sections D1 and E3d] include permuting its copies and acting across them by real matrices. We will deduce the window bound from the average, keeping the mesh fixed until after the limit in $b$.

<!-- page 122 -->

## 13. Degrees of queries and linear symmetry

We prove the degree estimate of Lemma 12.8. Consider first a single query on $y=x_1x_2$. If its score is lower by $e_j/b$ than the sum of the two input scores, we can obtain the monomial $x_1^5x_2^2$ by using $x_1^3y^2$ and gain $2e_j/b$ in scalar value. By convention scalar value is minus valuation. What is the increase in the tensor value when different entries gain different amounts?

We first take many copies of the tensor and project to fixed total degrees across the copies, losing little in value per copy. The derivatives in Section 12.4 determine these totals per copy in the limit. The totals alone give no useful lower bound for the gain. For example, the powers of $x_1$ and $x_2$ could occur in disjoint sets of copies. We use invertible linear changes of variables among the copies of each input to bound the gain from below by its average over all distributions of the totals, up to an error tending to zero. The determinant of a diagonal matrix will give exactly this average.

We take the number of copies to infinity first. In this order the cost per copy of selecting the total degrees tends to zero even though the bound for this cost depends on the positions of the rear taps. The resulting symmetry argument must work for arbitrarily high degrees at fixed precision. Section 13.4 will control the denominators in the interpolation needed for this step.

### 13.1. The gain on a power index

Write $x_1,\ldots,x_k$ for the fresh ring inputs at temperature zero and $y=\prod_{i=1}^k x_i^{a_i}$, with $a_i$ positive integers. Fix the rescaling index $b$, the precision $N$ of the local limit system and the size of the square for the rear taps. Thus $R$ here is the single ring $R_N$ of Definition 7.7. Each input has its own summation variable in this ring, common to all its queries. Write $\Pi$ for the local tensor functional extended as in Section 7.4. Include in the valued coefficient field a formal variable of each real weight from the outset. Each calculation uses only finitely many, and adjoining variables preserves the previous values. This gives us scalars of half the valuation of any nonzero scalar in the midpoint argument of Section 13.3.

Let $T$ be the tensor with these rear taps, the taps at zero and all the input queries of Section 12.3. Let $T^+$ also include the queries on $y$ at the selected lines $j\in\mathcal J$.

At line $j$ the power legs lie at the common temperature $h_j$. The score of input $i$ is $s_{ij}=c_{ij}/b$. At a selected line the score of $y$ is

$$
s_{*j}=\frac{\sum_i a_i c_{ij}-e_j}{b}>0 .
$$

Write $u_{ij},u_{*j}$ for the corresponding scalars of these valuations. The query of Section 7.2 uses an integral lift $\widetilde x_i$ and a scalar $\eta$ of valuation $N$. Use the same lifts and the same $\eta$ for all queries. Suppressing $j$, put $\widehat x_i=\widetilde x_i+\eta z_i$. At power index $q_i$ the entries at the floor are the coefficients in $z_i$ of $(u_{ij}\widehat x_i)^{q_i}$. Each query has its own error variable.

**Definition 13.1 (Recoverable exponent on a selected line).** Given power indices $q=(q_1,\ldots,q_k)$ at a selected line, we may use a power of $y$ up to the largest integer $m$ for which $a_i m\le q_i$ for all $i$. Put

$$
m(q)=\min_i\left\lfloor\frac{q_i}{a_i}\right\rfloor,\qquad
 \gamma_j=\frac{u_{*j}}{\prod_i u_{ij}^{a_i}} .
$$

Integral maps at each point take $T^+$ to $T$ with each entry multiplied by $\gamma_j^{m(q)}$ at each selected line $j$. This scalar has value $e_jm(q)/b$. The value of the rescaled tensor is therefore a lower bound for $\Pi(T^+)$. We describe the maps first.

<!-- page 123 -->

At $h_je$ the row indexed by $q$ of our map selects the input indices $q_i-a_im(q)$ and the output index $m(q)$. At the floor replace the output error variable by

$$
\frac{\prod_i\widehat x_i^{a_i}-\widetilde y}{\eta}.
$$

This polynomial is integral. The constant term of the numerator has valuation at least $N$, and every other term contains $\eta$. The floor taps determine the coefficients of the substitution, which acts linearly on coefficient arrays, independently of the power indices. We can now drop the extra tap of $y$. The identity

$$
\prod_i \widehat x_i^{q_i-a_i m(q)}
       \left(\prod_i\widehat x_i^{a_i}\right)^{m(q)}
       =\prod_i\widehat x_i^{q_i}
$$

leaves precisely the claimed scalar multiplier.

These operations obey the truncation convention of Section 3.1. For a finite range of target powers the selected source powers are bounded, so we need only finitely many source coefficients at the floor. Also $\sum_i(q_i-a_i m(q))+m(q)\ge \sum_i q_i/\sum_i a_i$. The source scores are positive, and the final error index of input $i$ is bounded by $q_i$. These facts give the required exponential decay after the change of scalars.

The multiplier varies with the power indices. To relate these scalar values to the value of the tensor we will use a determinant on a finite-dimensional space of monomials. We obtain such a space by fixing total degrees across copies.

### 13.2. Choosing the total degrees

**Definition 13.2 (Projection to a multidegree).** Take $n$ copies of $T$. For each input $i$ and line $j$, project to a fixed sum $d_{ij}$ of the $n$ power indices. Denote the resulting tensor by $T_{\mathbf d}$. At each $h_je$ group the corresponding power legs into one leg. Its indices are tuples of weak compositions, one for each $i$. A weak composition of $d_{ij}$ is an $n$-tuple of nonnegative integers of sum $d_{ij}$, or equivalently an exponent vector for a monomial of total degree $d_{ij}$ in $n$ variables.

The projected tensor is finite. For each $i,j$, a product of powers of total degree $d_{ij}$ has degree at most $d_{ij}$ in its $n$ error variables together. At the floor we keep just these coefficients. Dropping or restoring the other, zero, coordinates preserves the value by integral maps in both directions.

We can choose nonzero projections satisfying

$$
0\le \delta_n:=\Pi(T)-\frac1n\Pi(T_{\mathbf d})\longrightarrow 0
 \qquad(n\longrightarrow\infty) \tag{13.1}
$$

for the parameters fixed above. To see this, first truncate all individual indices at a fixed $D$ large enough that the truncation is nonzero. If there are $s$ lines, its $n$-fold power is the sum of the inclusions of at most $(nD+1)^{ks}$ projections. By the ordinary sum bound of Section 1.2, at least one projection has value per copy at least the truncation value less

$$
\frac{ks\,W(S)\log(nD+1)}{n},
$$

where $S$ is the fixed set of points, including the rear taps. This projected truncation itself comes by projection from the full block at the same total degrees. Thus the lower limit of the supremal block value per copy is at least every truncation value. All blocks have value per copy at most $\Pi(T)$ by projection. Taking the supremum over $D$ and choosing blocks within $1/n$ of the supremum per copy proves (13.1).

<!-- page 124 -->

We next locate the degrees of any blocks satisfying (13.1). Keep $b$ fixed. First let $n$ tend to infinity, then enlarge the rear square and finally let $N$ tend to infinity. Write $A_{ij}$ for the negative score derivative in (12.8). For every input and every line, including the unselected lines,

$$
\frac{d_{ij}}{n}\longrightarrow A_{ij}. \tag{13.2}
$$

We use the iterated ultrafilter of Section 5.6, taking nonprincipal ultrafilters on the positive integers for the first two limits. In particular (13.2) asserts convergence in the iterated limit, without requiring the individual degrees to converge at the first stage.

For the proof let $P(t)$ be the ordinary value of $T$ with just one score $s_{ij}$ changed to $s_{ij}+t>0$. Change only the corresponding scalar. On the chosen block this changes the value by exactly $-t d_{ij}$, so

$$
P(t)-P(0)\ \ge\ -t\,\frac{d_{ij}}{n}-\delta_n .
$$

In particular, taking $t=-s_{ij}/2$ gives

$$
\frac{d_{ij}}n\le
 \frac{2}{s_{ij}}\bigl(P(-s_{ij}/2)-P(0)+\delta_n\bigr).
$$

Thus for every line the ratio is bounded as $n$ grows with $b,N$ and the rear square fixed. This bound may depend on all three.

The rear subtractions cancel in $P(t)-P(0)$, giving a difference of cone values in the second limit. The seed values tend to zero in the third limit by Lemma 7.5. Since the inputs are fresh, their increments equal their capacities. Thus the limiting difference is $V_i(t)-V_i(0)$, where $V_i(t)$ is the capacity of the join of the queries on input $i$ with the indicated score change. In particular the preceding upper bound has a finite limit, so the iterated ultralimit $a=\lim d_{ij}/n$ is finite. For $0<t<s_{ij}$ the bounds at $t$ and $-t$ give

$$
-\frac{V_i(t)-V_i(0)}t\ \le\ a\ \le\
 \frac{V_i(-t)-V_i(0)}t .
$$

Both sides tend to $A_{ij}$ by the derivative calculation in Section 12.4. This proves (13.2).

When we later let $b$ grow, we will use $A_{ij}=O(b)$ for all these lines. Every interval of activity lies above some fixed $r_0>0$ independent of $b$. By the boundedness of $\phi$ in Section 7.7, even for the unbounded last interval we have

$$
A_{ij}\le b\,\omega_i\sup\phi
                 \int_{r_0}^{\infty}\frac{dr}{r^2}=O(b).
$$

### 13.3. A determinant bound from linear symmetries

If all basis vectors on a leg are rescaled by the same scalar, the value of the tensor increases by the value of that scalar. For a diagonal rescaling with different scalars, the value of the determinant divided by the dimension gives their mean value. The next lemma gives conditions under which this mean is a lower bound for the increase, up to a controlled error. We allow general invertible matrices in order to vary the rescaling in the proof.

**Definition 13.3 (Isometries and log singular values).** Use the valued field of Section 13.1. An isometry is a square matrix over its valuation ring with inverse over that ring. For an invertible matrix $M$ over the field put $a_0=0$ and let $a_l$ be the maximum scalar value of its minors of size $l$. The log singular values are $a_l-a_{l-1}$, in order of increasing $l$.

<!-- page 125 -->

Their sum is $\Pi(\det M)$. For a tuple $L$ of matrices acting on distinguished legs of a tensor $T_0$, write $LT_0$ for the result of applying $L_j$ on each such leg $j$ and the identity on every other leg. We multiply tuples componentwise.

**Lemma 13.4 (Determinant lower bound).** Let $T_0\ne0$ be a finite tensor over the valued coefficient field of Section 13.1, with value group $\mathbb R$ and the Gauss extension $\Pi$ specified there. On distinguished legs of dimensions $D_j$ let $L=(L_j)_j$ range over tuples of invertible matrices. Suppose a set $\mathcal U$ of tuples of isometries satisfies

$$
\Pi(LUT_0)=\Pi(LT_0)
 \qquad(L\text{ arbitrary},\ U\in\mathcal U).
$$

For each $j$, suppose each matrix unit on leg $j$ is a linear combination of the $U_j$, $U\in\mathcal U$, with scalar coefficients of value at most $E_j$. Then

$$
\Pi(LT_0)-\Pi(T_0)\ \ge\
 \sum_j\left(\frac{\Pi(\det L_j)}{D_j}-E_j\right). \tag{13.3}
$$

The invariance hypothesis is simultaneous across the legs. The spanning hypothesis is separate on each leg, and allows different linear combinations on different legs. To see how the two work together, we shall replace $L$ by a tuple $M$ with the same determinant values and no larger tensor value. A midpoint argument using invariance will make each $MUM^{-1}$ nearly integral. Spanning then controls conjugation by $M_j$ on all matrix units, which bounds the spread of the log singular values of $M_j$ about their mean.

*Proof.* For an invertible matrix $M$ diagonalize by isometries on the two sides, pivoting each time on an entry of greatest scalar value in the remaining square. Indeed the ratios used to eliminate other entries are then integral. The diagonal values, rearranged in decreasing order, are precisely the log singular values of Definition 13.3. Indeed their first $l$ terms sum to $a_l$ on the diagonal and the maximum is invariant under isometries by Cauchy–Binet applied in both directions. In particular the log singular values are well defined. Let $f(M)$ be the sum of their squares, adding over all legs for a tuple. We will choose $M$ to nearly minimize $f$ subject to preserving the determinant values and keeping $\Pi(MT_0)$ at most $\Pi(LT_0)$. By invariance $MU$ is equally good for each $U\in\mathcal U$. What we need is a midpoint of $M,MU$ that still satisfies the constraints and decreases $f$ by at least $\tfrac14 f(MUM^{-1})$. Near minimality will force this last quantity to be small.

*Midpoints.* Given tuples $A,B$, we construct a tuple $C$ with each determinant value equal to the mean of the two corresponding values, and with

$$
\begin{aligned}
\Pi(CT_0)&\le \tfrac12\bigl(\Pi(AT_0)+\Pi(BT_0)\bigr), \qquad \text{(13.4)} \\
f(C)&\le \tfrac12\bigl(f(A)+f(B)\bigr)-\tfrac14 f(BA^{-1}). \qquad \text{(13.5)}
\end{aligned}
$$

The second inequality has the form of the midpoint inequality for squared distance in the Bruhat–Tits building. Over a complete nonarchimedean field use the ordinary Euclidean norm on the vector of relative log singular values. With this normalization the norm $x\mapsto\|Mx\|_\infty$ has squared distance $f(M)$ from the coordinate norm on one leg [6, Theorem 3.1 and Example 3.2]. We prove both inequalities directly for our valued field.

On each leg write $BA^{-1}=P\Delta Q$ with $P,Q$ isometries and $\Delta$ diagonal. Replacing $A,B$ by $QA,P^{-1}B$, respectively, makes $B$ a row scaling of $A$ and leaves all quantities on the right unchanged. Form $C$ from $A$ by row scalings of half the respective scalar values, available in the field of Section 7.4 since it allows formal variables of arbitrary real weight. This gives the determinant assertion. For (13.4) temporarily adjoin a fresh formal variable for each row of each $A_j$. The coefficient formula (2.4), used as in Section 7.4, leaves the values of tensors over the original field unchanged. Clear a common denominator of $AT_0$, independent of the new variables, and scale each row by its variable. The resulting polynomial tensor has value convex in the new weights, and clearing changes this value by a constant. Take weights zero at one endpoint and the valuations of the diagonal entries of $\Delta$ at the other. At the endpoints and midpoint we can replace the formal row scalars by the corresponding scalars defining $A,B,C$, since each ratio is a unit and hence gives a diagonal isometry. This proves (13.4) for the original tuple $C$.

<!-- page 126 -->

To verify (13.5), we want to keep both endpoints as row scalings of the midpoint. We therefore use only row permutations and right isometries to put each midpoint matrix into lower triangular form. At each step select a pivot of greatest value, move it to the first available position and clear the rest of the pivot row by column operations. Leave the entries below the pivot in place. Each has value at most that of the pivot and can later be eliminated by integral row operations, starting with the first column. The resulting triangular diagonal therefore gives the log singular values of $C$. Apply the same permutation and right operations to the endpoints. They are triangular too, with diagonal values $c_l-t_l/2$ and $c_l+t_l/2$, where the $c_l$ are the midpoint diagonal values and $t_l$ the values of the relative row scalings.

For a triangular matrix the diagonal values are majorized by the log singular values. In fact any $l$ diagonal entries give a principal minor whose value is the sum of their values, and the totals agree by the determinant. Thus the sum of the squares on the diagonal is at most the sum of squared log singular values. For instance, with the two lists of values $x,y$ decreasing, $x$ majorized by $y$, sum $(y_l-x_l)(y_l+x_l)$ by parts, using the nonnegative partial sums of $y-x$ and their zero total. Averaging the endpoint bounds now gives (13.5), since the extra sum of squares is $\sum_l t_l^2/4$ on each leg.

*Approximate minimization.* Fix $L$ and $\varepsilon>0$. Among tuples with the same determinant values as $L$ and $\Pi(MT_0)\le\Pi(LT_0)$, choose $M$ with $f(M)$ within $\varepsilon$ of its infimum. The set contains $L$ and $f\ge0$. For each $U\in\mathcal U$, the tuple $MU$ also belongs to the set and $f(MU)=f(M)$. The midpoint of $M,MU$ belongs to the set by (13.4), so its value of $f$ is at least $f(M)-\varepsilon$. Hence (13.5) yields

$$
f(MUM^{-1})\le4\varepsilon .
$$

The value of every entry of $M_jU_jM_j^{-1}$ is at most $2\sqrt\varepsilon$, by the first log singular value. The spanning assumption and the ultrametric inequality give the bound $E_j+2\sqrt\varepsilon$ for every entry of $M_j X M_j^{-1}$ when $X$ is integral. Write $M_j=P\operatorname{diag}(d_1,\ldots,d_{D_j})Q$ with $P,Q$ isometries and the diagonal values decreasing. Taking the integral matrix $X=Q^{-1}E_{1,D_j}Q$, where $E_{1,D_j}$ is a matrix unit, we get

$$
M_jXM_j^{-1}=(d_1/d_{D_j})P E_{1,D_j}P^{-1}.
$$

The greatest entry value of $P E_{1,D_j}P^{-1}$ is zero by integrality in both directions. Hence the difference of the extreme log singular values is at most $E_j+2\sqrt\varepsilon$.

The mean log singular value of $M_j$ is $\Pi(\det L_j)/D_j$. The value of any entry of $M_j^{-1}$ is consequently at most

$$
-\frac{\Pi(\det L_j)}{D_j}+E_j+2\sqrt\varepsilon .
$$

Use the bound for maps at a point of Section 1.2 for these inverses to pass from $MT_0$ to $T_0$. Since $\Pi(MT_0)\le\Pi(LT_0)$, letting $\varepsilon$ decrease to zero proves (13.3). ∎

<!-- page 127 -->

### 13.4. Symmetries of the degree projection

We verify the two hypotheses of Lemma 13.4 for $T_0=T_{\mathbf d}$, with the grouped power legs on the selected lines distinguished. Recall that $K_N$ is the number field in the definition of the ring $R$ in Section 7.4. For each input choose

$$
g_i\in\mathrm{GL}_n(K_N\cap\mathcal O).
$$

A change of the $n$ copies of an input acts on its power indices through the corresponding change of monomials.

**Definition 13.5 (Action on the power indices).** For $g\in\mathrm{GL}_n(K_N\cap\mathcal O)$ and $d\ge0$ integral, define $U_d(g)$ by $U_d(g)(X^\alpha)_{|\alpha|=d}=((gX)^\alpha)_{|\alpha|=d}$ on the column of monomials of degree $d$. For the grouped leg on line $j$ take

$$
U_j=\bigotimes_i U_{d_{ij}}(g_i).
$$

Expanding the monomials for $g$ and $g^{-1}$ shows that $U_d(g)$ is an isometry. Thus so is each $U_j$.

*Invariance.* Use the same $g_i$ across all lines, including the unselected ones, since the lines for input $i$ share its tapped assignment. The assignments of the $n$ copies for input $i$ form a vector $x\in R^n$. Reduction of $g_i$ gives an invertible matrix over $R$, so $y=g_i x$ reindexes this vector bijectively. At the power leg the action has changed the arguments to $u_{ij}g_i(\widetilde x+\eta z)$, with $z$ now an $n$-tuple. At the floor make the substitution

$$
z\longmapsto g_i^{-1}
       \left(z+\frac{\widetilde y-g_i\widetilde x}{\eta}\right).
$$

This is the integral substitution of Section 7.2. It yields the required arguments $u_{ij}(\widetilde y+\eta z)$ and preserves the bound $d_{ij}$ on total error degree. Update the taps of $x$ to taps of $y$, also at the rear points. Each such point sees all $n$ copies of the input it records. The resulting tensor is $T_{\mathbf d}$ by reindexing the sum.

Thus the action on the selected legs can be compensated by integral maps on the remaining legs. Those maps commute with any $L$ on the selected legs, proving $\Pi(LT_{\mathbf d})\le\Pi(LUT_{\mathbf d})$. Using the inverse symmetry with $LU$ in place of $L$ proves equality.

*Spanning with a valuation bound.* It remains to isolate a single matrix unit on a grouped leg. The error in Lemma 13.4 is paid once on that leg, so we need the coefficient bound divided by $n$ to tend to zero as $b\to\infty$, even for degrees of order $bn$. Put $\Lambda=\sup_b b\lambda_b<\infty$ as in Section 10.1, so that $w=\operatorname{val}(p)=\lambda_b\log p\le\Lambda(\log p)/b$. For fixed $b$, all sufficiently large $N$ have $\pi=p^{1/b}\in K_N$. We claim that the bounds in Lemma 13.4 can be taken to be

$$
E_j=C_p w\sum_i\left[
        n\bigl(1+\log(1+d_{ij}/n)\bigr)+d_{ij}/b\right] \tag{13.6}
$$

for a constant $C_p$ depending only on $p$. Since the $g_i$ can be chosen independently for different inputs, it suffices to prove the bound for one factor $U_d(g)$. Indeed the coefficients for the tensor product of matrix units are products of the separate coefficients. For this spanning argument we can work on one line at a time. The actions of the chosen $g_i$ on the other lines need not be prescribed.

For degree $d=0$ use the identity. Otherwise let $\alpha,\gamma$ be the desired row and column exponent vectors. To isolate that matrix unit we need a monomial in the entries of a change of variables. Its exponents must account both for the powers before substitution and for the powers afterwards. Choose a table $m=(m_{rs})$ of nonnegative integers with row sums $\alpha$, column sums $\gamma$ and at most $2n$ nonzero entries. To do so, partition an interval of length $d$ consecutively into lengths $\alpha_r$ and, separately, into lengths $\gamma_s$. The intersection lengths give the table, and the two lists of internal division points have at most $2n-2$ points in total. Consider $U_d(1+Z)$ as a matrix polynomial in the entries of the matrix $Z$. The coefficient of $Z^m=\prod_{rs}Z_{rs}^{m_{rs}}$ is the desired matrix unit times

$$
C_m=\frac{\prod_r\alpha_r!}{\prod_{rs}m_{rs}!}.
$$

<!-- page 128 -->

Indeed the term has full degree $d$ in $Z$, so every factor in the expansion must use $Z$. The row sums specify the original monomial and the column sums specify the resulting one. Writing $s_p(l)$ for the sum of the base $p$ digits of $l$, we have

$$
\begin{aligned}
\operatorname{val}(C_m)
 &=\frac{w}{p-1}
       \left(\sum_{rs}s_p(m_{rs})-\sum_r s_p(\alpha_r)\right)\\
 &\ll_p w n\bigl(1+\log(1+d/n)\bigr).
\end{aligned}
$$

The equality follows from Legendre's formula $\operatorname{ord}_p(l!)=\sum_{t\ge1}\lfloor l/p^t\rfloor$. For the bound, use $s_p(l)\ll_p 1+\log(1+l)$ on the list of positive entries padded to length $2n$, and apply concavity of the logarithm.

The multinomial factor therefore costs only $O_p(wn\log(2+d/n))$ upon division. We still have to control the denominators in interpolation. We extract the coefficient using only matrices $1+Z$ integral and invertible over $K_N\cap\mathcal O$. For each variable $Z_{rs}$ apply a divided difference of order $h=m_{rs}$. For distinct nodes $t_0,\ldots,t_h$ this functional is

$$
f\longmapsto \sum_{l=0}^h
            \frac{f(t_l)}{\prod_{q\ne l}(t_l-t_q)}.
$$

By Lagrange interpolation it extracts the coefficient of $X^h$ from any polynomial $f(X)$ of degree at most $h$, giving zero for smaller degrees. In the product of these functionals all unwanted monomials of total degree at most $d$ vanish, since some exponent is less than its prescribed order. This is the coefficient formula of Schauz [26, Theorem 3.3(i)] and Karasev and Petrov [17, Theorem 4], applied entry by entry.

At fixed $N$ the residue field of $K_N$ is finite, while the orders of interpolation can grow with $n$. We cannot count on nodes with distinct residues. Using nodes $pl$ would allow a denominator cost of order $wd$, which need not vanish per copy. We use the $b$-th root $\pi$ of $p$ to reduce the valuation of each difference by a factor of $b$. For $l=\sum_{v\ge0}l_v p^v$ with $0\le l_v<p$, take

$$
t_l=\pi\sum_{v\ge0} l_v\pi^v .
$$

All evaluations of $1+Z$ reduce to the identity modulo the maximal ideal. The first differing digit of $l,q$ gives

$$
\operatorname{val}(t_l-t_q)
   =\frac{w}{b}\bigl(1+\operatorname{ord}_p(l-q)\bigr).
$$

Thus the value of the multiplier at node $l$ in order $h$ is

$$
\frac{w}{b}\left(h+\operatorname{ord}_p(l!(h-l)!)\right)
 \le \frac{p}{p-1}\frac{wh}{b}. \tag{13.7}
$$

The orders sum to $d$, so coefficient extraction contributes $O_p(wd/b)$ in the values of the multipliers. Dividing by $C_m$ gives the other term of (13.6). This proves the claim.

<!-- page 129 -->

### 13.5. The limiting average over monomials

*Proof of Lemma 12.8.* Use the near-maximizing block from Section 13.2, at a precision $N$ large enough for $\pi\in K_N$. The simultaneous invariance and the separate spanning bounds for Definition 13.5 now allow us to apply Lemma 13.4 on this block. After applying the maps of Section 13.1 to the $n$ copies of $T^+$, project to this block. We obtain $LT_{\mathbf d}$, where on line $j\in\mathcal J$ the multiplier at an array of powers $(q_{i\nu})_{i,\nu}$, with $\sum_{\nu=1}^n q_{i\nu}=d_{ij}$, is

$$
\gamma_j^{\,\sum_{\nu=1}^n m((q_{i\nu})_i)} .
$$

Here $\nu$ indexes the copies. By projection, the determinant bound and (13.1),

$$
\Pi(T^+)-\Pi(T)
 \ \ge\ \sum_{j\in\mathcal J}
  \left(\frac{\Pi(\det L_j)}{nD_j}-\frac{E_j}{n}\right)-\delta_n , \tag{13.8}
$$

where $D_j$ is the dimension of the grouped leg.

For each $i$ draw a uniform weak composition of $d_{ij}$ into $n$ parts, independently across inputs, and write $Z_i$ for its first part. The determinant of a diagonal matrix uses every diagonal entry once. Averaging over the product basis and using symmetry among the $n$ parts therefore gives

$$
\frac{\Pi(\det L_j)}{nD_j}
   =\frac{e_j}{b}\,
     \mathbb E\min_i\left\lfloor Z_i/a_i\right\rfloor . \tag{13.9}
$$

The probability law here comes solely from the choice of basis for the determinant. In particular the argument needs no distribution of the tensor value over the entries of $T_{\mathbf d}$.

Keep $b$ fixed and use the iterated limit of Section 13.2 in $n$, the size of the rear square and $N$, in that order. For each positive integer $h$, counting compositions gives

$$
\Pr(Z_i\ge h)
  =\frac{\binom{d_{ij}-h+n-1}{n-1}}{\binom{d_{ij}+n-1}{n-1}}
  \ \longrightarrow\
    \left(\frac{A_{ij}}{1+A_{ij}}\right)^h
$$

by (13.2), with probability zero if $d_{ij}<h$. Thus the first part $Z_i$ converges in law to the geometric variable $G_i$ of mean $A_{ij}$ in Section 12.4. For $n\ge2$ the ratio is at most $(d_{ij}/(d_{ij}+n-1))^h$, as is seen by writing it as a product of $h$ factors. At fixed $b$ the ratios $d_{ij}/n$ are bounded on a large set for the iterated ultrafilter. Hence a uniform geometric tail controls the summation there. Independence gives

$$
\begin{aligned}
\mathbb E\min_i\left\lfloor Z_i/a_i\right\rfloor
 &=\sum_{h\ge1}\prod_i\Pr(Z_i\ge a_i h) \\
&\longrightarrow
 \left[\prod_i(1+1/A_{ij})^{a_i}-1\right]^{-1}. \qquad \text{(13.10)}
\end{aligned}
$$

The selected intervals have positive length, so $A_{ij}>0$.

The left side of (13.8) converges in the same iterated limit to the increment $D_b$ of the added queries. The subtractions for the rear taps cancel in the difference and the additional seed values tend to zero. The loss $\delta_n$ vanishes by construction. Finally, by (13.6) and $A_{ij}=O(b)$, the limit of $E_j/n$ is $O_{p,\Lambda}((1+\log b)/b)$, with the input data and the finite family of lines fixed. There are only finitely many selected lines before $b$ tends to infinity. Substituting (13.9) and (13.10) in (13.8) gives the degree estimate (12.9). ∎

<!-- page 130 -->

### 13.6. Passage from degrees to radii

*Proof of Theorem 12.2.* We now have a lower bound for the gain from reducing the query scores. Recall from Section 12.3 how a window furnishes these reductions. First take $T$ continuous and fix $\delta>0$, $0<\tau<1$ and $A<v_0<v_m<B$. Use the window $W$ of height $T(r)$ on $J_\delta(r)$ for $A\le r\le B$, zero elsewhere. On a sufficiently fine mesh $v_0<\cdots<v_m$ put

$$
e_j=\tau v_{j-1}\min_{[v_{j-1},v_j]}T,\qquad
 \mathcal J=\{j:1\le j\le m,\ e_j>0\}.
$$

Choose the jumps by Lemma 12.6. Then $C_b(0,\ldots,0;W)\ge D_b$, where $D_b$ is the subsequent increment of the queries with scores reduced by $e_j/b$ for $j\in\mathcal J$.

Keep the mesh and jumps fixed as $b$ tends to infinity. The left side tends to the increment of $W$ by Section 10.1, and the error in Lemma 12.8 vanishes. For input $i$, the finite interval of activity for query $j$ has endpoints $\rho_i(v_{j-1}),\rho_i(v_j)$ with $\rho_i=R_i/a_i$. Thus (12.8) gives

$$
\begin{aligned}
\lim_b A_{ij}/b
    &=\omega_i\int_{\rho_i(v_{j-1})}^{\rho_i(v_j)}\frac{dr}{r^2}
      =a_i\omega_i D_{ij},\\
 D_{ij}&=\frac1{R_i(v_{j-1})}-\frac1{R_i(v_j)}>0 .
\end{aligned}
$$

Indeed $\phi(\|\xi\|/b)$ tends uniformly to one there. In particular,

$$
\lim_b b\left[\prod_i (1+1/A_{ij})^{a_i}-1\right]
                  =\sum_i \frac1{\omega_i D_{ij}} .
$$

Here the multiplicity $a_i$ in the first-order term cancels the factor $a_i$ from the input interval. By adding zero terms for the unselected finite intervals, our lower bound becomes

$$
\sum_{j=1}^m
                 e_j\left(\sum_i\frac1{\omega_i D_{ij}}\right)^{-1}. \tag{13.11}
$$

Now refine the mesh on $[v_0,v_m]$. At some point $w_{ij}$ in the $j$-th subinterval the mean value theorem gives

$$
D_{ij}=(v_j-v_{j-1})\,\frac{R_i'(w_{ij})}{R_i(w_{ij})^2}.
$$

All the ratios on the right are positive continuous functions on $[A,B]$, bounded above and away from zero. Since $e_j$ is $\tau v_{j-1}$ times the minimum of $T$ on the subinterval, (13.11) converges to $\tau$ times the integral in (12.1) over $[v_0,v_m]$. Exhaust $(A,B)$ by such compact intervals and let $\tau$ increase to one.

The increment can decrease by at most

$$
\int_A^B T(r)\,
         \omega\big(J_\delta(r)\setminus J(r)\big)\,\frac{dr}{r}
$$

when we remove the angular margin, by the window defect formula. This tends to zero with $\delta$. We have proved the result for the window $T(r)\mathbf 1_{J(r)}(n')$ on $[A,B]$, extended by zero, for continuous $T\ge0$. Approximate any bounded measurable $T\ge0$ by nonnegative continuous functions in $L^1([A,B],dr/r)$. The increments converge by the same defect formula, and the coefficient of $T$ in (12.1) is bounded relative to $dr/r$. Finally $F$ dominates this window almost everywhere, so monotonicity in Section 4.5 proves the claim. ∎

<!-- page 131 -->

**Corollary 13.6 (One input sector containing the others).** Suppose one input sector, say $I_1$, contains all the others. Then every window on $I_1$ at floor zero attains capacity on $\prod_i x_i^{a_i}$ for the fresh inputs of Theorem 12.2.

*Proof.* For a constant rectangle on the whole sector $I_1$ take $R_i(r)=m_i r$ with positive $m_i$ summing to one. Then $J(r)\subseteq I_1$, and as $m_1$ tends to one the harmonic mean tends to $\omega_1$. For $k=1$ take $m_1=1$ directly. This proves equality for the rectangle. Every window in question is bounded above by such a rectangle. Its deficit must vanish by the monotonicity of deficit in Section 4.5. ∎

### 13.7. Exact window increments for polynomial values

In a common sector each nonconstant monomial on fresh inputs attains capacity by Corollary 13.6. Multiplying it by a scalar $c$ replaces the requested height $F$ by $(F-k(c)/r)_+$ under pullback. What happens when we add several such terms? The next theorem says that a single term of least rescaled valuation among the nonconstant terms already predicts the increment of the sum. We will isolate one such term by a weighted change of variables. This works even when the coefficient of that term fails to divide the others in the ring of scalars.

For example, take $b\lambda_b\log p=2$. At each $b$ let the generators in Definition 7.7 be two independent indeterminates $U_b,V_b$ of weight $1/b$. Write $U,V$ for the resulting scalars. In

$$
UX^2+VY+pX^3
$$

the terms of least rescaled valuation are $UX^2$ and $VY$. Neither coefficient divides the other in the scalar ring. We will first discard $pX^3$ because $k(p)=2>1$. Among the remaining terms, ordinary degree already singles out $UX^2$.

**Theorem 13.7 (Polynomial window increments).** In a rescaled limit system let $x_1,\ldots,x_d$ be independent fresh ring variables in a common sector $I$, tapped at zero. Let $P(X)=\sum_\nu c_\nu X^\nu$ be a polynomial with a fixed finite set of exponents $\nu\in\mathbb Z_{\ge0}^d$ and scalars of the system as coefficients. With $k(c)$ the rescaled valuation of Section 10.1, set

$$
\beta=\min_{\nu\ne0} k(c_\nu),
$$

where the minimum of the empty set is $+\infty$. For every window $F$ on $I$ at floor zero, the increment $C_P(F)$ of reading it on $P(x)$ is

$$
C_P(F)=\int_{I\times(0,\infty)}
           (F(\xi)-\beta/r)_+\,d\omega(n)\,\frac{dr}{r},
 \qquad \xi=rn'. \tag{13.12}
$$

We interpret the integrand as zero for $\beta=+\infty$. In particular all such windows have increments equal to their capacities if and only if $\beta=0$.

*Proof.* *The free part of the window.* The constant term is tapped at every temperature, so it can be removed by the additive rule of Section 4.3. For any $F$ the clipped window $G_F=\min(F,\beta/r)$ is supplied on $P(x)$. Indeed, each nonconstant monomial $x^\nu$ is tapped at zero, and pulling $G_F$ by its coefficient gives the floor by Theorem 10.3. Now use additivity. The defect of $F$ over $G_F$ gives the upper bound in (13.12) and proves the formula for $\beta=+\infty$.

Assume $\beta<\infty$, and denote by $P_0$ the sum of the nonconstant terms whose coefficients have rescaled valuation $\beta$.

<!-- page 132 -->

*Reduction to a rectangle.* Our remaining task is to prove, for $0<A<B$ and $H>0$, the claim

$$
C_{P_0}(M)=\omega(I)\int_A^B (Hr-\beta)_+\,\frac{dr}{r^2},
 \qquad M(\xi)=H\mathbf 1_{\{A<r<B\}}. \tag{13.13}
$$

To see why this suffices, first choose such a rectangle $M\ge F$. On $P_0(x)$ one may adjoin $G_M$ for free to $F$. The defect bound for passing from their join to $M$ gives

$$
C_{P_0}(M)-C_{P_0}(F)
    \le\int\bigl(M-\max(F,G_M)\bigr)\,d\mu_* .
$$

Subtracting this bound from (13.13) gives a lower bound with integrand

$$
(M-G_M)-\bigl(M-\max(F,G_M)\bigr)
    =(F-G_M)_+=(F-\beta/r)_+,
$$

since $F\le M$. Thus the claim implies the formula for $P_0$ on every window.

To restore the terms of larger rescaled valuation, move a little way from the free window $G_F$ towards $F$. Put $F_\tau=G_F+\tau(F-G_F)$ for $0\le\tau\le1$. For each omitted nonconstant term $c_\nu X^\nu$ we have $k(c_\nu)>\beta$. Since $rF_\tau\le\beta+\tau\sup rF$ and there are only finitely many terms, a single $0<\tau<1$ gives $rF_\tau\le k(c_\nu)$ for all of them. Thus $F_\tau$ is supplied on every omitted term by the scalar rule. Addition and subtraction of their sum give

$$
C_P(F_\tau)=C_{P_0}(F_\tau)=\tau\int(F-G_F)\,d\mu_* ,
$$

using the conclusion for $P_0$ in the second equality. The function $\tau\mapsto C_P(F_\tau)$ is convex by Lemma 12.4 with zero input profiles, passing to the rescaled limit by Section 5.6. All increments in this comparison are bounded by the respective capacities. Since $C_P(G_F)=0$, convexity gives $C_P(F)\ge C_P(F_\tau)/\tau$, as desired.

*Proof of the rectangular claim.* We choose weights so that $P_0$ has a unique term of greatest weighted degree. These weights serve two purposes. They determine the input profiles needed to supply a common reading on all the terms, and they let us isolate the leading term by interpolation on the degree projection. The valuation of its coefficient will subtract $\beta$ from the gain in the energy of a query.

*Choosing the profiles.* Choose positive integers $t_i$ so that the weighted degrees $\sum_i t_i\nu_i$ of the terms of $P_0$ are distinct. For example one can take consecutive powers of an integer greater than all exponents. Write $c_*X^\alpha$ for the leading term, put $D_0=\sum_i t_i\alpha_i$ and set $\sigma_i=t_i/D_0$. Thus $\sum_i\sigma_i\alpha_i=1$, and every term has $\sum_i\sigma_i\nu_i\le1$.

As in Section 12.2, we work first at fixed rescaling index $b$ in the rescaled coordinates. Each retained coefficient has finite rescaled valuation $\beta$, so we may restrict to an outer-large set where all the finitely many $c_{\nu,b}$ in $P_0$ are nonzero, including the leading coefficient $c_{*,b}$. Take interior knots $A<v_0<\cdots<v_m<B$ and the function $g$ of (12.2). Define $g_i(u)=\sigma_i g(u/\sigma_i)$. For any term of $P_0$ and a sum $r=\sum_{i,l}r_{il}$ with $1\le l\le\nu_i$, Jensen's inequality gives

$$
g(r)\le\sum_{i,l}g_i(r_{il}).
$$

Indeed use weights $\sigma_i$ on $r_{il}/\sigma_i$ and the remaining weight on zero, where $g$ vanishes. By the product and scalar rules of Sections 9.1 and 8.1, the input profiles $g_i(r)/r$ thus supply $g(r)/r$ on every term, hence on $P_0(x)$. The argument holds for every common positive scaling of the jumps of $g$. Consequently the convexity proof of (12.4) applies to $P_0(x)$ with window $M$.

<!-- page 133 -->

Fix $0<\lambda<1$. On $[v_{j-1},v_j]$ write the active line of $g$ as $h_jr-c_j$, and set $e_j=\lambda H v_{j-1}$. Select the indices $1\le j\le m$ for which $e_j>\beta$. For a sufficiently large common scaling of the jumps, leaving the $e_j$ fixed, we have $c_j>e_j$ and

$$
(h_jr-c_j+e_j)_+\le g(r)+r M(\xi)
       \qquad(j\text{ selected}).
$$

In a neighborhood of its active interval we have $rM(\xi)>e_j$. Outside that neighborhood the gap between $g$ and the line has a positive lower bound before scaling, since the slopes increase strictly at both endpoints. This proves the inequality on the whole sector. Thus for a lower bound we may use the subsequent increment of the queries on $P_0(x)$ with scores $(c_j-e_j)/b$ after the input queries of scores $\sigma_i c_j/b$. The latter use all $m+1$ lines, including the one active on the unbounded last interval, as required for the profiles $g_i(r)/r$.

*Extracting the highest weighted degree.* For a monomial the maps of Section 13.1 produced a diagonal rescaling on each power leg. For $P_0$ we will obtain this same rescaling as the leading coefficient of a tensor polynomial. Use the near-maximizing projection for these input queries, with the notation of Section 13.2. The argument there applies to all inputs, including those absent from the leading term, since it uses only the input profiles and their score derivatives. At a selected line repeat the local maps of Section 13.1, now with

$$
m(q)=\min_{i:\,\alpha_i>0}\left\lfloor q_i/\alpha_i\right\rfloor .
$$

Select the residual input powers $q_i-\alpha_i m(q)$ and output power $m(q)$. The substitution for the output error variable is

$$
\bigl(P_0(\widehat x)-\widetilde{P_0(x)}\bigr)/\eta .
$$

Evaluate this polynomial using the coefficients at index $b$. These scalars are integral and reduce to the prescribed coefficients for large $N$, so the substitution is integral. At the floor we keep the taps of all inputs and discard the extra tap of $P_0(x)$. Apart from the score scalars, the entry now represents the polynomial

$$
\prod_i\widehat x_i^{q_i-\alpha_i m(q)} P_0(\widehat x)^{m(q)}.
$$

In the arguments $\widehat x_i$ it has weighted degree at most $\sum_i t_i q_i$, and its top term is $c_{*,b}^{m(q)}\prod_i\widehat x_i^{q_i}$. The unselected lines use just the original monomials. Across all copies and lines on the chosen block the total weighted degree is bounded by

$$
D=\sum_{i,j}t_i d_{ij}.
$$

We perform these maps directly for this finite block. The selected source powers are bounded, so we can take all their error coefficients and make the indicated substitutions. A term of lower weighted degree may have a larger exponent in one variable than the leading term. We therefore retain all coefficients of total error degree at most $D$ across the inputs, lines and copies. These give the entire polynomial in the error variables since every $t_i\ge1$.

To isolate the coefficient of total weight $D$ we will scale each $\widehat x_i$ by $u^{t_i}$ with the same $u$ for all the copies and lines. For a unit $u$ of $K_N\cap\mathcal O$, reindex input $i$ at all its taps as $y_i=u^{-t_i}x_i$ in each copy. At its floor substitute in each error variable

$$
z_i\longmapsto u^{t_i}z_i+
             \frac{u^{t_i}\widetilde y_i-\widetilde x_i}{\eta}.
$$

<!-- page 134 -->

These integral affine substitutions preserve the degree bound $D$ and replace $\widehat x_i$ by $u^{t_i}(\widetilde y_i+\eta z_i)$. After renaming the summation variables to $y$, the taps and the chosen lifts of $y$ are independent of $u$. The resulting tensor is consequently the evaluation of a tensor polynomial in $u$ of degree at most $D$. Its coefficient at degree $D$ uses the leading term in every selected factor. It is exactly the diagonal scaling of $T_{\mathbf d}$ of Section 13.5 with $\gamma_j$ replaced by

$$
c_{*,b}\frac{u_{*j}}{\prod_i u_{ij}^{\alpha_i}} .
$$

Zero padding in the error indices can be removed by projection.

To extract this coefficient take the $D+1$ nodes of Section 13.4 translated by $1$, all units. Each evaluated tensor comes by integral maps from the same $n$ copies with the output queries attached. Translation preserves the differences of the nodes. By (13.7) and the ordinary sum bound, the additional loss in (13.8), per copy, is at most

$$
\frac{W(S)\log(D+1)}{n}+\frac{p}{p-1}\frac{wD}{bn}.
$$

With $b,N$ and the rear square fixed, $W(S)$ is fixed and $D/n$ is bounded by Section 13.2. Hence the first loss tends to zero as $n$ grows. In the iterated limit we use the estimate in that section for all lines, including the unselected ones. It gives $D/n\le Cb$ on a large set for the iterated ultrafilter, with $C$ independent of $b$ for all large $b$. The second loss is therefore $O(1/b)$ in the inner limits since $w=O(1/b)$.

*Evaluating the gain.* Since $c_{*,b}\ne0$, the extracted diagonal maps are invertible. We apply Lemma 13.4 to the same input block as before. In (13.9) the scalar gain per use becomes

$$
e_j/b-\operatorname{val}(c_{*,b})=\frac{e_j-\beta_b}{b},
   \qquad \beta_b=b\operatorname{val}(c_{*,b})\longrightarrow\beta .
$$

In (13.10) use only indices with $\alpha_i>0$ and exponents $\alpha_i$. The input line is active on $[\sigma_i v_{j-1},\sigma_i v_j]$, so Section 12.4 gives

$$
\frac{A_{ij}}b\longrightarrow
    \frac{\omega(I)}{\sigma_i}\left(\frac1{v_{j-1}}-\frac1{v_j}\right).
$$

Put $D_j'=1/v_{j-1}-1/v_j$. For each selected line the gain after the inner limits therefore satisfies

$$
\lim_b\frac{e_j-\beta_b}
 {b\left[\prod_{i:\,\alpha_i>0}(1+1/A_{ij})^{\alpha_i}-1\right]}
 =\frac{(e_j-\beta)\,\omega(I)D_j'}{\sum_i\alpha_i\sigma_i}
 =(e_j-\beta)\,\omega(I)D_j'.
$$

Both the interpolation loss and the error in (13.8) vanish in this limit. Summing, we obtain

$$
C_{P_0}(M)\ \ge\ \omega(I)
    \sum_{j=1}^{m}(\lambda H v_{j-1}-\beta)_+
                   \left(\frac1{v_{j-1}}-\frac1{v_j}\right).
$$

Here the omitted lines have zero summand. Let the mesh tend to zero, exhaust $(A,B)$ and let $\lambda$ tend to one. The sum converges to $\int_A^B (Hr-\beta)_+\,dr/r^2$, giving equality in the upper bound for $M$. This proves (13.13) and hence (13.12).

For $\beta>0$ a nonzero rectangle with sufficiently small $HB$ has zero increment, while for $\beta=0$ the formula is the capacity. ∎

<!-- page 135 -->

**Corollary 13.8 (Disjoint supports of the leading monomials).** Take the same inputs and a finite list of polynomials $P_\ell$ as in Theorem 13.7. Write $\beta_\ell$ for their respective minima, assumed finite. In each polynomial retain only the nonconstant terms of rescaled valuation $\beta_\ell$. Suppose that for one choice of positive integer weights $t_i$ each retained polynomial has a unique leading monomial, that all these monomials have the same weighted degree $D_0$, and that their exponent vectors $\alpha^{(\ell)}$ have pairwise disjoint supports. The joint increment of one arbitrary window $F_\ell$ at floor zero on each $P_\ell(x)$ is the sum of the right sides of (13.12).

*Proof.* For an empty list both sides vanish. Otherwise $D_0>0$ since the leading terms are nonconstant. The upper bound follows by adjoining all the free clipped windows and adding the individual defect bounds. For the reverse inequality first use the retained polynomials and a common rectangular window $M$. Use the same $\sigma_i=t_i/D_0$ and the same $g_i,g$ in the proof of Theorem 13.7. The input profiles supply the common added output profile on every retained polynomial. Thus the subsequent increment stays bounded by the sum of the rectangular capacities along the ray of slope jumps. By Lemma 12.4 it is nonincreasing along this ray.

On each line select the outputs with $e_j>\beta_\ell$. For each selected output take

$$
m_\ell=\min_{i:\,\alpha_i^{(\ell)}>0}
                  \left\lfloor q_i/\alpha_i^{(\ell)}\right\rfloor .
$$

The residual powers $q_i-\sum_\ell \alpha_i^{(\ell)}m_\ell$ are nonnegative by disjointness, taking $m_\ell=0$ for unselected outputs. Make all the error substitutions at the floor. The common degree $D_0$ ensures that the top degree of the product with the residual powers is again $\sum_i t_i q_i$. One interpolation as above therefore extracts the product of all the diagonal multipliers. Their scalar values add, so linearity of the determinant average gives the sum of the rectangular lower bounds. For arbitrary $F_\ell$ use a common dominating rectangle and add the separate defect bounds for reaching it from each $F_\ell$ joined with its free clipping. Finally choose a single sufficiently small $\tau>0$ for all omitted nonconstant terms, using the smallest positive valuation gap across the list and the largest $\sup rF_\ell$. If there are no such terms, any $0<\tau<1$ works. Convexity for the list of interpolated windows gives the result as for a single polynomial. ∎

For instance, Corollary 13.8 gives full joint capacity for $P_\ell=X_\ell^{a_\ell}+Q_\ell$, $1\le\ell\le d$, with positive integer exponents $a_\ell$, if every monomial $X^\nu$ in any $Q_\ell$ satisfies $\sum_i\nu_i/a_i<1$. Take the weights proportional to $1/a_i$.

The range of the input matters. Let $q$ be a positive power of the residue characteristic. On a fresh variable ranging over $R$, the polynomial $X^q-X$ attains full capacity for every window by Theorem 13.7. On the Teichmüller representatives of $\mathbb F_q$ it vanishes identically. To bound the increment on a product of such representatives we shall compare the two input ranges using the logarithmic periods of Section 10.3.

## 14. The deficit of multiplication over a finite field

Let $J$ lie strictly between the input sectors of a multiplication gate over $\mathbb F_q$. How close to capacity is a tap on its output when both inputs are fresh? The tap reads a fragment of the product on $J$. By Example 6.22 we can work directly with the product if we use a mask at the floor outside $J$.

To bound the increment from below we use a window on $J$ supplied by this mask, with excess energy above the floor low enough to descend modulo $p$. Theorem 12.1 gives a lower bound for the corresponding window on a product of fresh *ring* inputs. We compare the two products by pairing each ring input with an independent Teichmüller representative and reading a window on their difference. We choose these two difference readings so that in their presence either product reading supplies the other.

<!-- page 136 -->

The key is the cost of the difference readings. After the field product we still have fresh ring inputs, so the differences cost full capacity. After the ring product we still have fresh residue labels. By Theorem 10.6 this suffices to attain capacity again if each difference window fits within one period of logarithmic length $\log q$ at each angle. In this case the two product windows have equal increments. For wider difference windows we will bound the loss by folding them onto the circle.

### 14.1. The bound in terms of the shares

Work in a rescaled limit system at $p$ with $b\lambda_b=\kappa>0$ fixed, as in Section 10.1. Fix $q=p^f$ with $f$ a positive integer. Consider a gate $I_1,I_2\longrightarrow J$ given by multiplication in $\mathbb F_q$, with $J$ strictly between the input sectors. Choose a signed distance coordinate on the line of $n'$ and identify sectors with intervals in this coordinate. We continue to write $\omega$ for the angular measure. At an equilibrium we have

$$
z=\lambda_1 u_1+\lambda_2 u_2,\qquad
 z\in J,\quad u_i\in I_i,\quad
 \lambda_i>0,\quad \lambda_1+\lambda_2=1 .
$$

**Definition 14.1 (Extremal shares at a fixed direction).** For $u\in I_i$, let $\lambda_i^-(u)$ and $\lambda_i^+(u)$ be the minimum and maximum of $\lambda_i$ among the equilibria with $u_i=u$.

These are positive continuous functions. In fact, with $j\ne i$, the share $(z-u_j)/(u_i-u_j)$ is continuous and positive on the compact product of the three intervals.

For an output of radius $r$, input $i$ contributes radius $\lambda_i r$. Thus as $L<r<U$, at a fixed input angle $u$ the required radii range from $L\lambda_i^-(u)$ to $U\lambda_i^+(u)$. Their logarithmic width is

$$
\log(U/L)+\log\frac{\lambda_i^+(u)}{\lambda_i^-(u)} .
$$

The second term measures the extra width needed at this angle.

**Definition 14.2 (Extra logarithmic width of a gate).** Put

$$
\sigma_*=\max_{i=1,2}\ \max_{u\in I_i}
       \log\frac{\lambda_i^+(u)}{\lambda_i^-(u)} .
$$

The choice $\log(U/L)=\log q-\sigma_*$, when positive, allows all the input readings to fit within one period at each angle. An upper bound for the oscillation of each $\log\lambda_i$ over all equilibria also bounds $\sigma_*$. The two roles of the shares are different. For the exchange of products we must cover *every* decomposition of an output momentum. For the lower bound on the ring product, a single pair of weights $m_i$ as in Theorem 12.1 suffices.

**Theorem 14.3 (Bounds for a finite-field product).** In a rescaled system with $b\lambda_b=\kappa>0$, let the multiplication gate $I_1,I_2\to J$ over $\mathbb F_q$, with $J$ strictly between the inputs, act on two independent fresh $\mathbb F_q$-variables, each tapped at a common floor $a\in\mathbb R$. Write $C_J$ for the increment of tapping its output at $a+h$, where $h>0$. Suppose that $m_1,m_2>0$ satisfy

$$
m_1+m_2=1,\qquad m_1 I_1+m_2 I_2\subseteq J .
$$

Put $\mathcal H=(m_1/\omega(I_1)+m_2/\omega(I_2))^{-1}$. For any $\sigma\ge \sigma_*$,

$$
h\mathcal H(\log q-\sigma)_+
 \ \le\ C_J\ \le\ h\,\omega(J)\log q . \tag{14.1}
$$

More generally, for $0\le d\le\log q$,

<!-- page 137 -->

$$
\frac{C_J}{h}\ \ge\
 \mathcal H(\log q-d)
 -\sum_{i=1}^2\int_{I_i}
   \left(\frac{e^{-d}}{\lambda_i^-(u)}
             -\frac{1}{\lambda_i^+(u)}\right)_+\,d\omega(u). \tag{14.2}
$$

The upper bound is the capacity of the output tap above the floor. For $\sigma_*\le\log q$, subtracting the lower bound with $\sigma=\sigma_*$ bounds the deficit by

$$
h\big((\omega(J)-\mathcal H)\log q+\mathcal H\sigma_*\big).
$$

The first term measures the loss in the harmonic mean estimate. Indeed, $\mathcal H\le\omega(J)$ by comparing Theorem 12.1 with the capacity of its rectangle. The second accounts for the width discarded to fit each input into one period. The integrals in (14.2) permit a wider output interval at the expense of a loss confined to those input angles for which $\lambda_i^+/\lambda_i^->e^d$.

**Example 14.4 (Three narrow sectors).** Measure signed distance $u$ from $e$ on the line of $n'$. For $0<s<1/2$, take

$$
J=[-s^3,s^3],\qquad I_1=J-s,\qquad I_2=J+s .
$$

The three intervals are disjoint, and $m_1=m_2=1/2$ gives $(I_1+I_2)/2=J$. In this coordinate $d\omega=du/(2(1+u^2)^{3/2})$, as follows by writing $u$ as the tangent of the angle from $e$. All three masses are $s^3(1+O(s^2))$, so $\mathcal H/\omega(J)=1+O(s^2)$. At every equilibrium $z=\lambda_1u_1+\lambda_2u_2$,

$$
s|\lambda_2-\lambda_1|\le |z|+
 \lambda_1|u_1+s|+\lambda_2|u_2-s|\le 2s^3 .
$$

Thus both shares lie in $[1/2-s^2,1/2+s^2]$, so $\sigma_*=O(s^2)$. For fixed $q$, (14.1) shows that the relative deficit tends to zero as $s\downarrow0$,

$$
1-\frac{C_J}{h\,\omega(J)\log q}=O(s^2).
$$

For $q=2$ the raw product is one with probability $1/4$ under uniform assignments, so its entropy is strictly below $\log 2$. Proposition 3.17 for a tap of this product uses a sector containing both inputs. The tap on $J$ reads a fragment. In the construction of Lemma 6.7(i) this fragment is a new variable with entropy $\log 2$ under the uniform law on the extended assignments.

### 14.2. Comparison by reading the input differences

We translate the floor to zero, using Section 6.5. Fix a sector $I$ containing both input sectors. Take four independent fresh variables $x_i\in R$ and $y_i\in\mathbb F_q$, $i=1,2$, with $x_i,y_i$ of type $I_i$ and tapped at zero. Write $z_i=\widetilde y_i$ for the Teichmüller lifts as in Section 10.3. For a window $g$ on $I$ at floor zero, write $c_R(g)$ and $c_q(g)$ for the increments of reading $g$ on the raw products $x_1x_2$ and $z_1z_2$, respectively. Both products here are taken in $R$.

To exchange the products, use the identity

$$
x_1x_2-z_1z_2=(x_1-z_1)x_2+z_1(x_2-z_2).
$$

As in the proof of Lemma 6.25, we will read a difference to exchange one input for another. Here we exchange both inputs at once. In each term on the right we use only the floor tap on one factor. The window on the other factor must therefore supply the entire energy requested at the output. This explains the minimum in the following comparison.

<!-- page 138 -->

**Lemma 14.5 (Comparison of increments for products).** Let $f_i$ be windows on $I_i$ at floor zero. Write $A_i$ for the capacity of $f_i$ and $A_i-\delta_i$ for the increment of reading $f_i$ on $z_i$. Suppose that for all $\xi_i\in\Gamma_{I_i}$ the energies of Section 9.1 satisfy

$$
E_g(\xi_1+\xi_2)\le
 \min\{E_{f_1}(\xi_1),E_{f_2}(\xi_2)\}.
$$

Then

$$
0\le c_R(g)-c_q(g)\le\delta_1+\delta_2 .
$$

*Proof.* Let $\mathcal D$ consist of the two readings of $f_i$ on $x_i-z_i$. With $\mathcal D$ attached, the product rule of Theorem 10.3 gives $g$ on each summand of the displayed identity. Addition gives $g$ on $x_1x_2-z_1z_2$. Consequently either product reading, together with the two difference readings, supplies the other product reading. Write $D_R,D_q$ for the increments of $\mathcal D$ after the respective product readings. Equivalence of the two lists and order independence of the joint increment (Section 4.5) give

$$
c_R(g)+D_R=c_q(g)+D_q .
$$

To compute $D_q$, start with the reading on $z_1z_2$, then read the two differences in order. At step $i$, $x_i$ is still a fresh factor. Lemma 4.12 bounds the increment below by its increment on $x_i$ alone, namely $A_i$, and the floor gives the reverse bound. Thus $D_q=A_1+A_2$.

Starting with the reading on $x_1x_2$ leaves $y_i$ fresh at step $i$. Decoupling now gives the lower bound $A_i-\delta_i$ from the reading on $-z_i$, using sign symmetry. The upper bound is again $A_i$. Hence

$$
0\le c_R(g)-c_q(g)=A_1+A_2-D_R\le \delta_1+\delta_2 .
$$

∎

*Proof of Theorem 14.3.* The output has a floor tap by the temperature rule in Section 6.3, giving the upper bound in (14.1). We prove (14.2) for $d<\log q$, the other endpoint following from nonnegativity.

**The output window.** The loss of width $d$ fixes the ratio of the radii. We can still shrink both radii to make the window descend modulo $p$. Choose $0<L<U$ with

$$
U/L=q e^{-d},\qquad Uh\le\kappa\log p .
$$

Take $g$ of height $h$ on $J\times(L,U)$, zero elsewhere in $I$. By Theorem 12.1,

$$
c_R(g)\ge h\mathcal H\log(U/L)=h\mathcal H(\log q-d).
$$

The energy bound $Uh\le\kappa\log p$ permits descent to $R/pR$ and pullback to $\mathbb F_q$ by Corollary 10.10. As Teichmüller lifts are multiplicative, $c_q(g)$ is the increment of this field window on $y_1y_2$. On $J$ the field window lies below $T_h$, and off $J$ it restricts to the floor. It is thus dominated by the mask of temperature $h$ on $J$ and zero elsewhere, by the angular decomposition in Sections 5.1–5.4. Reading this mask on the raw product is equivalent to the output tap by Example 6.22. Thus $C_J\ge c_q(g)$. It remains to choose input windows for Lemma 14.5 and compute their deficits.

<!-- page 139 -->

**The two input windows.** Each input difference must cover the output energy $hr$ on its own. For $u\in I_i$ abbreviate $\ell=\lambda_i^-(u)$ and $v=\lambda_i^+(u)$. An input radius $\rho$ at this angle can contribute only to radii $r\le \rho/\ell$, and we need consider only $r<U$. We therefore take

$$
f_i(u,\rho)=
 \begin{cases}
   h\min\{1/\ell,U/\rho\},&L\ell\le \rho<U v,\\
   0,&\text{otherwise}.
 \end{cases}
$$

These windows are bounded and have compact radial support away from zero since the shares have a positive lower bound. If a momentum where $g$ is positive is written as a sum, both input momenta are nonzero by strict separation. For output radius $r$ the input radius $\rho=\lambda_i r$ lies in the indicated interval, with

$$
\rho f_i(u,\rho)=h\min\{\rho/\ell,U\}\ge hr .
$$

This proves the pointwise energy hypothesis for each input.

**The loss on exceeding one period.** To compute $\delta_i$, observe that $\rho f_i\le hU\le\kappa\log p$. By Corollary 10.10 and Theorem 10.12, the increment on $z_i$ is the integral of the periodic maximum of $f_i$ over one period. We can integrate at each angle $u$ over its own band $[L\ell,qL\ell)$, by periodicity in $\log\rho$. On this band the maximum is $f_i$ itself, since smaller translates lie below $L\ell$ and $f_i$ is nonincreasing from $L\ell$ onwards. Thus $\delta_i$ equals the capacity removed by truncating to these bands. Since $qL\ell\ge U\ell$, the removed part has height $hU/\rho$. Its integral in $d\rho/\rho$ at angle $u$, interpreted as zero if $qL\ell\ge U v$, is

$$
hU\left(\frac{1}{qL\ell}-\frac{1}{U v}\right)_+
   = h\left(\frac{e^{-d}}{\ell}-\frac{1}{v}\right)_+ .
$$

Integrating in $u$ gives $\delta_i$. By Lemma 14.5,

$$
C_J\ge c_q(g)\ge c_R(g)-\delta_1-\delta_2
      \ge h\mathcal H(\log q-d)-\delta_1-\delta_2 ,
$$

which proves (14.2). For $\sigma_*\le\sigma<\log q$ take $d=\sigma$, making both integrands vanish. For $\sigma\ge\log q$ nonnegativity suffices. This proves (14.1). ∎

**Remark 14.6 (Choice of radial width).** When $\sigma_*\le\log q$, optimizing (14.2) gives a strict improvement over (14.1) even with $\sigma=\sigma_*$. To see this, order the intervals as

$$
I_1=[A,B],\qquad J=[C,D],\qquad I_2=[E,F],
 \qquad A<B<C<D<E<F .
$$

Taking extrema of the shares with one input angle fixed gives

$$
\frac{\lambda_1^+(u)}{\lambda_1^-(u)}
   =\frac{(F-C)(E-u)}{(E-D)(F-u)},\qquad
 \frac{\lambda_2^+(v)}{\lambda_2^-(v)}
   =\frac{(D-A)(v-B)}{(C-B)(v-A)} .
$$

The first ratio decreases and the second increases, with derivatives bounded away from zero in absolute value for the given intervals. In particular $\sigma_*>0$. Take $d=\sigma_*-t$ for small $t>0$. Each integrand in (14.2) is $O(t)$ and can be positive only within $O(t)$ of the maximizing endpoint of its interval. As $\omega$ has bounded density, the total loss is $O(t^2)$, while the first term increases by $\mathcal H t$.

<!-- page 140 -->

**Remark 14.7 (Varying the input intervals).** One can also use the estimate when the weighted sum of the two input intervals extends beyond $J$. Choose nondegenerate subintervals $K_i\subseteq I_i$ and positive $m_i$ summing to one such that $J_0=m_1K_1+m_2K_2$ lies strictly between $K_1$ and $K_2$. Either lower bound for $C_{J_0}/h$ in Theorem 14.3, computed with $K_1,K_2,J_0$, is a lower bound for $C_J/h$ after subtracting

$$
(\log q)\,\omega(J_0\setminus J).
$$

Indeed, to the original field inputs $y_i$ adjoin independent fresh field variables $w_i$ of types $K_i$, tapped at the floor. We can also use $w_i$ as an input of type $I_i$ with the same floor tap by Section 5.1. Replace $y_i$ in the gate by $y_i+w_i$. Since $K_i\subseteq I_i$, this is a triangular change of variables, and the taps of $w_i$ let us restore the original floor taps by Section 6.5. Thus the increment is unchanged. Apply Lemma 6.24 to the circuit that forms the two sums of type $I_i$ and then applies the gate with output sector $J$. The $w_i$ come from one context and the $y_i$ from a separate one. Setting both $y_i$ to zero therefore gives a lower bound. By Example 6.22 the resulting increment is that of the mask for $J$ on $w_1w_2$. In the same ambient sector the narrower gate with output $J_0$ uses the mask for $J_0$ on this very product. Adding that mask after the one for $J$ has increment at most $h(\log q)\,\omega(J_0\setminus J)$ by the mask defect formula in Section 5.4.

## 15. Witt jets of a window

In an unramified extension of $\mathbb Q_p$ with residue field $\mathbb F_q$, the first $j$ digits of an integer specify its class modulo $p^j$. At small excess energy an ordinary window factors through reduction modulo $p$. A rectangle on one $q$-band recovers the first digit by Theorem 10.6. Further bands repeat readings on that same digit by Theorem 10.12. How can we read the next digits?

We construct an *order-$j$ jet* on the original band. At small excess energy a jet on a full $q$-band reads the first $j$ digits. Its capacity remains $j$ times the ordinary capacity on shorter intervals and up to any prescribed energy bound, given sufficient precision. This flexibility matters for multiplication. The shares at a gate determine which radii we need on the inputs. When these fit in one band at each input, two ordinary rectangles of sufficient height can supply an order-two jet on the output. Section 15.9 will bound the increment of this jet by the change in cone value from two polynomial sensors of Section 11 after subtracting their baselines. We will also show how a congruence between residues lets us convert a higher jet on one value into an ordinary window on the other.

### 15.1. Jets on an unramified ring

**Definition 15.1 (Unramified ring for the jet readings).** Work in the rescaled limit system of Section 10.1, with prime $p$ and

$$
b\lambda_b=\kappa>0,\qquad v=\kappa\log p.
$$

Thus $v$ is the rescaled valuation of $p$. Fix a finite unramified extension of $\mathbb Q_p$ of residue size $q=p^f$, with ring of integers $\mathcal O_q$. Fix an integer $k\ge1$, an energy limit $E>0$, and an integer $L>k+E/v$. Put

$$
Z=\mathcal O_q/p^L\mathcal O_q .
$$

The precision $L$ is fixed before taking the two limits in Section 10.1. The inequality $Lv>E$ permits ordinary windows to descend modulo $p^L$. For order $j$ we will have to absorb an error with only $L-j+1$ powers of a scalar of rescaled valuation $v$. Our choice gives $(L-j+1)v>E$ for every $j\le k$.

<!-- page 141 -->

The residue identifications of Section 10.3 give a compatible embedding

$$
Z\hookrightarrow R/p^L R . \tag{15.1}
$$

Write an element as $\sum_{i=0}^{L-1}p^i\widetilde{\delta_i}$ with Teichmüller digits $\widetilde{\delta_i}$, and use the corresponding scalars of the system. At each rescaling index the residue identification lifts uniquely to an isomorphism of the unramified extensions of $\mathbb Q_p$. Indeed one can lift a generator of the residue extension by Hensel's lemma applied to a monic lift of its minimal polynomial. The isomorphism carries each Teichmüller digit to the root of $X^q-X$ with the corresponding residue. Thus any relation between sums or products of these representatives modulo $p^L$ holds also in the indicated quotient. Dividing the difference by $p^L$ gives a locally integral algebraic number, hence a scalar of the system by Section 7.4. Conversely, a sum with first nonzero digit at position $i<L$ has valuation $i\operatorname{val}(p)$. At each fixed rescaling index the cutoff defining $R$ eventually exceeds $L\operatorname{val}(p)$, so this sum cannot belong to $p^L R$.

**Definition 15.2 (Admissible rectangle and period).** Fix a sector $I$ and a real floor $a$. In this section we bound the energy *above the floor*, namely $r(g(\xi)-a)$ for a profile $g$. For a nonempty bounded interval $D$ of positive radii, the rectangle $(D,t)$ has height $t$ on $D$ in every direction in $I$ and height $a$ elsewhere. Its parameters are admissible if

$$
0<D_-\le D_+<\infty,\qquad
 \frac{D_+}{D_-}\le q,\qquad
 t\ge a,\qquad D_+(t-a)\le E , \tag{15.2}
$$

where $D_-,D_+$ are its endpoints. Write $\|D\|=\log(D_+/D_-)$. An interval of ratio $q_0>1$ is called a $q_0$-period.

For ordinary windows the endpoints are immaterial since the profiles agree almost everywhere. To read an ordinary window of energy at most $E$ above the floor on $Z$, descend it from $R$ to $R/p^L R$ by Corollary 10.10, using $E<Lv$, and pull it back by (15.1).

Two conditions will let us compare jets with ordinary readings. The first permits reduction modulo $p$. The second relates the residues of two arguments. Write $\bar x$ for the image of $x\in Z$ in $\mathbb F_q$.

**Definition 15.3 (Small slab).** An admissible rectangle $(D,t)$ at floor $a$ satisfies the *small slab condition* if $D_+(t-a)\le v$.

**Definition 15.4 (Frobenius collision).** For $x,y\in Z$ and an integer $d\ge1$, a *Frobenius collision of order $d$* means that $\bar y=\bar x^{p^d}$ in the residue field.

**Theorem 15.5 (Jet windows).** For the fixed data of Definition 15.1 and the embedding (15.1), we can choose probes $J_j(D,t)$ of type $I$ on the additive group of $Z$ simultaneously for all sectors $I$, floors $a$, admissible rectangles $(D,t)$ and orders $1\le j\le k$ so as to have the following properties. We suppress $I,a$ in the notation. All jet readings below use admissible parameters.

(i) *Capacity and compatibility.* We have

$$
T_a\le J_j(D,t)\le T_t,\qquad
 |J_j(D,t)|_a=j\omega(I)\|D\|(t-a).
$$

The probes increase with $j$, with $t$, and under inclusion of intervals, at fixed floor. For a finite partition of $D$ the join of the probes on the pieces is the probe on $D$. They commute with sector restriction and vertical translation, the latter shifting the floor and top together. For $a\le u\le t$, joining with $T_u$ raises the floor to $u$ and leaves the top $t$ unchanged. On fixed terms tapped at their respective floors, the joint increment of any finite list of these readings is convex in the list of top temperatures.

<!-- page 142 -->

(ii) *Order one.* $J_1(D,t)$ is the ordinary rectangle on $Z$. In particular it can be read on any floor-tapped lift to $R$ of the image in (15.1), provided the original value is also tapped at the floor. Here both values have the same type in a common context. For a term we apply this assertion after evaluation.

(iii) *Small slabs.* Suppose $D_+(t-a)\le v$. For a positive divisor $f_0$ of $f$ put $q_0=p^{f_0}$ and let $Z_0\subseteq Z$ be the corresponding unramified subring of residue size $q_0$. If $D$ is a $q_0$-period, reading $J_j(D,t)$ on a term from $Z_0$, tapped there at $a$, is equivalent to tapping its image in $Z_0/p^j Z_0$ at $t$. Taking $f_0=1$ gives a $p$-period on $\mathbb Z/p^L\mathbb Z$, while $f_0=f$ gives a $q$-period on all of $Z$. For any admissible interval in this small slab and any floor-tapped term $x$ over $Z$, reading $J_j(D,t)$ on $p^{j-1}x$ is equivalent to reading $J_1(D,t)$ on $x$.

(iv) *Scalars.* Supply of a jet persists on multiplying its argument by any element of $Z$. If $x$ is tapped at $a$ and $n\ge0$ is an integer, we have the following implications of supply. Write $J_j(D,t)[x]$ for the reading on $x$.

$$
\begin{aligned}
J_j(D,t)[x]&\ \Longrightarrow\ J_j(D,t')[p^n x]
   &&\text{if }t'\le t+\frac{(n-j+1)_+ v}{D_+},\\
 J_j(D,t)[p^n x]&\ \Longrightarrow\ J_j(D,t')[x]
   &&\text{if }t'\le t-\frac{(n+j-1)v}{D_-}.
\end{aligned}
$$

(v) *Products.* Consider a finite binary tree of multiplication gates over $Z$ as in Section 6.3. Sector enlargements are allowed. Assign a positive lower and an upper bound for the share of each input at every equilibrium of its gate. Denote the products of the respective bounds along the path from leaf $i$ to the root by $b_i,B_i$. All leaves are tapped at $a$. At each leaf $i$ in a designated set $A$, suppose $J_{j_i}(D_i,t_i)$ is supplied with the same floor, where $D_i$ covers $[b_i D_-,B_i D_+]$ up to endpoints. The output has $J_j(D,t)$ supplied if

$$
t-a\le \sum_{i\in A\setminus S} b_i(t_i-a)
 \quad\text{for every }S\subseteq A\text{ with }
 \sum_{i\in S}j_i<j . \tag{15.3}
$$

(vi) *Frobenius collisions.* Let $x,y$ be floor-tapped $Z$-values of the given sector type. Suppose that for some integer $d\ge1$ we have $\bar y=\bar x^{p^d}$ pointwise on assignments. Supply of $J_j(D,t)$ on $y$ gives on $x$ the ordinary window whose height at radius $r/p^d$ is

$$
a+\min\left\{t-a,\frac{\min\{j,p^d\}v}{r}\right\}
 \qquad (r\in D), \tag{15.4}
$$

with height $a$ elsewhere.

**Definition 15.6 (Jet family).** A family satisfying (i)–(vi) of Theorem 15.5 is a *jet family*.

**Digits and Frobenius.** For a $q$-period the capacity in (i) is $j\omega(I)(t-a)\log q$, exactly the capacity of a tap on the first $j$ digits. The full tap on $Z$ has $L$ in place of $j$. Part (iii) identifies the jet with the digit reading when $D_+(t-a)\le v$. Part (vi) illustrates the additional use of larger heights. If $j=2$, $\bar y=\bar x^p$ and $D_+(t-a)\le 2v$, the entire height passes from $y$ to $x$ on $p^{-1}D$, even when the original rectangle exceeds the energy limit for reduction modulo $p$. Shrinking the radii divides the excess energy by $p$.

<!-- page 143 -->

**Two ordinary inputs.** At a single gate an output radius $r$ calls for input radii $\lambda_i r$, where $b_i\le\lambda_i\le B_i$ are the shares of an equilibrium (Section 9.1). Suppose we have admissible input rectangles $(D_i,t_i)$ covering the intervals $[b_iD_-,B_iD_+]$ up to endpoints. For $D_+>D_-$ this requires $(B_i/b_i)(D_+/D_-)\le q$ at both inputs. With both input orders one and target order two, (15.3) becomes

$$
t-a\le\min\{b_1(t_1-a),b_2(t_2-a)\}.
$$

Why must each input alone contribute the desired height in this test? Imagine writing each input as $z_i+Xy_i$ with a reading on $z_i$. Modulo $X^2$ the product is

$$
z_1z_2+Xy_1z_2+Xz_1y_2 .
$$

The last two terms each retain just one of the readings. In general, a term containing corrections $X^{j_i}y_i$ for $i\in S$ vanishes modulo $X^j$ if $\sum_{i\in S}j_i\ge j$.

**Choosing $X$.** We will embed $Z$ into a ring $B$ of $L$-tuples in $R/pR$, with the Witt operations recalled below. There will be a homomorphism $\theta\colon B\to R/p^L R$ extending (15.1). Consider two lifts of $p$ under $\theta$. Multiplication by the integer $p$ shifts the coordinates one place and applies Frobenius. Multiplication by the other lift $P$ acts diagonally. We take $X=p-P$.

Sections 15.2–15.3 construct a rectangle $F$ on $B$ of capacity $L$ times the ordinary capacity. To read $z\in Z$ at order $j$, we introduce a witness $y\in B$ tapped at the floor and read $F$ on $z-X^j y$. We weight the coordinate queries so that on a small slab the floor tap on $y$ already supplies $F$ on $Py$. Then replacing $X^j y$ by $p^j y$ leaves the reading unchanged, so we can compute the effect of the correction using the shift and Frobenius. The main step in Section 15.4 is to prove that exactly $j$ copies of the ordinary capacity remain at *every* admissible height. Since $\theta(X)=0$, the ordinary reading via $\theta$ is insensitive even to a first-order correction. Section 15.6 will identify it with the first jet.

### 15.2. Weighted profiles on Witt vectors

Our first task is to construct profiles on the additive group of Witt vectors. Until we return to collisions, $d$ denotes the Witt length. At length $d$ we want $d$ times the ordinary capacity after rescaling. The $d$ coordinates of a fresh vector are independent, but addition mixes them. To obtain the symmetries of a probe we will give the coordinate queries different scores, proportional to the degrees in the Witt polynomials. We will also arrange that removing an initial zero coordinate preserves the profile.

**Witt operations.** We recall the algebra of $p$-typical Witt vectors [35, 15], including the congruences that we need over rings with torsion.

**Definition 15.7 (Truncated Witt vectors and ghost components).** For a commutative ring $S$, the ring $W_d(S)$ of length $d\ge1$ has underlying set $S^d$, with coordinates numbered from $0$. The operations are universal integral polynomials making the ghost components

$$
g_h(x)=\sum_{i=0}^h p^i x_i^{p^{h-i}},
 \qquad 0\le h<d,
$$

ring homomorphisms to $S$.

<!-- page 144 -->

Here universality matters. Over a ring of characteristic $p$, the ghost components see only coordinate zero. We determine the operation polynomials before specializing the ring.

Here is the construction. In a polynomial ring over $\mathbb Z$ let $\psi$ raise the indeterminates to the $p$-th power and fix the coefficients. Dwork's congruence criterion [15, Lemma 1 and Proposition 2] says in this case that $(z_h)_{0\le h<d}$ is a ghost tuple precisely when

$$
z_h\equiv\psi(z_{h-1})\pmod {p^h}\qquad(1\le h<d).
$$

Indeed, $\psi(u)\equiv u^p\bmod p$, and the binomial theorem gives $u^p\equiv w^p\bmod p^{s+1}$ whenever $u\equiv w\bmod p^s$ with $s\ge1$. Thus for $i<h$,

$$
p^i\psi(x_i)^{p^{h-1-i}}\equiv p^i x_i^{p^{h-i}}\pmod{p^h}.
$$

Summation over $i$ gives necessity. Conversely, once the coordinates below $h$ have been found, the same calculation shows that their contribution to $g_h$ differs from $z_h$ by a multiple of $p^h$. This determines coordinate $h$ uniquely. The congruences are stable under componentwise addition, negation and multiplication, giving the operation polynomials on universal inputs. Injectivity of ghosts there proves the identities for a ring with unit $(1,0,\ldots,0)$, hence these identities hold after specialization to every $S$.

For example, the first two coordinates of a sum are

$$
(x+y)_0=x_0+y_0,\qquad
 (x+y)_1=x_1+y_1-\sum_{r=1}^{p-1}\frac{\binom pr}{p}\,x_0^r y_0^{p-r}.
$$

Thus each term contributing to coordinate $1$ has degree $p$ if coordinate $0$ has degree $1$ and coordinate $1$ has degree $p$. In general, with coordinate $i$ of degree $p^i$, the ghost recursion makes coordinate $h$ of a sum or a negative homogeneous of degree $p^h$. Coordinate $h$ of a product is homogeneous of this degree *separately* in each vector.

**Definition 15.8 (Bracket, truncation and Verschiebung).** Write $[c]=(c,0,\ldots,0)$ for the Teichmüller representative of $c\in S$. Truncation forgets the last coordinates. Verschiebung is the shift

$$
V\colon W_d(S)\longrightarrow W_{d+1}(S),\qquad
 (x_0,\ldots,x_{d-1})\longmapsto(0,x_0,\ldots,x_{d-1}).
$$

Multiplication by $[c]$ sends $x_i$ to $c^{p^i}x_i$. In particular $[c][c']=[cc']$. Truncation is a ring map and $V$ is additive. These identities follow on universal ghosts, using $g_h(Vx)=p g_{h-1}(x)$ for $h>0$ and $g_0(Vx)=0$.

If $pS=0$, multiplication by $p$ acts by Frobenius on the coordinates followed by a shift [15, Lemma 12],

$$
p x=(0,x_0^p,\ldots,x_{d-2}^p)\quad\text{in }W_d(S), \tag{15.5}
$$

where the right side is zero for $d=1$. In the universal ring the ghosts of the two sides differ at index $h$ by $p^{h+1}x_h$. This implies congruence of every coordinate modulo $p$, by induction. Indeed changes by multiples of $p$ in the lower coordinates affect $g_h$ only by multiples of $p^{h+1}$, leaving the same divisibility for $p^h$ times the coordinate difference at $h$. In particular $p^d W_d(S)=0$ when $pS=0$.

**A ghost component at finite precision.** We need a ring map from Witt vectors over a ring of characteristic $p$ back to a ring modulo $p^L$. We can use a high ghost component, provided we lift the coordinates before evaluating it.

<!-- page 145 -->

**Lemma 15.9.** For any commutative ring $S$ and integer $m\ge L-1$, the map $g_m\bmod p^L S$ factors through truncation and coordinate reduction

$$
W_{m+1}(S)\longrightarrow W_L(S/pS).
$$

The induced ring map to $S/p^L S$ is given, for arbitrary lifts $\tilde z_i\in S$, by

$$
\theta_S(z)=\sum_{i=0}^{L-1}p^i\tilde z_i^{\,p^{m-i}}\pmod{p^L S}. \tag{15.6}
$$

*Proof.* Terms of $g_m$ with index at least $L$ vanish modulo $p^L S$. If $\tilde z_i$ changes by a multiple of $p$, the binomial congruence above gives a change in $\tilde z_i^{\,p^{m-i}}$ divisible by $p^{m-i+1}$, hence a change in its summand divisible by $p^{m+1}$. This proves the factorization. The map to $W_L(S/pS)$ is a surjective ring map, so the induced map is a ring map. ∎

Take $m\ge L-1$ divisible by $f$. For $S=\mathcal O_q$, the map $\theta_{\mathcal O_q}:W_L(\mathbb F_q)\to Z$ sends brackets to Teichmüller digits, since these lifts are fixed by the $p^m$-th power. It is onto by the expansion in powers of $p$ and an isomorphism by counting. In fact, writing $\sigma(z)=z^p$ on $\mathbb F_q$ and using Teichmüller lifts in (15.6), we have

$$
\theta_{\mathcal O_q}(z)=
   \sum_{i=0}^{L-1} p^i\widetilde{\sigma^{-i}(z_i)}\pmod{p^L}.
$$

Indeed $\sigma^{m-i}=\sigma^{-i}$ since $f\mid m$. This distinguishes the Witt coordinate $z_i$ from the digit at position $i$. We use the same identification at shorter lengths. Truncation corresponds to reduction, and the zeroth coordinate is the residue.

**The two lifts of $p$.** In [22, Section 2.1, Theorem 2.1 and Section 3], jets truncate polynomials in Witt increments by weighted degree to impose vanishing at several points. Here the order of a jet will come from powers of a single element $X$ of a Witt ring. The model is Fontaine's map from a Witt ring and the filtration by powers of its kernel [12, §§1.2.2 and 1.2.4(b)]. See also Fargues and Fontaine [11, §2.1] and Bhatt, Morrow and Scholze [1, Lemma 3.3 and the discussion following it]. Apply Lemma 15.9 again with $S=R$, writing $\theta=\theta_R$. The embedding (15.1) factors as

$$
Z\ \xrightarrow{\ \iota\ }\ B=W_L(R/pR)
     \xrightarrow{\ \theta\ }\ R/p^L R .
$$

Indeed the field inclusion of Section 10.3 induces the coordinatewise inclusion $\iota$. On the brackets from $\mathbb F_q$, $\theta$ gives exactly the Teichmüller lifts of that section. These brackets generate $Z$ as a ring. We will fix the size of the multiple $m$ of $f$ in Section 15.3. Choose a $p^m$-th root of $p$ at each rescaling index. In $B$ the integer $p$ and the Teichmüller representative $P=[p^{1/p^m}\bmod pR]$ both map to $p$ under $\theta$, since $\theta(P)=(p^{1/p^m})^{p^m}\bmod p^L R$. By (15.5), multiplication by $p$ drops a coordinate and shifts the others. Multiplication by $P$ scales each coordinate. We take $X=p-P$, so that $\theta(X)=0$. We will need no description of the full kernel.

**The weighted query.** In $g_m$ the exponent of $x_i$ is $p^{m-i}$, so the score on $x_i$ should be $p^{i-m}$ times the desired score on the ghost component. We allow a general normalization.

<!-- page 146 -->

**Definition 15.10 (Weighted Witt query).** First work in a single local limit system as in Section 7.4. Fix integers $d\ge1$ and $l\ge d-1$. Normalize all degrees by the same factor $p^{-l}$, giving coordinate $i$ the weight

$$
w_i=p^{i-l},\qquad 0\le i<d .
$$

On the additive group of $W_d(R)$, define a query at $A,C$ with score $s>0$ using the factors of the corrected queries of Section 7.2 on each $x_i$ at those points, with scores $w_i s$ and a common error parameter $\eta$. For a nonzero scalar $c$ of this system assign to $[c]$ the valuation $\operatorname{val}(c)/w_0$.

The floor taps together record the entire vector. Inserting an initial zero by $V$ preserves the weights of the other coordinates if we increase $l$ by one along with $d$. The factors of a query separate by coordinate. For general profiles we will work in the probe lattice of the Witt group itself, since the higher coordinate projections need not be additive.

**Proposition 15.11 (Profiles on Witt vectors).** The query just defined is a probe. With these queries, Theorem 8.2 holds on $W_d(R)$ with measure

$$
\mu_{d,l}=\sum_{i=0}^{d-1}(\xi\longmapsto\xi/w_i)_*\mu .
$$

In part (5), the scalar rule holds for multiplication by $[c]$ with *assigned valuation* $\operatorname{val}(c)/w_0$, for every nonzero scalar $c$ of the system. This is the increase in query score under pullback.

Consider finitely many such groups as inputs and one as output, allowing different lengths and weight systems. Let $M$ be a multi-additive map given by polynomials over $R$. Suppose the polynomial for each output coordinate of weight $w$ is homogeneous of weighted degree $w$ separately in every input. Then Corollary 9.4 holds with $M$ in place of the product. Thus, at a common floor and with the sectors of that corollary, supply of $f_i$ on the inputs gives supply of $g$ on their image under $M$ if (9.2) holds. For a gate with two inputs and raw product $M$ it suffices to check the inequality for sums in the output cone. In the unary case, on a common sector, each supplied profile is supplied on the image.

In particular this applies to Witt multiplication with a common weight system. Fixing one factor gives the unary assertion for every Witt scalar. This assertion preserves supply at the same profile. The valuation shift above concerns bracket multipliers. Other unary examples are truncation with $l$ unchanged, the shift $V$ with $l$ increased by one, and $g_h$ with output a single coordinate of weight $w_h$. At length one and weight $w$ we use the ordinary profile $f(\xi/w)$ for a requested profile $f$. This convention satisfies the displayed measure formula and gives the prescribed query at score $ws$.

*Proof.* *Symmetries of the weighted query.* For translation by a fixed group element, a sign change, or a shear on two copies, let $U$ be the corresponding Witt operation on the coordinates. Lifting any fixed translation vector gives a polynomial automorphism over the valuation ring, with polynomial inverse. In the component of weight $w_i$ every monomial has weight at most $w_i$, since specializing a coordinate to a constant can only decrease the weight. At the point $C$ one starts with all scaled monomials in $\widetilde x+\eta z$, with one indeterminate per coordinate. The scale of a monomial of weight $w$ has valuation $ws$. In expanding a scaled monomial of weight $w$ in $U(\widetilde x+\eta z)$, each source monomial has weight $w'\le w$. The ratio of the desired scale to the available scale has valuation $(w-w')s\ge0$. Integral maps at the individual points give the transformed monomials.

<!-- page 147 -->

At $A$, writing $y=U(x)$ in the ring, change the taps accordingly and substitute

$$
z\ \longleftarrow\
 \frac{U^{-1}(\widetilde y+\eta z)-\widetilde x}{\eta}.
$$

The constant term of the numerator vanishes modulo the threshold defining $R$, and every nonconstant term contains a factor $\eta$. The substitution is thus integral and can be controlled by the taps. It leaves precisely the corrected powers of the lifted $y$. For any finite truncation of the target, the polynomial expansion at $C$ uses finitely many source monomials, whose error polynomials have bounded degree. Hence the substitution at $A$ also uses only a finite truncation, as required in Section 3.1. This proves the symmetries of Section 4.1.

*From queries to profiles.* Attaching the list of coordinate queries creates an occurrence of the vector query and conversely, since the factors are identical. Thus the readings are equivalent by Section 4.3, and the seed values add and vanish in the inner limit. Likewise a tap of the vector is equivalent to the list of coordinate taps.

We can now test supply implications coordinate by coordinate as in Proposition 4.16. This gives the tap upper bound of Section 7.3, monotonicity in the target and raising of the floor by Proposition 7.9, and the interpolation inequality (7.5). In the last inequality each score $w_i s$ becomes $w_i\alpha s$ with the same interpolation parameter $\alpha$. Pullback by $[c]$ changes the $i$-th score by

$$
p^i\operatorname{val}(c)=w_i\operatorname{val}(c)/w_0 .
$$

Restriction and translation act on each coordinate.

To compute capacity, split a fresh variable tapped at the floor into its independent coordinates by Section 3.6. The capacities add. For a query the change from $s$ to $w_i s$ replaces its profile at $\xi$ by the original profile at $\xi/w_i$, giving $\mu_{d,l}$. This measure is equivalent to Lebesgue measure and finite away from the origin in each fixed sector. These verifications supply the inputs to the lattice construction in Sections 8.2–8.5. In detail, the slicing argument uses the query capacities, interpolation, monotonicity and raising of the floor. The comparison query of Section 8.3 uses in addition the scalar rule. For the inversion of a scalar pull in Section 8.4, the multipliers $[p]^u=[p^u]$ commute with every bracket multiplier and have assigned valuations $u\operatorname{val}(p)/w_0$ tending to infinity. Angular assembly uses the same restrictions and capacities. This proves the profile theorem on the Witt group.

*Multi-additive maps.* For common query points and input scores $s_\nu$, consider a monomial $\prod_{\nu,i}x_{\nu,i}^{e_{\nu,i}}$ in an output coordinate of weight $w$. If $w_{\nu,i}$ are the input weights, its total score is

$$
\sum_\nu s_\nu\sum_i e_{\nu,i}w_{\nu,i}
       = w\sum_\nu s_\nu
$$

by separate homogeneity. This is precisely the score required at that coordinate of the output. On each input coordinate we may send raw powers of a lift and copy them as in Sections 7.1 and 7.5. Taking matching indices and multiplying by powers of an integral lift of the coefficient gives raw powers of the monomial at the required score. The coefficient may vary with the precision index but is constant across assignments. The number of possible monomials is bounded by the fixed weights and lengths. Each lifted monomial is a function of the floor-tapped inputs, so Section 7.5 turns its raw powers into a supplied query. Addition in $R$ gives the query on each output coordinate, hence the vector query at score $\sum_\nu s_\nu$.

For the passage to profiles the score shifts of Section 9.2 must agree across groups of different weights. Choose compatible roots of $p$. In input $\nu$ take scalars $\alpha_\nu=[p^{u_\nu w_{\nu,0}}]$ with $u_\nu$ a nonnegative integer. Their assigned valuations $k_\nu=u_\nu\operatorname{val}(p)$ can be arbitrarily large, so the profile and scalar rules just proved give (9.3) and Lemma 9.7 with these multipliers.

<!-- page 148 -->

Expand $M$ on the resulting decompositions by multi-additivity. Let $w_0$ denote the initial weight of the output. For a choice of summand $\alpha_\nu y_\nu$ from each input, homogeneity gives

$$
M\bigl((\alpha_\nu y_\nu)_\nu\bigr)
   =[p^{w_0\sum_\nu u_\nu}]\,M\bigl((y_\nu)_\nu\bigr).
$$

Indeed on a coordinate of output weight $w$, scaling input $\nu$ contributes the factor $p^{u_\nu w}$. The output multiplier therefore has assigned valuation $K=\sum_\nu k_\nu$.

Use the cells and scores $s_\nu$ of Section 9.3 with all exponents one. For a common target $C$, the query on $y_\nu$ has score $s_\nu+k_\nu>0$. On the neighborhood chosen in (9.7) the query on $M((y_\nu)_\nu)$ thus has energy at least

$$
\xi\cdot C-\sum_\nu(s_\nu+k_\nu)
    =\xi\cdot C-\sum_\nu s_\nu-K>rh-K .
$$

This dominates the pull by the output multiplier of the profile of height $h$ on the neighborhood and low floor elsewhere. Each summand therefore has this profile supplied. Add the summands, raise the floor to the original one using the output tap, and remove the decomposition witnesses by cut. The choice of cells, recovery of the target profile and approximation by majorants in Section 9.3 apply unchanged, since each profile measure is equivalent to Lebesgue measure and finite away from zero.

For a gate extend $g$ by the floor outside the output sector, then pass from the raw value to its fragment as in the proof of Corollary 9.4. In the unary case the single input momentum equals the output momentum, giving the last assertion. ∎

For the shift we need equality of probes under pullback. In what follows a rectangle at floor $a$ has constant value $t\ge a$ on a compact interval $D$ of positive radii, and value $a$ elsewhere. We may change the inclusion of endpoints.

**Lemma 15.12 (Exact pullback under the shift).** For $V\colon W_d(R)\to W_{d+1}(R)$ with weight parameters $l,l+1$, the pullback of a rectangle is the rectangle with identical parameters.

*Proof.* Query pullback is exact. The query on the added zero coordinate is supplied since its argument is constant, and the remaining coordinate scores agree. Split a query profile into its parts on $D$ and off $D$, each reverting to the floor outside its part. By Proposition 15.11, each part pulls back to at most the corresponding source profile. Pullback preserves joins, and the two source profiles have capacities adding to the capacity of the source query. Since the capacity of a join is at most the sum of the capacities, equality must hold for each part. Comparable probes of equal capacity coincide. Now use a vertical query with top point $t$ and let its score decrease to zero. On $D$ the profile converges uniformly to $t$. The part supported on $D$ therefore converges in the profile metric, and pullback is continuous in that metric by Section 5.6. ∎

**Passage to windows.** After rescaling as in Section 10.1, the window rules for profiles, bracket scalars and the maps $M$ hold with measure $d\,\mu_*$, where $d$ is the length. The assigned rescaled valuation of $[c]$ is $k(c)/w_0$, with $k(c)=\lim_b b\operatorname{val}(c_b)$ as in that section. At index $b$ the summands have densities $\phi(w_i\|\xi\|/b)$ relative to $\mu_*$, using the density function of Section 7.7. Each tends uniformly to one on a compact radial band in a fixed sector. As in Section 10.1, for the product implication we attach the input readings first, so the hypotheses hold in each inner calculus. The conclusion passes to the outer limit and the cut rule removes the attachments. The gate consequence in Section 9.1 then follows by the same splicing argument. Exactness for $V$ passes to the limit as well.

<!-- page 149 -->

### 15.3. Descent and saturation on residue digits

We return to the parameters of Theorem 15.5. To build rectangles on $W_d(R/pR)$ we will descend the weighted ones on $W_d(R)$. Two conditions guide the choice of weights. They must be small enough that the floor tap alone supplies the rectangle on every vector in the kernel. They must also agree at consecutive lengths when we insert an initial zero. Choose the ghost index $m$ once for the whole family, with

$$
f\mid m,\qquad m>L+f,\qquad p^{m-L}v>E.
$$

The first condition gives the correct action on $Z$. The second leaves a full set of representatives modulo $f$ above $L$ for the collision rule. The third will ensure descent of all the weighted rectangles. Set

$$
B_d=W_d(R/pR),\qquad l_d=m-L+d \quad(1\le d\le L),
 \qquad B=B_L.
$$

Use weights $p^{i-l_d}$ at length $d$. These agree under $V$ since $l_{d+1}=l_d+1$. At length $L$ we have $l_L=m$, so the weights are those of the first $L$ coordinates of the ghost polynomial $g_m$ normalized to degree one. We will use this normalization in Section 15.6. The embedding of Section 10.3 gives an inclusion $W_d(\mathbb F_q)\subset B_d$ at every length. In particular we have an inclusion $\iota\colon Z\hookrightarrow B$.

For a sector $I$, a floor $a$ and a rectangle $(D,t)$ as in Theorem 15.5, put

$$
c=(t-a)\omega(I)\|D\|.
$$

We first descend the rectangle from $W_d(R)$ to $B_d$. A vector in the kernel of reduction has all coordinates divisible by $p$. It is a multiple in $W_d(R)$ of $[p^{1/p^d}]$. Indeed, writing the $i$-th coordinate as $p z_i$, we have

$$
p z_i=p^{p^{i-d}}\bigl(p^{1-p^{i-d}}z_i\bigr).
$$

The first factor is the action of the bracket there, and the fractional power in parentheses is locally integral and so is a scalar of the system. This coordinatewise division works even when $p$ is a zero divisor in $R$. Dividing by the small initial weight $p^{-l_d}$ gives this bracket the assigned rescaled valuation

$$
p^{l_d-d}v=p^{m-L}v>E\ge D_+(t-a).
$$

Its pullback therefore gives just the floor. A preimage of any kernel value under this multiplication can be chosen as a function of that value, preserving its type and floor tap. Lemma 10.8 now gives a unique descended probe.

**Definition 15.13 (Witt rectangle).** With $m,l_d,B_d$ as above, $F_d(D,t)$ denotes the probe on $B_d$ whose pull by reduction is the rectangle on $W_d(R)$ with weights $p^{i-l_d}$. Write $F=F_L(D,t)$.

Descent preserves capacity, so $F_d(D,t)$ has capacity $dc$.

Since pullback by reduction reflects order, the Witt rectangles inherit restriction, vertical translation, raising of the floor and the join law for partitions of $D$. We can test their supply on any lifts tapped at the floor, choosing a section of reduction if needed. We record the resulting rules for multiplication and for passing between lengths.

(i) Multiplication by a scalar in $B_d$ preserves supply. Indeed we can lift the scalar and use Proposition 15.11.

<!-- page 150 -->

(ii) Pullback by $V\colon B_d\to B_{d+1}$, $d<L$, is exact on the rectangles by Lemma 15.12 and commutation with reduction. Also, supply of $F_d(D,t)$ gives the ordinary rectangle at radii $p^{-l_d}D$ on any floor-tapped lift to $R$ of the zeroth coordinate. To see this, lift the entire vector with that initial coordinate, truncate to length one and use the weight $p^{-l_d}$ there.

(iii) Let $P=[p^{1/p^m}]\in B$, using reduction in $R/pR$ inside the bracket. Its bracket lift to $W_L(R)$ has assigned rescaled valuation $p^m(p^{-m}v)=v$. For a floor-tapped $z$ and integer $u\ge0$, we have the supply implications

$$
\begin{aligned}
 F_L(D,t)[z]&\ \Longrightarrow\
 F_L(D,t')[P^u z] &&\text{if }t'\le t+uv/D_+,\\
 F_L(D,t)[P^u z]&\ \Longrightarrow\
 F_L(D,\max\{a,t-uv/D_-\})[z].
 \end{aligned} \tag{15.7}
$$

In (15.7) both rectangles must be admissible. Indeed on the lifts the scalar rule subtracts $uv/r$ from the profile at radius $r$ and clips at the floor.

On a small slab $D_+(t-a)\le v$, the floor tap on $z$ already supplies the entire rectangle on $Pz$ by (15.7). Thus multiplication by $X=p-P$ has the same effect on this reading as the shift with Frobenius in (15.5). To measure how much the shift removes, we first show that our rectangles distinguish successive digits.

To test the capacity of $F_d(D,t)$ we may choose the size of the unramified subring. For any positive power $Q$ of $p$, the inclusion $\mathbb F_Q\hookrightarrow R/pR$ of Section 10.3 places $W_d(\mathbb F_Q)$ inside $B_d$ independently of $q$. For Section 15.8 we allow representatives of the orbits under dilation by $Q$ to lie in several intervals.

**Lemma 15.14 (Saturation on unramified subrings).** Let $Q$ be a positive power of $p$. If $D_+/D_-\le Q$, pullback of $F_d(D,t)$ to $W_d(\mathbb F_Q)$ preserves capacity. If $D_+/D_-=Q$, the pullback is the tap at $t$. More generally, suppose finitely many disjoint intervals $D_l$ with admissible $(D_l,t)$ have union meeting almost every orbit under dilation by $Q$ exactly once. Then the pullback of $\bigvee_l F_d(D_l,t)$ is the tap at $t$.

*Proof.* Write $S=\bigcup_l D_l$ and suppose all the rectangles are supplied on a value in the subring. Lift its zeroth coordinate using the $Q$ Teichmüller labels. By (ii) above, we have the ordinary rectangle of height $t$ on $p^{-l_d}S$ on this lift. Dilation commutes with multiplication by $Q$, so $p^{-l_d}S$ still represents almost every orbit once. Theorem 10.6 now supplies the zeroth digit tapped at $t$. This proves the claim for $d=1$. For larger $d$, the same tap supplies the bracket of the digit at $t$, hence all its rectangles. Subtract the bracket in the Witt group. The difference has zeroth coordinate zero and still has all the rectangles supplied by the additive rule. Hence the difference is $Vw$ for a unique vector $w$ of length $d-1$, tapped at the floor since it is determined by the difference. Exact pullback under $V$ supplies the rectangles on $w$, so induction gives its tap at $t$. These taps recover the original value at $t$. Conversely every rectangle lies below the tap at $t$ by raising the floor.

The tap capacity on this subring is $d(t-a)\omega(I)\log Q$. This is the sum of the rectangle capacities since $\sum_l\|D_l\|=\log Q$. The join has capacity at most this sum, and pullback contracts capacity, so the pullback preserves the capacity of the join. For a single shorter interval $D$, fill out a $Q$-period to its left, cutting the added interval into pieces of ratio at most $q$. The energy bound is unchanged. Apply Lemma 4.28 between the floor and the join to obtain preservation on $F_d(D,t)$. ∎

### 15.4. The jet probe and its capacity

We want a reading unchanged by errors divisible by a specified power of $X=p-P$ in $B$.

<!-- page 151 -->

**Definition 15.15 (Witness probe and jet probe).** For $1\le j\le k$ define a probe $G_j=G_j(D,t)$ on $B$ by the witness condition

$$
G_j[z]\colon\qquad \exists y\in B,\qquad T_a[y],\qquad F[z-X^j y], \tag{15.8}
$$

with witness of the same sector as the port. Define the jet probe on $Z$ by $J_j(D,t)=\iota^*G_j(D,t)$.

Throughout the rest of the paper $G_j$ and $J_j$ denote these specific probes. A scalar in a pullback denotes the endomorphism of multiplication by that scalar. The pull includes the tap of the argument at $a$ (Definition 4.24). We now verify the requirements of Definition 15.6 for this family.

Proposition 4.27 makes $G_j$ the greatest probe below $F$ that pulls back to the floor under $X^j$, and gives

$$
|G_j|_a=Lc-|(X^j)^*F|_a . \tag{15.9}
$$

At small heights $P^*F=T_a$ by (15.7), and $p^j$ drops the last $j$ coordinates. This suggests a capacity of $(L-j)c$ for the pullback by $X^j$, leaving $jc$ for $G_j$. Convexity will give the lower bound $(L-j)c$ for the pullback at all admissible heights. To bound $|G_j|_a$ from below as well, we look for a scalar $Y_j$ such that $F$ is supplied on $X^jY_j z$ whenever $z$ has a floor tap. Then $Y_j^*F$ will be a lower bound for $G_j$. By (15.7), it suffices that $X^jY_j$ be divisible by a high power of $P$. For $j=1$, the geometric sum gives

$$
(p-P)\sum_{i=0}^{L-1}p^{L-1-i}P^i
   =p^L-P^L=-P^L .
$$

For general $j$ we truncate the binomial series for $(1-z)^{-j}$.

**Proposition 15.16 (Jet capacity).** Set

$$
Y_j=\sum_{i=0}^{L-j}\binom{j+i-1}{i}p^{L-j-i}P^i\in B .
$$

Then

$$
G_j=Y_j^*F,\qquad |G_j|_a=|J_j(D,t)|_a=jc .
$$

*Proof.* *Two complementary pullbacks.* In the polynomial ring $\mathbb Z[U,V]$ we have

$$
(U-V)^j\sum_{i=0}^{L-j}\binom{j+i-1}{i}U^{L-j-i}V^i
 \equiv U^L\pmod {V^{L-j+1}}
$$

by the coefficient identity for $(1-z)^j(1-z)^{-j}$. Substitute $U=p,\ V=P$. As $p^L=0$ in $B$, this makes $X^jY_j$ a multiple of $P^{L-j+1}$. Since $(L-j+1)v>E$, (15.7) supplies $F$ on every floor-tapped value multiplied by $X^jY_j$. Also $Y_j^*F\le F$ since multiplication by any Witt scalar preserves supply. The maximal property of $G_j$ shows that $Y_j^*F\le G_j$. Thus by (15.9) it suffices to prove

$$
|(X^j)^*F|_a\ge (L-j)c,\qquad |Y_j^*F|_a\ge jc. \tag{15.10}
$$

*Calculation on a small slab.* First assume $D_+(t-a)\le v$. Then $P^*F=T_a$ by (15.7), so the pullback of $F$ by a scalar depends only on that scalar modulo $P$. Indeed the difference of two such multiples of a floor-tapped value has $F$ supplied, and we apply the additive rule. We may therefore replace $X^j,Y_j$ by $p^j,p^{L-j}$, respectively.

<!-- page 152 -->

To obtain a lower bound for the capacity of $(p^u)^*F$, $0\le u<L$, pull further to $Z$. By (15.5) the map $Z\to B,\ x\mapsto p^u\iota(x)$, factors as

$$
W_L(\mathbb F_q)
 \xrightarrow{\ \mathrm{trunc}\ }W_{L-u}(\mathbb F_q)
 \xrightarrow{\ \sigma^u\ }W_{L-u}(\mathbb F_q)
 \hookrightarrow B_{L-u}
 \xrightarrow{\ V^u\ } B ,
$$

where $\sigma$ raises each coordinate to its $p$-th power. The first two arrows are surjective, since $\sigma$ is an automorphism on this finite-field subring. We need no such assumption on $R/pR$. The last arrow pulls the rectangle back exactly, and the inclusion preserves its capacity by Lemma 15.14. Pullback by a surjection preserves capacity by Section 10.3. Thus the further pullback has capacity $(L-u)c$. Since a further pull cannot increase capacity, the choices $u=j,L-j$ give (15.10) on the small slab.

*Extension by convexity.* We use a fact about any finite list of Witt rectangles on fixed terms tapped at their respective floors. In a fixed context their joint increment is convex in the top temperatures. To see this, consider a segment between two admissible choices of tops, leaving all intervals and floors fixed. For one entry with floor $a$, let $T$ be the larger of its two endpoint tops. At an intermediate top $t$, translate the fixed rectangle with top $T$ by $(t-T)e$. The translated floor is $a+t-T\le a$. Joining with the supplied tap at $a$ therefore gives the desired rectangle by the rule for raising the floor. Do this for each entry with the same interpolation parameter. All translations vary affinely, so Proposition 6.23(iii) proves joint convexity.

For either scalar $\alpha=X^j,Y_j$, the capacity of $\alpha^*F$ is the increment of reading $F$ on $\alpha z$ for a fresh variable $z$ tapped at $a$. This is convex in $t$ by the preceding argument and vanishes at $t=a$. Hence its ratio to $t-a$ is nondecreasing for $t>a$. Since $c$ is proportional to $t-a$, both lower bounds in (15.10) extend to the full admissible range.

Combining these bounds with (15.9) gives

$$
jc\le |Y_j^*F|_a\le |G_j|_a=Lc-|(X^j)^*F|_a\le jc .
$$

Thus the comparable probes $Y_j^*F$ and $G_j$ have equal capacity and coincide. Finally $\iota^*$ preserves capacity throughout the interval from the floor to $F$ by Lemma 15.14 and Section 4.7. ∎

### 15.5. Compatibility and multiplication of jets

Proposition 15.16 provides two descriptions of the same jet. The witness description gives monotonicity in $j$, since a witness at order $j+1$ can be multiplied by $X$ to give one at order $j$. The pullback by $Y_j$, which is independent of the rectangle, gives monotonicity in $D,t$, joins over partitions, restriction, translation and raising of the floor. Indeed these operations commute with pullbacks, with the floor varying as in Section 4.7. The probes lie between $T_a$ and $T_t$ by construction. The proof of joint convexity above used only translation, raising of the floor and the floor taps of the terms. It therefore applies also to lists of $G_j$ or $J_j$ readings. This proves Theorem 15.5(i). We now use the scalar description to recover the digits and to estimate the effect of multiplying by $p^n$. For products of variable inputs we will return to witnesses. These arguments apply to all orders, including order one, which Section 15.6 will identify with the ordinary rectangle on $Z$.

On a small slab $D_+(t-a)\le v$ we have proved $G_j=(p^{L-j})^*F$. Restrict the factorization of multiplication by $p^{L-j}$ in Proposition 15.16 to $Z_0=W_L(\mathbb F_{q_0})$, where $q_0=p^{f_0}$ and $f_0\mid f$. For a $q_0$-period, exact pullback under $V^{L-j}$ and Lemma 15.14 reduce the reading to a tap at $t$ after truncation to length $j$ and a Frobenius automorphism. This tap is equivalent to one on the reduction modulo $p^j$. For any admissible interval in the small slab, multiplication by $p^{j-1}$ before the reading replaces the multiplier $p^{L-j}$ by $p^{L-1}$, giving exactly the order-one reading. These equivalences also hold on terms by evaluation in Section 6.3. This proves Theorem 15.5(iii).

<!-- page 153 -->

**Multiplication by scalars.** The description $G_j=Y_j^*F$ gives stability under every scalar in $B$, as well as the two implications of (15.7) with $G_j$ in place of $F_L$. On a floor-tapped value the reading after multiplication by a scalar depends only on that scalar modulo $X^j$. Indeed $G_j$ is supplied on every $X^j$ multiple of a floor-tapped value by (15.8). In $B/(X^j)$ we have

$$
P^{(n-j+1)_+}\mid p^n,\qquad
 p^n\mid P^{n+j-1}\qquad(n\ge0).
$$

In the expansions of $(P+X)^n$ and $(p-X)^{n+j-1}$ only powers of $X$ through $j-1$ need be retained. For the first implication of Theorem 15.5(iv), apply the gain in (15.7) with $u=(n-j+1)_+$, then multiply by a lift of the remaining factor. For the second, go from the $p^n$ multiple to the $P^{n+j-1}$ multiple in the same way, then apply the loss in (15.7). This proves both implications on $B$ and hence on $Z$ by inclusion, again allowing terms by evaluation.

**Products of jets.** We prove Theorem 15.5(v) over $B$, with the probes $G_j$. This gives the claim on $Z$ since the gates commute with the inclusion by Section 6.3. When $\|D\|=0$, the target probe is the floor by the capacity formula. We may therefore suppose $\|D\|>0$. Evaluate the leaves first so we have actual values $x_i$. At each $i\in A$ attach the supplied reading in the form (15.8). This writes

$$
x_i=z_i+X^{j_i}y_i,\qquad
 T_a[y_i],\qquad F_L(D_i,t_i)[z_i].
$$

In the term group expand the tree using bilinearity, retaining its given parenthesization. In the summand indexed by $S\subseteq A$ we use the second term at precisely the leaves in $S$. If $\sum_{i\in S} j_i\ge j$, we may factor $X^j$ out of the output by bilinearity over $B$. The remaining term is tapped at $a$, so the summand has the required $G_j$ supplied.

For every remaining summand we show that $F_L(D,t)$ is supplied. We will need auxiliary rectangles inside the tree whose widths or energies may exceed the bounds in (15.2). We therefore compute the tree over $W_L(R)$ before descent, where the window rules of Section 15.2 impose no such bounds. Lift each leaf value of the summand to this ring as a function of the value, preserving its type and floor tap. On the leaves in $A\setminus S$ the indicated rectangles are supplied on these lifts by descent.

Starting from $D$ at the root, assign an interval to each child by multiplying the lower and upper endpoints of the parent interval by the corresponding lower and upper bounds on its share. Use closed intervals for this argument. At a leaf $i\in A\setminus S$ the assigned interval is $[b_iD_-,B_iD_+]$. Coverage and monotonicity give the rectangle of height $t_i$ there. Give all other leaves height $a$. At a gate with lower share bounds $\beta_1,\beta_2$ and input heights $h_1,h_2$, use the output height

$$
a+\beta_1(h_1-a)+\beta_2(h_2-a)
$$

on its interval. Indeed for an output momentum of radius $r$ in that interval, the input radii are $\lambda_1 r,\lambda_2 r$ with the actual shares $\lambda_i\ge\beta_i$. They belong to the assigned child intervals, and the displayed choice satisfies the momentum inequality. Outside the interval the target is the floor. The gate consequence of Proposition 15.11 thus applies at each step. Enlarging a sector is harmless by restriction of the rectangle to the original sector (Section 5.1).

The excess height obtained at the root is $\sum_{i\in A\setminus S}b_i(t_i-a)$, which suffices by (15.3). Evaluate the lifted output term and reduce its value modulo $p$ in each Witt coordinate. Reduction is a ring map and thus intertwines the gates by Section 6.3. The reduced value realizes the summand over $B$, so descent and Lemma 6.15 give $F_L(D,t)$ on this summand and hence also $G_j$. Adding the summands gives the result. The witness attachments and evaluations can be removed by the cut and evaluation rules of Sections 4.3 and 6.4.

<!-- page 154 -->

The same expansion allows the available temperature at a leaf to depend on the order of the reading. We will split each leaf into successive differences. The difference indexed by $e$ will contain a factor $X^e$ and retain the height prescribed for order $e+1$.

**Corollary 15.17 (Products with several readings at each leaf).**

Use the probes of Definition 15.15. In the tree of Theorem 15.5(v), take a covering interval $D_i$ at each leaf and admissible temperatures $t_{i,1}\ge\cdots\ge t_{i,k}\ge t_{i,k+1}=a$. Suppose the leaves $x_i$ are tapped at $a$ and have $J_h(D_i,t_{i,h})$ supplied for each $1\le h\le k$. Then $J_j(D,t)$ is supplied at the root if

$$
t-a\le\sum_i b_i(t_{i,e_i+1}-a)
 \qquad\text{whenever }e_i\in\mathbb Z_{\ge0},\quad
 \sum_i e_i<j .
$$

The same assertion holds over $B$ with $G_h$ in place of $J_h$.

*Proof.* Work over $B$ after evaluation. At each leaf attach all the supplied readings in their witness form (15.8), putting

$$
z_{i,h}=x_i-X^h y_{i,h}\quad (1\le h\le k),\qquad
 z_{i,0}=0,\qquad z_{i,k+1}=x_i .
$$

With $y_{i,0}=x_i$ and $y_{i,k+1}=0$, these formulas give

$$
z_{i,e+1}-z_{i,e}=X^e(y_{i,e}-Xy_{i,e+1}),\qquad 0\le e\le k .
$$

The factor in parentheses is tapped at $a$. Both terms on the left have $F_L(D_i,t_{i,e+1})$ supplied by monotonicity, so the difference does too. For $e=k$ only the floor tap is needed. Expand each $x_i$ as the sum of these successive differences, then expand the tree. When the chosen indices sum to at least $j$ we can extract $X^j$. Otherwise the rectangle argument above gives the required reading by the stated inequality. Add the summands and apply the cut rule. ∎

### 15.6. The first jet and Frobenius collisions

We now compare the ordinary rectangle and the first jet on $Z$. We know from Section 15.4 that allowing a correction by $X$ leaves just one copy of the rectangle's capacity. The ordinary reading via $\theta$ is unchanged by such a correction. To identify it with $G_1$, we must show that $F$ supplies it and that it uses the entire remaining capacity.

**Lemma 15.18 (The first jet via the ghost map).** Let $\theta=\theta_R:B\to R/p^L R$ be the map (15.6) for the integer $m$ chosen in Section 15.3. Then $\theta\iota$ is the embedding (15.1), $\theta(X)=0$, and for every admissible rectangle the pull along $\theta$ of its ordinary window on $R/p^L R$ equals $G_1(D,t)$.

*Proof.* The two algebraic assertions were proved in Section 15.2. To compare the probes, we will apply the transfer principle twice, first to the shift $V^L$ and then to multiplication by $X$.

*Truncation.* By Lemma 15.9 the surjection $\rho:W_{m+1}(R)\to B$ given by truncation and reduction satisfies $\theta\rho=g_m\bmod p^L R$. Write $H$ for the rectangle on $W_{m+1}(R)$ with weights $p^{i-m}$, and $\mathcal W$ for the ordinary rectangle descended to $R/p^L R$. Recall $F=F_L(D,t)$ on $B$. Proposition 15.11 gives

$$
(\theta\rho)^*\mathcal W\le H,\qquad \rho^*F\le H .
$$

<!-- page 155 -->

The first comparison uses the ghost map of output weight $1$ and the second uses truncation, since the lower $L$ weights agree. Both probes pull back to the floor by

$$
V^L:W_{m+1-L}(R)\longrightarrow W_{m+1}(R).
$$

Indeed $\rho V^L=0$. By Proposition 4.27, the greatest probe below $H$ with this property has capacity

$$
|H|_a-\big|(V^L)^*H\big|_a=(m+1)c-(m+1-L)c=Lc ,
$$

where $c=\omega(I)\|D\|(t-a)$. Here we used Lemma 15.12 with source weights $p^{i-(m-L)}$ for the iterated shift. Since $\rho$ is surjective, $\rho^*F$ already has capacity $Lc$ by Lemma 10.8. Thus it is that greatest probe and dominates $(\theta\rho)^*\mathcal W$. Surjective pullback reflects order, so $\theta^*\mathcal W\le F$.

*Correction by $X$.* Since $\theta(X)=0$, the probe $\theta^*\mathcal W$ pulls back to the floor by multiplication by $X$. The extremal property in Section 15.4 therefore gives $\theta^*\mathcal W\le G_1$. To see equality, take a fresh variable with the $q$ Teichmüller representatives in $Z$ as labels, tapped at $a$. On this variable the reading of $\iota^*\theta^*\mathcal W$ has increment $c$ by Theorem 10.6, since $D$ fits in a $q$-period. The capacity bound and contraction under pullback give

$$
c\le|\iota^*\theta^*\mathcal W|_a
   \le|\theta^*\mathcal W|_a\le |G_1|_a=c.
$$

Thus the two comparable probes agree on $B$ and hence on $Z$. This proves (ii) of Theorem 15.5, including the assertion about lifts by Section 10.3. ∎

*Proof of the collision rule and completion of Theorem 15.5.* We will use the zeroth Witt coordinate to read the residue of $y$ at radii $p^{-m}D$. The correction by $X^j$ limits the height available there. The second limit on the height in (15.4) comes from moving this reading to radii $p^{-d}D$ by Frobenius.

First take $1\le d\le m$. In $B$ we have $G_j(D,t)$ on $\iota(y)$, which we abbreviate to $y$. Attach this supplied probe and use its witness $z$, so that $z$ is tapped at $a$ and $F$ is supplied on $y-X^jz$. The zeroth coordinate of this difference in $R/pR$ is

$$
\bar y-(-p^{1/p^m})^j z_0 .
$$

Here the zeroth coordinate of the integer $p$ in $B$ vanishes. The fractional power in the formula denotes the image of a scalar of the system and need not vanish. Lift $\bar y,z_0$ to $R$ by sections of reduction, obtaining floor-tapped values $\tilde y,\tilde z_0$. The expression on these lifts can be used as the zeroth coordinate of a lift of the difference. Thus Section 15.3 gives the ordinary rectangle on $\tilde y-(-p^{1/p^m})^j\tilde z_0$ at radii $p^{-m}D$.

The coefficient of the correction has rescaled valuation $jp^{-m}v$. At radius $p^{-m}r$ the scalar rule of Theorem 10.3 therefore subtracts $jv/r$ from a height before clipping at the floor. Since $\tilde z_0$ is tapped at $a$, the correction alone has the window of height

$$
a+\min\{t-a,jv/r\}\qquad\text{at radius }p^{-m}r,\quad r\in D,
$$

with floor elsewhere. By addition we obtain this window on $\tilde y$. Now put $h(r)=\min\{t-a,jv/r,p^dv/r\}$. At $p^{-m}r$ we can decrease the height to $a+h(r)$. For $d<m$ use Theorem 10.3 with exponent $p^{m-d}$ to carry this reading to $\tilde y^{\,p^{m-d}}$. The output radius and excess energy satisfy

$$
p^{m-d}\,(p^{-m}r)=p^{-d}r,\qquad
 p^{-d}r\,h(r)\le v .
$$

The energy bound required in Theorem 10.3 is exactly the reason for the third term in the minimum. At $d=m$ no powering is needed. The collision of Definition 15.4 gives $\tilde y^{\,p^{m-d}}=\bar x^{p^m}$ modulo $pR$, and $\bar x^{p^m}=\bar x$ since $f\mid m$. The same energy bound permits descent modulo $p$ by Corollary 10.10. Both the powered lift and a floor-tapped lift of $x$ have image $\bar x$ in $R/pR$, so we obtain the required reading on $x$. The cut rule removes the witness attachment.

<!-- page 156 -->

If $d>m$, choose $m-f<d'\le m$ with $d'\equiv d\bmod f$. On $\mathbb F_q$ the two Frobenius powers agree. Also $p^{d'}>k$ by our choice of $m$, so the height in (15.4) is the same for $d'$ and $d$ as a function of $r$. The two windows have energy at most $v$ and differ by a dilation by an integral power of $q$. By Theorem 10.12 they give the same probe on the residue field. Since both readings on $x$ factor through this field by Corollary 10.10, the case $d'$ proves the assertion. ∎

### 15.7. Additional parameters in the coefficient ring

The Gauss extensions of Section 2.3 use independent parameters of prescribed valuation. To use such a parameter $U$ in a product of jets, we want a lift in $B$ that acts with the prescribed increase in height and maps to $U$ under $\theta$. By (15.6) the bracket of $U$ would map to $U^{p^m}$. We therefore introduce a root at the outset.

**Proposition 15.19 (Jets on $B$ and formal parameters).** *Readings on $B$.* In the limit system of Theorem 15.5, use the ring $B$ and map $\theta$ of Lemma 15.18. Properties (i), (ii), (iv) and (v) of that theorem hold on $B$ with $G_j$ as jet probes and with ordinary rectangles read via $\theta$. On a floor-tapped term over $Z$, reading $J_j$ is equivalent to reading $G_j$ after inclusion in $B$.

*Choice of parameters.* Given finitely many formal variables $U$ with prescribed rescaled valuations $\sigma_U\in(0,+\infty]$, we can choose the limit system so that each has a lift $U^\sharp\in B$ with $\theta(U^\sharp)=U\bmod p^L R$. If $G_j(D,t)$ is supplied on a term, then $G_j(D,t')$ is supplied on its product by $U^\sharp$ for every admissible

$$
t'\le t+\frac{\sigma_U}{D_+}.
$$

*Proof.* The assertions about $G_j$ follow from Sections 15.4–15.5 and Lemma 15.18. The equivalence on terms follows by evaluation, since inclusion is a ring map and $J_j$ was defined by pull.

At rescaling index $b$, set $\sigma_{U,b}=\sigma_U$ for finite $\sigma_U$, and $\sigma_{U,b}=b$ if $\sigma_U=+\infty$. For each $U$ take a distinct formal variable $V_U$ of valuation $\sigma_{U,b}/(b p^m)$ and put $U=V_U^{p^m}$. We may include all the $V_U$ among the extra elements of Section 7.4, since their valuations are positive. In Proposition 2.5, the coefficient of a monomial with exponent vector $\alpha$ in any tensor power is now the coefficient at $p^m\alpha$ in the new variables. Distinct monomials remain distinct, and the valuation subtracted is still

$$
\sum_U p^m\alpha_U\,\frac{\sigma_{U,b}}{bp^m}
      = \sum_U \alpha_U\,\frac{\sigma_{U,b}}{b}.
$$

Thus all the normalized maxima agree, and (2.4) gives equality of the tensor values. For rational functions clear denominators and use the same argument on the scalar denominator. The choice is made before constructing the probes, so no comparison of probes between limit systems is needed.

Take $U^\sharp=[V_U\bmod pR]$. Formula (15.6) gives its required image. The lift $[V_U]$ acts on the Witt rectangle with assigned rescaled valuation $\lim_b\sigma_{U,b}=\sigma_U$. The scalar rule therefore gives the asserted increase for $F$. At infinite rescaled valuation the pull is the floor for every admissible top. The implication passes to $G_j=Y_j^*F$ since the two multiplications commute and the same $Y_j$ works at both temperatures. ∎

<!-- page 157 -->

### 15.8. Joint capacity at several orders

At a leaf of Corollary 15.17, higher orders may be available only at lower temperatures. We now compute the joint capacity of the resulting readings. In a band of logarithmic width $\log q$, we integrate the sum of the excess heights over all orders. The same formula holds on more general sets of radii provided we avoid counting a dilation orbit twice.

**Definition 15.20 (Jet profile on a single interval).** For an admissible $(D,T)$ and $T\ge t_1\ge\cdots\ge t_k\ge a$, the reading of the tuple with these heights on $D$ and floor $a$ elsewhere is $A(\mathbf t)=\bigvee_{i=1}^k J_i(D,t_i)$.

**Corollary 15.21 (Jet profiles on a fundamental domain).** The reading of Definition 15.20 extends by partition and metric limits to tuples of windows on $I$ such that

$$
t_1(\xi)\ge\cdots\ge t_k(\xi)\ge a,\qquad
 r(t_1(\xi)-a)\le E
$$

almost everywhere. Fix a measurable set $S$ in a compact radial range meeting almost every orbit of dilation by $q$ at most once. For tuples equal to the floor off $S$, joins and meets correspond to coordinatewise maxima and minima, and

$$
\begin{aligned}
|A(\mathbf t)|_a
  &=\int_S\sum_{i=1}^k(t_i-a)\,d\mu_*,\\
 D\bigl(A(\mathbf u)\mid A(\mathbf t)\bigr)
  &=\int_S\sum_{i=1}^k(u_i-t_i)_+\,d\mu_* .
\end{aligned}
$$

For $G_i$ on $B$ these formulas and the lattice assertions hold on every compact radial range, without the orbit condition.

*Proof.* *A single interval.* For $a\le u\le t\le T$ we first observe that

$$
J_i(D,t)\wedge T_u=J_i(D,u).
$$

The right side is a lower bound. To check equality, use the length valuation of Section 4.6 in the form

$$
|J_i(D,t)\wedge T_u|_a
 = |J_i(D,t)|_a-|J_i(D,t)\vee T_u|_u
 = i\omega(I)\|D\|(u-a).
$$

The second equality uses the capacity with floor raised to $u$. This difference uses only finite capacities and works also on $B$ where the tap itself can have unbounded length.

For a constant tuple set $t_{k+1}=a$. Starting with $T_a$, insert the probes in order from $k$ down to $1$. Just before inserting the $i$-th probe, the join lies between $J_i(D,t_{i+1})$ and $T_{t_{i+1}}$. Thus its meet with $J_i(D,t_i)$ is exactly $J_i(D,t_{i+1})$. The increment is $i\omega(I)\|D\|(t_i-t_{i+1})$. In the sum, each difference $t_i-t_{i+1}$ occurs with multiplicity $i$, giving precisely $\sum_i(t_i-a)$ as the height factor. Joins give coordinatewise maxima by construction. This proves the defect formula by subtraction. For meets, the coordinatewise minimum gives a lower bound with the correct capacity by the length valuation, hence equality.

*One-sided bounds for step functions.* For step functions take joins over the radial pieces within each angular sector and splice the sectors by Section 5.3. Use rectangles of ratio at most $q$, with each top admissible. The partition and restriction laws make the definition independent of refinement. Joins still correspond to maxima. On a common partition,

$$
D\bigl(A(\mathbf u)\mid A(\mathbf t)\bigr)
 \le \int_I\int_0^\infty \sum_{i=1}^k(u_i-t_i)_+\,
             \frac{dr}{r}\,d\omega .
$$

<!-- page 158 -->

For radial joins this follows by replacing one reading at a time, as in Section 4.5, and angular splicing adds the defects. These statements apply also on $B$ by Proposition 15.19.

On each sector of the angular partition, apply this bound to $D(A(\mathbf t)\mid T_a)$. The resulting bound for the capacity of the join is the sum of the capacities on the radial pieces of that sector. Equality means precisely that this list of radial readings has zero deficit on a fresh variable of the sector's type tapped at $a$.

*Recovering the digits on a fundamental domain.* Fix one such sector, writing $I$ for it. On $Z$ put $Q=q$ and suppose the support above the floor meets almost every $Q$-orbit at most once. On $B$ choose a power $Q$ of $p$ exceeding the endpoint ratio of the entire radial range, so the same condition holds automatically. In both cases we can pull to $W_L(\mathbb F_Q)$, in the first case by the identity. Let $D_l$ be the radial pieces on which $t_1>a$. Complete their union to a fundamental domain by adding the missing representatives from a fixed $Q$-band. Only finitely many dilates of the $D_l$ meet that band, so the completion is still a finite union of intervals up to endpoints. Cut the added intervals to have ratios at most $q$ and assign them floor heights.

Choose $\eta>0$ so small that every interval in this list has $D_{l,+}\eta\le\min(E,v)$. Consider the order-$k$ probes at $a+\eta$ on the entire list. On each interval Section 15.4 gives $G_k=(p^{L-k})^*F_L$. Thus on $W_L(\mathbb F_Q)$ we truncate to length $k$, apply the coordinatewise Frobenius automorphism $\sigma^{L-k}$, and use exact pullback by $V^{L-k}$. The join of the resulting $F_k(D_l,a+\eta)$ on $W_k(\mathbb F_Q)$ is the tap at $a+\eta$ by Lemma 15.14. Here the field degree need not divide $m$, since we use only the shift formula for multiplication by $p$.

*From small heights to the whole range.* The tap pulled back by truncation and Frobenius has capacity $k\eta\omega(I)\log Q$ by surjectivity. This equals the sum of the capacities, since $\sum_l\|D_l\|=\log Q$. Pullback contracts capacity, so the join on the original group also attains this sum. On a fresh variable tapped at $a$ the list of order-$k$ probes thus has zero deficit. By Section 4.5 this remains true on replacing each by any smaller probe above the floor.

Replace every $t_i$ by $a+\lambda(t_i-a)$, with $0\le\lambda\le1$. For sufficiently small positive $\lambda$, the tuple probe on each interval lies below its order-$k$ probe at $a+\eta$ by monotonicity in the top and the order. Hence the capacity $C(\lambda)$ of the join is exactly

$$
\lambda\int_I\int_0^\infty\sum_i(t_i-a)\,\frac{dr}{r}\,d\omega .
$$

For all $0\le\lambda\le1$ this expression is an upper bound. The function $C(\lambda)$ is convex by Theorem 15.5(i) and Proposition 15.19 applied to the full list of individual readings on the fresh variable. As $C(0)=0$, we have $C(\lambda)\le\lambda C(1)$, forcing equality with the upper bound at $\lambda=1$. Adding over the sectors proves the capacity formula for step functions under the stated orbit condition on $Z$, and without it on $B$.

*Passage to measurable tuples.* Choose a compact radial range containing the support above the floor. Approximate by averages on sector and interval partitions with mesh tending to zero. The averages preserve order and converge in $L^1(d\mu_*)$ by density of rectangular step functions and contractivity of averaging. Cap all heights on a cell with upper radius $R_+$ by $a+E/R_+$. This changes them uniformly by an amount tending to zero, since the radial range is bounded away from zero. The defect bound for step functions and metric completeness in Section 5.6 now define the extension independently of approximation. Joins still correspond to maxima by continuity. On $B$ the capacity formula now follows directly by passage to the limit.

On $Z$, for a tuple supported above the floor on $S$, the averages may put positive excesses on several points of one orbit. We can remove the extra points with a controlled loss. Cover the compact radial range by finitely many consecutive dilates of one $q$-band and use matching partitions in these bands. For each cell in the initial band, consider the array of excess heights over all its translates and orders. Keep only the translate with the largest sum of excess heights and put the others at floor. This minimizes the sum of absolute changes among arrays supported on a single translate. Almost everywhere on the initial band, the true array already has this property. By the triangle inequality, the modified array has at most twice the original approximation error in the sum norm. Integration preserves this estimate by dilation invariance of $\mu_*$. Thus the capacity formula passes to the limit. For two tuples on the same $S$, it holds also for their maximum and minimum. As in the constant case this gives the defect and meet formulas. ∎

<!-- page 159 -->

### 15.9. The cost of supplying a jet at a product

We finish by combining the product rule with the joint capacity formula. Suppose we want one order-$j$ reading at the output of a multiplication gate. At each input we can choose different heights at different orders. Can we reduce the total capacity needed by spreading the height over several orders?

Fix a gate with input sectors $I_1,I_2$ and share bounds $b_i,B_i$ as in Theorem 15.5(v). Fix an output interval $D$ and input intervals $D_i$ of positive logarithmic length at most $\log q$ covering $[b_iD_-,B_iD_+]$ up to endpoints. All readings use floor $a$. Write

$$
c_i=\frac{\omega(I_i)\|D_i\|}{b_i},\qquad
 M_i=\frac{b_i E}{D_{i,+}},
$$

where $D_{i,-},D_{i,+}$ are the endpoints of $D_i$. An input excess $s$ contributes $b_i s$ to the height bound at the output. For one order the capacity per unit of this contribution is $c_i$, and the energy bound limits the contribution to $M_i$. Number the inputs so that $c_1\le c_2$.

**Corollary 15.22 (Minimum capacity under the product rule).** Let $1\le j\le k$ and $(D,a+h)$ be admissible. Among tuples of input heights constant on the respective intervals $D_1,D_2$ and satisfying the sufficient condition of Corollary 15.17 for $J_j(D,a+h)$, the least sum of the two input capacities is

$$
j\big(c_1\min(h,M_1)+c_2(h-M_1)_+\big)
 \qquad (h\le M_1+M_2).
$$

It is attained by one order-$j$ rectangle at each input, allowing a rectangle at the floor. If $h>M_1+M_2$, the condition is infeasible.

*Proof.* Write $u_{i,s}=b_i(t_{i,s}-a)$, a nonincreasing list in $s$ with $0\le u_{i,s}\le M_i$. Orders above $j$ can be put at the floor. By Corollary 15.21, the cost is $\sum_{s=1}^j(c_1u_{1,s}+c_2u_{2,s})$. In the product rule it suffices by monotonicity to test $e_1+e_2=j-1$, giving

$$
u_{1,s}+u_{2,j+1-s}\ge h
                   \qquad(1\le s\le j).
$$

This pairs each entry of the first list with exactly one entry of the second. For each pair $(u_1,u_2)$ we need $h\le u_1+u_2\le M_1+M_2$, and since $c_1\le c_2$,

$$
c_1u_1+c_2u_2=c_1(u_1+u_2)+(c_2-c_1)u_2
    \ge c_1h+(c_2-c_1)(h-M_1)_+ .
$$

For $h\le M_1+M_2$ take $u_1=\min(h,M_1)$ and $u_2=(h-M_1)_+$ in every pair. This attains the bound and respects the required order. At each input the heights for orders $1$ through $j$ are equal, so the order-$j$ reading supplies all the lower orders. ∎

This minimum concerns the stated sufficient condition. Information already present in a particular circuit can reduce the actual increment, just as a second reading of the same window costs nothing.

<!-- page 160 -->

**An order-two jet from two polynomial sensors.** Take $k\ge2$ and an admissible $(D,a+h)$ with $0<h\le\min(M_1,M_2)$. The minimum is $2c_1h$, attained with an order-two reading on the first input alone. The two ordinary rectangles of Section 15.1, at heights $t_i=a+h/b_i$ on $D_i$, have total capacity $(c_1+c_2)h$. These readings give a direct bound using the polynomial tensors of Section 11.

Take $\mathcal P=\{p\}$ and $T>\max\{|a|,t_1,t_2\}$. Use two sensors as in Theorem 11.5, with separate seeds, $c=1$ and respective scores

$$
A_i=(T-t_i)D_{i,-},\qquad C_i=(T+t_i)D_{i,+}.
$$

Choose the limit system with formal multipliers $u_i,d_i$ of valuations $A_i/b,C_i/b$ at index $b$, including the $d_i$ among the generators in Definition 7.7.

In a context $\mathcal C$, let $x_i$ be $Z$-values of types $I_i$ tapped at $a$, and let $z$ be the output term of the gate. Apply the sensors to the Teichmüller expansions of the inputs from Section 15.1. These locally integral lifts are functions of the inputs and hence tapped at $a$. Write $x_i'$ for their reductions in $R$. On $D_i$ both $T-A_i/r$ and $-T+C_i/r$ are at least $t_i$. Thus the tent $f_i$ supplies the ordinary rectangle on $x_i'$, which gives $J_1(D_i,t_i)$ on $x_i$ by Theorem 15.5(ii).

Let $\Delta$ be the change in cone value on adjoining both sensors, taken in the ordered space of Section 5.5. The product rule of Theorem 15.5(v) and the comparison of increments in Section 6.4 give the inequality below. The identity follows from the calculation for separate seeds in Section 11.3.

$$
\begin{aligned}
c_{\mathcal C}\bigl(J_2(D,a+h)[z]\bigr)
 &\le c_{\mathcal C}\bigl((\mathcal W_a[f_i](x_i'))_{i=1,2}\bigr)\\
 &=\Delta-\sum_{i=1}^2\beta_b(I_i,T,A_i+C_i).
\end{aligned}
$$

The baselines are subtracted before taking limits. The bound uses the joint increment in the given context, which may already contain factors involving both inputs.

## References

<!-- page 161 -->

**[1]** B. Bhatt, M. Morrow and P. Scholze, *Integral $p$-adic Hodge theory*, Publ. Math. Inst. Hautes Études Sci. **128** (2018), 219–397.

**[2]** G. Birkhoff, *Lattice theory*, revised edition, Amer. Math. Soc. Colloq. Publ., vol. 25, American Mathematical Society, New York, 1948.

**[3]** S. N. Bose, [Plancks Gesetz und Lichtquantenhypothese](https://doi.org/10.1007/BF01327326), *Z. Phys.* **26** (1924), 178–181.

**[4]** J.-B. Bost and H. Chen, [Concerning the semistability of tensor products in Arakelov geometry](https://doi.org/10.1016/j.matpur.2012.09.009), *J. Math. Pures Appl.* (9) **99** (2013), no. 4, 436–488.

**[5]** J.-B. Bost and K. Künnemann, [Hermitian vector bundles and extension groups on arithmetic schemes. I. Geometry of numbers](https://doi.org/10.1016/j.aim.2009.09.005), *Adv. Math.* **223** (2010), no. 3, 987–1106.

**[6]** S. Boucksom and D. Eriksson, [Spaces of norms, determinant of cohomology and Fekete points in non-Archimedean geometry](https://doi.org/10.1016/j.aim.2020.107501), *Adv. Math.* **378** (2021), article 107501.

**[7]** D. Bryant and P. F. Tupper, [Diversities and the geometry of hypergraphs](https://dmtcs.episciences.org/articles/2080/download), *Discrete Math. Theor. Comput. Sci.* **16** (2014), no. 2, 1–20.

**[8]** M. Christandl, P. Vrana and J. Zuiddam, [Universal points in the asymptotic spectrum of tensors](https://doi.org/10.1090/jams/996), *J. Amer. Math. Soc.* **36** (2023), no. 1, 31–79.

**[9]** I. Csiszár, [The method of types](https://doi.org/10.1109/18.720546), *IEEE Trans. Inform. Theory* **44** (1998), no. 6, 2505–2523.

**[10]** A. W. M. Dress and W. Wenzel, [Valuated matroids—a new look at the greedy algorithm](https://www.mat.univie.ac.at/ slc/opapers/sc22wenzel.pdf), *Sém. Lothar. Combin.* **22** (1989), article B22b, original printing in *Publ. I.R.M.A. Strasbourg* **414/S-22** (1990), 178–179.

**[11]** L. Fargues and J.-M. Fontaine, *Courbes et fibrés vectoriels en théorie de Hodge $p$-adique*, with a preface by P. Colmez, Astérisque **406** (2018), xiii+382 pp.

**[12]** J.-M. Fontaine, *Le corps des périodes $p$-adiques*, in *Périodes $p$-adiques, Séminaire de Bures, 1988*, Astérisque **223** (1994), exposé II, 59–101.

**[13]** É. Gaudron and G. Rémond, [Minima, pentes et algèbre tensorielle](https://doi.org/10.1007/s11856-012-0109-x), *Israel J. Math.* **195** (2013), no. 2, 565–591.

**[14]** C. Haberl and F. E. Schuster, [General $L_p$ affine isoperimetric inequalities](https://doi.org/10.4310/jdg/1253804349), *J. Differential Geom.* **83** (2009), no. 1, 1–26.

**[15]** L. Hesselholt, *Lecture notes on Witt vectors*, 12 pp., <https://math.mit.edu/ larsh/papers/s03/wittsurvey.pdf>.

**[16]** H. Hirai, [Generalized gradient flows in Hadamard manifolds and convex optimization on entanglement polytopes](https://arxiv.org/abs/2511.12064v2), arXiv:2511.12064v2 (2026).

**[17]** R. N. Karasev and F. V. Petrov, [Partitions of nonzero elements of a finite field into pairs](https://doi.org/10.1007/s11856-012-0020-5), *Israel J. Math.* **192** (2012), 143–156. Numbering as in [arXiv:1005.1177v4](https://arxiv.org/abs/1005.1177v4).

**[18]** B. Kleiner and B. Leeb, [Rigidity of quasi-isometries for symmetric spaces and Euclidean buildings](https://doi.org/10.1007/BF02698902), *Publ. Math. Inst. Hautes Études Sci.* **86** (1997), 115–197.

**[19]** OpenAI, [*Adelic comparison for tensors and Hodge filtrations*](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf), 2026.

**[20]** OpenAI, [*Arithmetic tensor geometry*](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:Arithmetic-tensor-geometry-December-11-2026](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), 2026.

<!-- page 162 -->

**[21]** OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), OpenAI Math Release preprint [OAI:Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), 2026.

**[22]** OpenAI, [*The abc conjecture*](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-abc-conjecture-December-11-2026](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), 2026.

**[23]** OpenAI, [*The extended Riemann hypothesis for Dedekind zeta functions*](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), 2026.

**[24]** Yu. V. Prokhorov, [Convergence of random processes and limit theorems in probability theory](https://doi.org/10.1137/1101016), *Theory Probab. Appl.* **1** (1956), no. 2, 157–214.

**[25]** K. Sakabe, M. L. Doğan and M. Walter, [Strassen's support functionals coincide with the quantum functionals](https://arxiv.org/abs/2601.21553v2), arXiv:2601.21553v2 (2026).

**[26]** U. Schauz, [Algebraically solvable problems: describing polynomials as equivalent to explicit solutions](https://doi.org/10.37236/734), *Electron. J. Combin.* **15** (2008), no. 1, research paper 10.

**[27]** C. E. Shannon, [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *Bell System Tech. J.* **27** (1948), 379–423 and [623–656](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x).

**[28]** S. A. Stepanov, [On the number of points of a hyperelliptic curve over a finite prime field](https://doi.org/10.1070/IM1969v003n05ABEH000834), *Math. USSR-Izv.* **3** (1969), 1103–1114.

**[29]** V. Strassen, [The asymptotic spectrum of tensors and the exponent of matrix multiplication](https://doi.org/10.1109/SFCS.1986.52), in *27th Annual Symposium on Foundations of Computer Science*, IEEE Computer Society, 1986, 49–54.

**[30]** V. Strassen, [The asymptotic spectrum of tensors](https://doi.org/10.1515/crll.1988.384.102), *J. Reine Angew. Math.* **384** (1988), 102–152.

**[31]** V. Strassen, [Degeneration and complexity of bilinear maps: Some asymptotic spectra](https://doi.org/10.1515/crll.1991.413.127), *J. Reine Angew. Math.* **413** (1991), 127–180.

**[32]** P. Vrana and M. Christandl, [Entanglement distillation from Greenberger–Horne–Zeilinger shares](https://doi.org/10.1007/s00220-017-2861-6), *Comm. Math. Phys.* **352** (2017), no. 2, 621–627.

**[33]** M. Walter, B. Doran, D. Gross and M. Christandl, [Entanglement polytopes: Multiparticle entanglement from single-particle information](https://doi.org/10.1126/science.1232957), *Science* **340** (2013), no. 6137, 1205–1208.

**[34]** A. Wigderson and J. Zuiddam, [Asymptotic spectra: Theory, applications, and extensions](https://doi.org/10.1090/bull/1880), *Bull. Amer. Math. Soc.* **63** (2026), no. 2, 199–331. Numbering follows the [authors' 2025 version](https://www.math.ias.edu/ avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf).

**[35]** E. Witt, *Zyklische Körper und Algebren der Charakteristik $p$ vom Grad $p^n$. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik $p$*, J. Reine Angew. Math. **176** (1937), 126–140.

**[36]** H. Zhou, [Asymptotic spectral geometry and the complexity of tensors](https://arxiv.org/pdf/2611.38525v3), arXiv:2611.38525v3 (2026).

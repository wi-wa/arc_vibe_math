<!-- Converted from ARITHMETIC_TENSOR_GEOMETRY.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Arithmetic tensor geometry OpenAI

December 9, 2026

Abstract. We study how accurately an algebraic tensor can reproduce shared indices at one embedding of a number field when it admits simple approximations at other places.

Place the tensor factors at points of a plane. The cost of a shared index is half the perimeter of the convex hull of its points times the binary logarithm of the number of possible values.

A wire shares an index between two points. In this case the half-perimeter is their distance.

Costs add under tensor product.

Let  $Y$  be a product of shared indices of total cost  $w$ . Approximate  $Y^{\otimes n}$  by a dyadic tensor that is a sum of subexponentially many images of wire products under linear maps acting separately at each point. Allow two errors, one tending to zero in relative Euclidean norm and one with entries divisible by  $2^q$  for an integer  $q \geq 1$ . If the dyadic tensor has  $o(q)$  binary fractional places, some wire product costs at least  $nw - o(n)$ . Thus sharing  $n$  bits among the vertices of a unit equilateral triangle requires at least  $3n/2 - o(n)$  bits of wire capacity in some summand. We apply the bound to limit the accuracy of simultaneous approximations at archimedean places and at places above a fixed prime.

## 1. Introduction

<span id="page-0-0"></span>In Diophantine approximation one often takes a field trace to turn local estimates into a bound on an integer. For a tensor, some conjugates may have large entries even when they have a simple description as sums of products. Our trace argument uses bounds that hold uniformly as the coefficients in such a description vary. Its main ingredient is a lower bound on the weighted length of wires needed to share indices. The bound is stable under both a small error and an error divisible by a power of two.

How much can an error that is small at one place change a bound obtained at another? This is a basic question in the theory of arithmetic tensor geometry. One step in building the theory with AI was to extend a lower bound for exact tensor networks to the simultaneous approximations that arise in taking a field trace.

1.1. Copying an index in the plane. Consider the effect of using the same summation index in one more factor of a multilinear form. Place the inputs at points of an auxiliary Euclidean plane. In the two sums below, j takes the values 1, 2 and so carries one bit. On the left the points x, y are a unit apart. On the right w is at the third vertex of a unit equilateral triangle.

$$\frac{x_1y_1 + x_2y_2}{w} = \frac{x_1w_1y_1 + x_2w_2y_2}{w}$$

j y r y

For a shared bit, consider half the perimeter of the convex hull of the points that use it. On the left this gives the segment length, 1. On the right a single j is shared by all three factors, giving half the perimeter of the triangle, 3/2. The gap grows by 1/2 with each additional tensor copy.

Linear maps acting separately at the points cannot increase the sum of these half-perimeters, counted once per bit, when they transform one product of shared indices into another. This

<!-- page 2 -->

follows from the planar case of the results on the asymptotic spectrum of tensors [32, Theorems 1.1 and 5.3]. Let $S$ be a nonempty finite set of points in the plane. A tensor has one finite-dimensional vector space at each point, with specified bases. A tensor restriction applies a separate linear map at each point. All the factors at one point are grouped together, so the map there can act on them jointly. Use the same grouping for tensor products. In a direct sum use disjoint blocks at every point.

For  $\emptyset \neq I \subseteq S$ , let  $\Delta(I)$  be half the perimeter of its convex hull, using length for a segment and zero for a point. Write  $D_I(d) = \sum_{j=1}^d \otimes_{x \in I} e_j$  for the diagonal in standard bases, with unit factors elsewhere. It records one shared index. We call it a *wire* when  $|I| = 2$ . For independent indices put

$$Y = \bigotimes_\nu D_{I_\nu}(d_\nu), \qquad w(Y) = \sum_\nu \Delta(I_\nu) \log d_\nu.$$

We use binary logarithms unless otherwise specified. Thus a wire contributes its length times the logarithm of its dimension. The weighted wire length of a product of wires is the sum of these contributions.

If  $I$  consists of two points a distance one apart,  $D_I(d)$  is the  $d$ -by- $d$  identity matrix and  $w(D_I(d)) = \log d$  is the logarithm of its rank. Dilating any placement by  $t \geq 0$  multiplies every half-perimeter by  $t$ , so  $w(Y)$  becomes  $tw(Y)$ .

Can approximation reduce the weighted wire length needed to build  $Y$ ? Fix  $Y$  and write  $Y^{\otimes n} = Z_n + G_n + L_n$ . Suppose  $Z_n$  is a sum of  $2^{o(n)}$  tensor restrictions of products of wires on  $S$ . We prove the following assertion. If the entries of  $Z_n$  are integer multiples of  $2^{-b_n}$  for integers  $b_n \geq 0$ ,  $G_n$  has entries in  $2^{q_n} \mathbf{Z}$  for integers  $q_n \geq 1$ ,  $b_n/q_n \rightarrow 0$  and  $\|L_n\|_F/\|Y\|_F^n \rightarrow 0$ , then some product has weighted wire length at least  $nw(Y) - o(n)$ . Here  $\|\cdot\|_F$  is the Euclidean norm of the entries.

In the matrix multiplication form  $\sum_{i,j,k} a_{ij}b_{jk}c_{ki}$ , each of the three indices is shared between a pair of points. Copying  $j$  also to the third point adds half the excess length of the detour through that point, per bit of  $j$ . A different geometry, a tripod with three unit arms meeting at a common point, enters the lower bound of  $9/4$  for the matrix multiplication exponent. See [33, Theorem 1.1 and Section 1.3]. We return to the planar question: can approximation avoid the extra length needed to share a single index among three points?

**1.2. Two simultaneous errors.** To bound a sum of tensor restrictions of wire products, we use ordinary complex *spectral functionals*. These logarithmic measures of tensor size are evaluated at a fixed placement and cannot increase under tensor restriction. We use compatible systems on the whole plane in which a binary wire has value equal to its length. Every such system gives  $w(Y)$  on a product  $Y$  of diagonals, as recalled in the first part of the theorem from [32, Theorems 1.1 and 5.3]. We call a system homogeneous of degree one under positive dilations of the placement a *geometric tensor functional*. In the stability estimate (1.1) we take the supremum at the given placement over all the compatible systems just described. We assume neither homogeneity nor agreement on the approximation  $Z$ . A functional takes value zero on nonzero tensors at a single point and  $-\infty$  on a zero tensor.

<span id="page-1-0"></span>Theorem 1.1 (Planar spectral functionals and the two-error bound). There exist compatible ordinary spectral functionals $H$ on complex tensors at nonempty finite sets $S$ of points in the Euclidean plane, with

$$H(D_I(d)) = \Delta(I) \log d \quad (\emptyset \neq I \subseteq S).$$

For $\Delta(S) > 0$, the functional on $S$ has the form $\Delta(S) \log \varphi_S$. The nonnegative function $\varphi_S$ equals one on nonzero simple tensors and zero on the zero tensor. It is monotone under tensor restrictions and multiplicative under tensor products. It is additive on direct sums in which each

<!-- page 3 -->

point uses separate blocks. Adjoining or deleting trivial factors preserves  $H$ . Thus, for  $I \subseteq S$  of positive diameter and  $V$  on  $I$ ,

$$\varphi_S(V \otimes \mathbf{1}_{S \setminus I}) = \varphi_I(V)^{\Delta(I)/\Delta(S)}.$$

Write  $\mathcal{P} = \mathcal{P}_2$  for the pointwise supremum of  $H$  over all such complex systems on the whole plane.

Let  $Y$  be a product of shared indices on nonempty subsets of  $S$ . By multiplicativity before taking logarithms, every such  $H$  has the same value  $H(Y) = w(Y)$  at the given points. A decomposition  $Y = Z + G + L$  with  $Z \in 2^{-b}\mathbf{Z}$  and  $G \in 2^q\mathbf{Z}$  entrywise, for integers  $b \geq 0$  and  $q \geq 1$ , obeys the estimate

<span id="page-2-0"></span>
$$(1.1) \quad (1 - \alpha - \beta)(\mathcal{P}(Y) - \mathcal{P}(Z)) \leq (\alpha + \beta) \operatorname{diam}(S) \log D_Y + \Delta(S) \log 3,$$

whenever  $\alpha + \beta < 1$ . Here  $D_Y$  counts all entries of  $Y$ , including zeros,  $\alpha = \log(1+3\|L\|_F/\|Y\|_F)$ , and  $\beta = b/(b + q)$ . In particular  $L = Y - Z - G$  has entries in  $2^{-b}\mathbf{Z}$ .

The integer  $b$  bounds the number of denominator bits and  $q$  counts the bits of congruence. The norm of  $G$  can be arbitrarily large, and a small  $L$  need not respect the congruence. Theorem 8.1 will bound the contribution of each error separately in any finite Euclidean dimension. In particular, that theorem gives the lower bound  $w(Y)$  for integral approximations modulo two with no norm error, before taking the asymptotic limit.

**Corollary 1.2** (Lower bound per copy). *For a fixed product  $Y$  of shared indices, suppose  $Y^{\otimes n} = Z_n + G_n + L_n$  as in Theorem 1.1, with  $b_n/q_n \rightarrow 0$  and  $\|L_n\|_F/\|Y\|_F^n \rightarrow 0$ . Then  $\liminf_n \mathcal{P}(Z_n)/n \geq w(Y)$ . If  $Z_n$  is a sum of  $2^{o(n)}$  tensor restrictions of products of wires on  $S$ , the largest weighted wire length among the products is at least  $nw(Y) - o(n)$ .*

*Proof.* Use  $D_{Y^{\otimes n}} = D_Y^n$  and divide (1.1) by  $n$ . Indeed,  $\alpha, \beta \rightarrow 0$  and  $\mathcal{P}(Y^{\otimes n}) = nw(Y)$ . For the second assertion, form the direct sum of the summands and map each block to the common output space at its point. This tensor restriction produces the sum. For each functional, additivity before taking logarithms bounds the value on that sum by the largest value on a summand plus  $\Delta(S) \log m$  for  $m$  summands. Each summand has value at most the weighted wire length of its product, uniformly in the functional.  $\square$ 

For the triangle above, every wire has length one. Copying  $n$  bits at all three vertices therefore requires at least  $3n/2 - o(n)$  bits of wire capacity in some summand. A test that groups the points into two sets and takes the rank of the resulting matrix can miss this obstruction entirely. We call such a partition into two nonempty sets a cut.

To see what the cut ranks miss, compare the following tensors on the unit equilateral triangle. Take  $Y = D_{\{x,w,y\}}(d)$  and

$$U = \sum_{j=2}^d (e_1 \otimes e_j \otimes e_j + e_j \otimes e_1 \otimes e_j + e_j \otimes e_j \otimes e_1), \quad d \geq 2.$$

For  $d \geq 3$  this is the little Coppersmith–Winograd tensor [14, §6, (5)], the case  $k = 3$ ,  $q = d - 1$  of [12, Definition 2.18 and (2.19)]. Both tensors have rank  $d$  across every nontrivial cut. For  $U$ , the rows at any one point are nonzero and have disjoint supports. Yet  $U$  is a sum of three wires, each with a fixed vector at its third point. Adding the terms locally after taking their direct sum gives

$$\mathcal{P}(U) \leq \log_2(d - 1) + \frac{3}{2} \log_2 3, \quad w(Y) = \frac{3}{2} \log_2 d.$$

Indeed each wire contributes  $\log_2(d - 1)$ , and the direct sum adds at most  $\frac{3}{2} \log_2 3$  to the largest spectral value. The gap therefore tends to infinity with  $d$ , although all three cut ranks agree.

<!-- page 4 -->

1.3. Diophantine approximation and the field trace. A nonzero integer divisible by 2 q has absolute value at least 2 q . In the usual scalar argument one constructs such an integer by taking a field trace and obtains a contradiction by bounding the sum of its conjugate terms. For tensors we can allow some terms to have large entries, provided their whole-plane supremum P is small. This is where the two errors in Theorem 1.1 occur together.

Let  $T$  be an algebraic tensor over a number field  $K$  and suppose  $\iota(T)$  is very close to  $Y$  at one embedding  $\iota : K \hookrightarrow \mathbf{C}$ . The entrywise trace of  $\xi T$ , for  $\xi \in K$ , is the sum of  $\sigma(\xi)\sigma(T)$  over all embeddings  $\sigma$ . Choose  $\xi$  to make the trace divisible by  $2^q$ , to preserve the contribution from the place of  $\iota$ , and to suppress the contributions from all other archimedean places except a selected set. If the place of  $\iota$  is complex, both conjugate embeddings enter the trace, so we aim for a multiplier close to  $1/2$  at each. At the selected places we have approximations with spectral bound below  $w(Y)$ . There the multiplier may be large, magnifying even a small error.

To see the signs, write the trace as  $G$ , the sum of the approximations to the selected contributions as  $A$ , and all remaining errors as  $R$ . Then  $G = Y + A + R$ , so that  $Y = (-A) + G - R$ . The entries of  $-A$  may be complex. In the argument for tensor powers we replace  $-A$  by a dyadic tensor  $Z$  of small spectral value. The difference  $-A - Z$  joins  $-R$  in the norm error.

Here let  $H$  bound the logarithmic size of  $T$ , including denominators. Suppose that at each selected place  $T$  is within  $2^{-Q}$  in Frobenius norm of a member of a polynomial family whose bound for  $\mathcal{P}$  is at most  $w(Y) - g$  at every assignment of the parameters. The uniformity lets us vary the parameters to control the dyadic denominators; taking tensor powers amplifies even a shrinking gap. We call these descriptions polynomial certificates (Definition 16.1). Write  $\rho$  for the sum of the local degrees of the selected places divided by  $[K : \mathbf{Q}]$ . Theorem 16.4 rules out a sequence of such approximations with  $\rho Q \geq H/g^4$  under its size, accuracy and growth conditions. It also requires certificates with bound  $w(Y) + 1$  for all conjugates of  $T$ .

At a finite place the approximation can instead be a polynomial evaluated at a local point. We lift the scalars multiplying its coefficient tensors to K. Subtracting the resulting correction then gives the local divisibility used in forming the trace. To approximate the correction with the required spectral bound, we recover the same coefficient tensors by interpolating on the complex sheets of the parameter variety. This gives Theorem 16.7.

Outline of the proof. Section 2 treats a single flattening, using divisibility to bound a minor from below and singular values to bound it from above. Integrating these rank bounds over cuts does not give the sum rule needed for the trace. Part I recalls the spectral functionals that give that rule.

In Part II we change the comparison of tensors to admit both errors. On a Euclidean space carrying compatible functionals for this comparison, we arrange many copies in a lattice box and contract to its boundary. The error bounds improve with the number of tiles, whereas the number of external bits grows only as the size of the boundary. Recovering the shared indices from those bits then forces the lower bound (Sections 6–8).

Part III constructs these spaces by induction on dimension. Failure to realize the next dimension would allow us to shorten a computation of the identity on wires enough to violate the bound in the current dimension. The induction adapts the construction and parts of the exposition of [32, Sections 2–16]. The new comparison requires control of denominators and absolute errors throughout the substitutions.

Part IV returns to field traces. Section 16 proves the two transfer theorems; Section 17 constructs polynomial certificates for matrix products. The appendices concern ordinary spectral functionals: Appendix A computes their values on abelian code tensors, and Appendix B treats exterior powers with a score assigned to each exterior basis vector.

<!-- page 5 -->

## Contents

1. Introduction 1 Part I. Spectral functionals and shared indices 6 2. A rank bound with two errors 6 3. Spectral points and distances between points 7 4. Copying an index within a Euclidean region 9 12 Part II. Comparing tensors with two kinds of error 5. Modular comparison and Euclidean flats 12 6. A lower bound for shared indices at high precision 18 7. Recovering a lower bound from boundary data 22 8. The two-error bound for products of shared indices 26 Part III. Existence of modular spectral flats 34 9. Induction on the dimension of a flat 34 38 10. Compressing the internal wires of a replicated network 11. Reducing compression to exact permutation calls 50 12. Local distance tests for permutation routing 53 13. Routing tagged permutations with shorter calls 57 14. Iterating the compression step 65 15. Recovering the identity on the original rails 69 Part IV. Tensor approximation over number fields 75 75 16. Spectral bounds and approximation across places 17. Spectral bounds for matrix products 85 Appendix A. The Gaussian cut formula for abelian codes 92 97 Appendix B. Spectral values of scored exterior powers References 103

<!-- page 6 -->

<span id="page-5-1"></span><span id="page-5-0"></span>

## Part I. Spectral functionals and shared indices

## 2. A rank bound with two errors

A cut partitions the points into two nonempty sets S1, S2. Grouping all indices on each side gives a matrix called the flattening. We first prove stability of its rank by estimating a minor both in absolute value and in divisibility.

Let  $Y = \bigotimes_{\nu} D_{I_{\nu}}(d_{\nu})$  be a product of shared indices. For a cut  $S_1, S_2$ , put

$$r = \prod_{\nu:\, I_\nu \cap S_1 \neq \emptyset,\ I_\nu \cap S_2 \neq \emptyset} d_\nu.$$

Order the rows by the values of the indices internal to S1 and then by the values of the crossing indices. Order the columns in the same way using S2. Delete the rows or columns whose repeated copies of an index already disagree on one side. For each pair of internal assignments the remaining block is Ir, since a row and a column give a nonzero entry precisely when their crossing values agree. All these blocks have disjoint entries. The flattening is thus an all-ones matrix tensored with Ir, after deleting zero rows and columns, and its rank is r. See also Zhou [45, Lemma 2.26].

<span id="page-5-2"></span>Theorem 2.1 (Rank under a norm error and a divisible error). Let Y be a product of shared indices. Suppose

 $Y = Z + G + E, \quad Z \in 2^{-b} \mathbf{Z} \text{ entrywise,} \quad G \in 2^q \mathbf{Z} \text{ entrywise,} \quad \|E\|_F \leq \epsilon \|Y\|_F$   
*for integers  $b \geq 0, q \geq 1$  and  $0 \leq \epsilon < 1$ . Fix a cut and let  $r$  be the rank of the flattening of  $Y$ . Then the rank  $R$  of the flattening of  $Z$  satisfies*

$$R \geq (1 - \epsilon^2)r \frac{q - \log_2(1 + \epsilon/\sqrt{1 - \epsilon^2})}{a + b}.$$

Proof. First find an identity block on which the relative Frobenius error is small. For a nonzero minor of the perturbed block, divisibility bounds it below and singular values bound it above.

*Rank of the perturbed block.* The squared Frobenius norm of  $Y$  is  $r$  times the number of identity blocks described above. The sum of the squared norms of the restrictions of  $E$  to these blocks is at most  $\epsilon^2 \|Y\|_F^2$ . One block therefore has restriction  $E_0$  with  $\|E_0\|_F^2 \leq \epsilon^2 r$ . Write  $B = Z_0 + G_0 = I_r - E_0$  for the restriction of  $Z + G$  to this block. If  $s = \text{rank } B$ , the restriction of  $E_0$  to the kernel of  $B$  is the identity. Using an orthonormal basis that contains a basis of this kernel gives  $s \geq (1 - \epsilon^2)r > 0$ .

*Recovering a bound for  $R$ .* The divisible summand could itself have full rank. To separate its contribution, take a nonzero minor  $D$  of order  $s$  in  $B$ . The more rows in its expansion come from  $G_0$ , the larger the power of two they contribute. If  $R \leq s$ , expand by multilinearity in the rows, taking each row from  $Z_0$  or  $G_0$ . The terms vanish whenever more than  $R$  rows come from  $Z_0$ . Every term with  $j \leq R$  rows from  $Z_0$  is an integer multiple of  $2^{q(s-j)-bj}$ , as we see by factoring  $2^{-b}$  out of each of those rows and  $2^q$  out of every other row. Hence

$$|D| \geq 2^{q(s-R)-bR}.$$

For the upper bound, the Frobenius norm of the submatrix of  $I_r$  in this minor is at most  $\sqrt{s}$ . The norm of the submatrix of  $E_0$  is at most  $\epsilon\sqrt{r}$ . The product of the singular values of their difference is bounded by the  $s$ -th power of the root mean square of those singular values. Thus

$$|D| \leq (1 + \epsilon \sqrt{r/s})^s.$$

Comparing the two bounds gives  $R \geq s(q - \log_2(1 + \epsilon\sqrt{r/s})) / (q + b)$ . If the factor in the theorem is positive, use  $s \geq (1 - \epsilon^2)r$  both in that factor and outside it. If the factor is nonpositive, the conclusion follows from  $R \geq 0$ . The case  $R > s$  follows directly from  $s \geq (1 - \epsilon^2)r$ .  $\square$ 

<!-- page 7 -->

**Integrating the cut bounds.** There is a spatial interpretation of the exact rank formula. Place  $S$  in  $\mathbf{R}^2$  and draw a standard Gaussian vector  $g$ . Use  $g \cdot x$  as the coordinate of  $x$ . A threshold  $t$  cuts  $S$  according as this coordinate is below or above  $t$ . For a nonzero tensor  $T$ , integrate the base-two logarithm of its flattening rank over these thresholds and take the Gaussian average, with the normalization  $\sqrt{2\pi}/2$ . For thresholds outside the projected range use the trivial cut of rank 1. For a shared index on  $I$  the interval of thresholds separating  $I$  has length  $\max_{x \in I} g \cdot x - \min_{x \in I} g \cdot x$ . Consequently the integrated logarithmic rank of a product  $Y$  is exactly

$$w(Y) = \sum \Delta(I_\nu) \log_2 d_\nu, \quad \Delta(I) = \sqrt{2\pi} \mathbf{E} \max_{x \in I} g \cdot x.$$
This is the integral of the sum of the crossing-index contributions. For two points the Gaussian projection of their difference has standard deviation equal to their distance. Since the onedimensional Gaussian absolute moment is p 2/π, the width of two points is their distance. For three points the range of three projected numbers is half the sum of their three pairwise absolute differences, so their width is half the perimeter. The same formula holds for a convex polygon. Going around its boundary, the projected coordinate increases from its minimum to its maximum on one arc and decreases on the other. Thus the sum of the absolute projected edge lengths is twice the range. Taking expectations gives half the perimeter as the width.

For the representation of this width by cut diversities, see Bryant and Tupper [9, Propositions 7 and 9]. For the Gaussian cut formula for products of shared indices, see [45, §4.3, p. 78]. Theorem 2.1 bounds each cut rank from below. Under its hypotheses  $Z \neq 0$ , since otherwise the error on each unit entry of the target has modulus at least one. We can thus take the maximum of the bound and one before taking the logarithm.

**Why the integral does not suffice for a trace.** At each cut, the rank of a sum is at most the sum of the ranks. If both summands and their sum are nonzero, this bounds the log rank by one plus the larger log rank. But which summand is larger can vary with the cut. Integrating the pointwise maximum therefore need not give the maximum of the two integrals. Since the log ranks are nonnegative, we get a bound by  $\Delta(S)$  plus the *sum* of the two integrals. In the trace we need a bound by  $\Delta(S)$  plus their *maximum*.

For example, take points at 0, 1, 2 on a line. For a related example on a square see [32, Section 1.1]. A size- $d$  label joining the first two points and one joining the last two each have integrated logarithmic rank  $\log_2 d$ . In their direct sum over all points each of the two threshold intervals has rank  $d + 1$ , giving  $2 \log_2(d + 1) > \log_2 d + 2$  for  $d > 1$ . The sum can also be realized as an ordinary sum by placing its two terms in disjoint local blocks. The excess over the larger integral grows without bound. We will obtain the required sum law by taking the logarithm of a function that adds on direct sums. Appendix A identifies a class of tensors for which the spectral value agrees with the cut integral.

## 3. Spectral points and distances between points

<span id="page-6-0"></span>We need a bound for sums of tensors, even when the summands use different auxiliary points. We recall the rules for exact tensor restrictions from [32, Sections 2–5]. The bound for a sum depends on the positions of its output indices. This makes the geometry of the points part of the argument.

**3.1. Restrictions and spectral points.** Fix a field  $F$  and a finite set  $I$  of at least two points. A tensor has one finite-dimensional space at each point. Write  $X \leq Y$  if a tensor product of linear maps, one at each point, sends  $Y$  to  $X$ . We call  $X$  a *restriction* of  $Y$ . Tensor products group the factors at each point. In  $X \oplus Y$  the two summands occupy separate blocks at every

<!-- page 8 -->

point. Up to mutual restriction these operations give a commutative semiring. Write  $X^n = X^{\otimes n}$  and  $lX$  for a direct sum of  $l$  copies of  $X$ . For  $\emptyset \neq S \subseteq I$ , the shared label

$$D_S(q) = \Delta_S(q) = \sum_{j=1}^{q} \bigotimes_{s \in S} e_j$$

has factor 1 in a one-dimensional space at each remaining point for  $q \geq 1$ . Take  $D_I(0) = 0$  and  $R_F(0) = 0$ . Thus  $lX = D_I(l) \otimes X$ .

Following Strassen [40, p. 119, (3.5)–(3.9)] and [32, Section 2.1], a *spectral point*  $\varphi$  is a restriction-monotone semiring homomorphism into  $\mathbf{R}_{\geq 0}$  preserving zero and one. Flattening rank across any nontrivial cut is an example. On  $T \neq 0$  we have  $1 \leq \varphi(T) \leq R_F(T)$ , since we can select a nonzero entry, and the rank  $R_F(T)$  is the least  $r$  with  $T \leq D_I(r)$ . Throughout Parts I–III logarithms are to base two unless another base is indicated.

<span id="page-7-1"></span>**Proposition 3.1** (Spectral comparison and scalar extension). *The space of spectral points is compact for pointwise convergence. For nonzero  $X, Y$ , if  $\varphi(X) < \varphi(Y)$  at every spectral point, there is a fixed integer  $C$  with  $X^n \leq CY^n$  for every  $n \geq 1$ . Under any field extension the possible joint evaluations on tensors defined over the ground field stay the same.*

*Proof.* The axioms are closed in the product of the intervals  $[0, R_F(T)]$ . The other assertions are [32, Lemmas 2.2 and 2.3], using Strassen's spectral theory [40]. For scalar extension in the bilinear case see also [39, Proposition 5.3(i)] and [40, Theorem 3.10].  $\square$ 

**3.2. Points and distances.** At a fixed placement, a spectral functional of scale  $a > 0$  is  $H = a \log_2 \varphi$ . At scale zero let  $H$  vanish on nonzero tensors. Always set  $H(0) = -\infty$  and  $2^{-\infty} = 0$ . Define

$$\delta(S) = H(D_S(2)), \quad d(x, y) = \delta(\{x, y\}).$$

Comparing powers of  $q$  with powers of two gives  $H(D_S(q)) = \delta(S) \log q$  for  $q \geq 1$ . Joining two wires at a common end gives the triangle inequality for the pseudometric  $d$ . A diagonal supplies each pairwise wire, and one can produce the diagonal by equating the incident wire labels at each vertex of a tree joining  $S$ . Thus

<span id="page-7-0"></span>
$$\text{diam}(S) \leq \delta(S) \leq \sum_{xu \text{ in the tree}} d(x, y), \quad \delta(I) = a.$$

tre

For these bounds see also [45, Lemma 3.1] and, for diversities, [9, Theorems 3–4].

We can now bound the change in a spectral functional when we move an index. For a placement  $x = (x_i)$  of the indices of  $T$ , group the indices at each point, insert trivial factors elsewhere and write  $H(T; x)$  for the value. Moving index  $i$  of dimension  $q_i$  uses one wire of that dimension, by contraction at its old point. Moving back gives, for  $T \neq 0$ ,

$$(3.1) \quad |H(T; x) - H(T; y)| \leq \sum d(x_i, y_i) \log q_i.$$

Thus points at zero distance can be identified.

A *spectral space* is a metric space carrying such values on every finite placement, unchanged by insertion of trivial factors, with the given distances as binary wire values. On every finite  $S$  of positive diameter the values must come from one spectral point on  $S$  with scale  $\delta(S)$ . Nonzero tensors at a single point have value zero. By [32, Section 2.2], each finite functional gives a spectral space on the metric quotient. In particular  $2^{H/\delta(S)}$  is additive on direct sums taken only on  $S$  when  $\delta(S) > 0$ . This also holds for a list with repeated points, since grouping

<!-- page 9 -->

its direct-sum factors adds only unused blocks. Mapping the blocks to the common output space at each point gives a tensor restriction from the direct sum to the sum. Hence

<span id="page-8-6"></span>
$$(3.2) \quad H\left(\sum_{j=1}^l T_j\right) \leq \max_j H(T_j) + \delta(S) \log l$$

for tensors with common output spaces on  $S$ , including a singleton. The last term depends only on the output points. Thus two constructions can use quite different auxiliary points. We may bound the spectral value of each summand, delete the trivial factors left at the auxiliary points and only then take the direct sum.

**Convexity along geodesics.** Write  $[x, y]_t$  for the point at fraction  $t$  of a geodesic segment. We use the following results of [32, Section 2.3, Proposition 3.3, Corollary 3.4, Theorem 4.3 and Lemma 4.4].

<span id="page-8-4"></span>**Lemma 3.2** (Joint convexity). *For each index  $i$  of  $T \neq 0$  let  $z_i$  have distances  $td_i$ ,  $(1 - t)d_i$  to  $x_i, y_i$ , where  $d_i = d(x_i, y_i)$  and  $0 \leq t \leq 1$  is common to all indices. Then*

$$H(T; z) \leq (1 - t)H(T; x) + tH(T; y).$$

<span id="page-8-2"></span>**Proposition 3.3** (Spectral geometry). *Every spectral space admits a complete geodesic spectral extension. Positive rescaling, completion and pointed metric ultralimits preserve spectral structure, taking limits simultaneously on all placed tensors.*

<span id="page-8-5"></span>**Theorem 3.4** (Squared midpoint inequality). *Every complete geodesic spectral space is CAT(0). Distances within geodesic triangles are bounded above by distances in the Euclidean comparison triangles. In particular, for  $m = [x, y]_{1/2}$ ,*

$$d(z, m)^2 \leq \frac{1}{2}d(z, x)^2 + \frac{1}{2}d(z, y)^2 - \frac{1}{4}d(x, y)^2.$$

The curvature theorem uses the shifted crossing estimate of [32, Theorem 4.1], drawing on the bosonic construction in [13, Appendix B, (53)–(56)] and the integral fermionic construction of Khoruzhii [22, Sections 3–4].

#### 4. COPYING AN INDEX WITHIN A EUCLIDEAN REGION

<span id="page-8-0"></span>A *flat* is an isometric copy of a whole Euclidean space. The shared-label formula of [32, Theorem 5.3] holds on flats. Later we shall also encounter convex regions that need not extend to whole flats in the given space. We first bound the increase in  $H$  on copying a label in a general spectral space, then use this estimate to pass from whole flats to regions.

A tensor  $T \neq 0$  has a *readable label* on a nonempty set  $A$  if the local spaces at those points split into blocks indexed by  $j = 1, \dots, q$ , and  $T$  has support only where the block indices agree. Write  $T_j$  for the resulting pieces. Outside  $A$  they can occupy the same spaces. Write  $T_B^+$  for the tensor with a copy of the label appended at each point of a finite set  $B$ . We shall need two consequences of readability. The first bounds the increase in  $H$  by the change in the diagonal value from the original set of readers to the enlarged set. The second bounds  $H(T)$  from below in terms of its blocks.

<span id="page-8-7"></span><span id="page-8-3"></span>**Corollary 4.1** (Copying a readable label and evaluating the blocks). *In every spectral space,*

$$(4.1) \quad H(T_B^+) \leq H(T) + (\delta(A \cup B) - \delta(A)) \log q.$$

*For every probability vector  $p$  on the nonzero blocks,*

<span id="page-8-1"></span>
$$(4.2) \quad H(T) \geq \delta(A)h(p) + \sum_{j:p_j>0} p_j H(T_j), \quad h(p) = - \sum_{j:p_j>0} p_j \log p_j.$$

<!-- page 10 -->

Proof. Expose the label in a separate basis register at each point of A by a local embedding with left inverse. Apply [32, Proposition 5.2] successively to the new points, telescoping the increments. For the two-reader trilinear case over C see [29, Lemma 3.3] and [30, Proposition 3.1 and Corollary 3.2]. Houxi Lü [26, Proposition 2.1] gives an interpolation argument for this trilinear case in arbitrary characteristic over fields with sufficiently many elements. The tworeader trilinear case of (4.2) is [33, Section 9.2, (9.1)].

To prove (4.2), we want to separate many blocks that become identical after permuting factors. For rational  $p$  take  $n$  clearing its denominators. In  $T^n$  project at one reader onto words with  $np_j$  occurrences of  $j$ . There are  $L = n!/ \prod_j (np_j)!$  such words. Readability means that the same word occurs at every point of  $A$ . Copy it to all points in the support  $S$  of the placement, increasing  $H$  by at most  $(\delta(S) - \delta(A)) \log L$ . Now each point can use the word to permute the factors into standard order and retain the word index, producing  $D_S(L) \otimes \bigotimes_{p_j > 0} T_j^{np_j}$ . The output word contributes  $\delta(S) \log L$ . Subtracting the upper bound for copying it gives  $nH(T) \geq \delta(A) \log L + \sum_{p_j > 0} np_j H(T_j)$ . Divide by  $n$  and let  $n$  tend to infinity through multiples of the common denominator. Then  $n^{-1} \log L \rightarrow \mathsf{h}(p)$  by Stirling's formula. Continuity gives the result for all  $p$ .  $\square$ 

**Translations and dilations on a flat.** As in [32, Lemma 5.1], joint convexity makes the value of a fixed nonzero tensor constant under translations. Indeed, along any translation line the value is bounded above by the weighted wire length for moving all indices to the first one. This bound is independent of the translation, and a convex function bounded above on the whole line is constant. Likewise  $H(T; tx)/t$  is nondecreasing in  $t > 0$  by convexity from the collapsed placement and bounded by transport. The limit as  $t \rightarrow \infty$  gives a homogeneous system dominating the original one. The normalized points remain spectral by compactness, since the rescaled diagonal values stay between diameters and spanning-tree lengths. All comparisons respected at every placement persist in the limit.

Fix a homogeneous system on a flat. Let the points of a nonzero tensor  $T$  move from the origin with velocities  $u_i$ . At time  $t > 0$  we have  $H(T; tu) = tH(T; u)$ . Thus the geometric tensor functional  $H$  gives the rate of growth along this ray. For fixed  $T \neq 0$ , convexity and positive homogeneity make  $u \mapsto H(T; u)$  a support function. We do not assume that the original system is homogeneous. On products of diagonals all systems on the flat agree. The formula for convex regions is proved in [31, proof of Lemma 2.2, pp. 8–9]. We include the argument.

<span id="page-9-1"></span>Theorem 4.2 (Flat diagonal law). *If a convex subset of $\mathbf{R}^D$ embeds isometrically in a spectral space, then on every nonempty finite subset $V$ of this region,*

<span id="page-9-0"></span>
$$\delta(V) = \Delta(V) = W(V) = \sqrt{2\pi} \mathbf{E} \max_{v \in V} G \cdot v, \quad G \sim N(0, I_D). \quad (4.3)$$

Here $W$ is the normalized mean width, the mean-width diversity of Bryant and Tupper [9, Example 10 and (3)]. As reported in [45, §3.2, after (16)], Bryant and Tupper pointed out that this diversity gives the value of the binary diagonal on a Euclidean flat.

*Proof.* Singletons have value zero. Suppose that  $V$  has at least two points. Adjoining a point of the convex hull to  $V$  leaves  $\delta(V)$  unchanged. Indeed, with the original legs fixed, the value of the diagonal with one additional leg is convex in the latter's position and equals  $\delta(V)$  at the old points by copying at a single point. Contracting the extra leg against the all-ones covector recovers the original diagonal and gives the reverse bound. Work in the affine span of  $V$  and choose the origin in the relative interior of its hull.

The first variation at a point. At every relative interior point y of the hull, and for any nonempty finite set E of vectors in this span,

$$\lim_{h \downarrow 0} \delta(y + hE)/h = W(E).$$

<!-- page 11 -->

The limit exists by convexity and transport. In a pointed ultralimit at  $y$  with distances scaled by  $1/h$ , the region contains a whole flat, since every bounded set of vectors fits for all small  $h$ . Apply Proposition 3.3 and [32, Theorem 5.3]. In particular the convex function  $t \mapsto \delta(tV)$  has right derivative  $W(V)$  at zero, giving  $\delta(V) \geq W(V)$ .

*The first variation of a finite configuration.* For the reverse inequality we bound the right derivative at each  $0 < t < 1$ . The choice of origin ensures that all points of  $tV$  are then in the relative interior, so the preceding limit applies at each of them. Copying a label separately from each  $tv$  to  $(t + h)v$  would give a sum over all  $v$ . By first making the label available at nearby points of the hull, we obtain a bound to which only a maximizer in each direction contributes in the limit. For each  $v \in V$  put  $y = tv$  and  $E = tV - y$ . At fixed  $M > 0$  and small  $h > 0$ , the points  $y + hME$  are in the hull of  $tV$ . Adjoin them without changing the diagonal value. To add the point  $y + hv$ , copy from just  $y + hME$ . By (4.1) the increase in the diagonal value divided by  $h$  is at most

$$\frac{\delta(y + h(ME \cup \{v\})) - \delta(y + hME)}{h} \rightarrow \sqrt{2\pi} \mathbf{E} \left( G \cdot v - M \max_{e \in E} G \cdot e \right),$$

where  $r_+ = \max(r, 0)$ . As  $M \rightarrow \infty$ , the integrand is dominated by  $(G \cdot v)_+$  since  $0 \in E$ , and it vanishes in the limit unless  $v$  maximizes  $G \cdot v$  on  $V$ . Add all the new points this way and delete the old and auxiliary points. Distinct points tie only on a Gaussian null set, and the maximum is nonnegative since the hull contains the origin. Summing the limits therefore bounds the right derivative by  $W(V)$ . The function is Lipschitz by (3.1), so integration gives the upper bound.  $\square$ 

**Lemma 4.3** (Upper bound for a three-point label). *Even for three points in a general spectral space,*

$$2\delta(\{a, b, c\}) \leq d(a, b) + d(b, c) + d(c, a).$$
*Proof.* The coordinate restriction in [32, Section 5.1, pp. 24–25] extracts a diagonal of size  $n^{2-o(1)}$  from three size- $n$  wires using Behrend’s progression-free sets [6]. Monotonicity therefore gives

$$(2 - o(1))\delta(\{a, b, c\}) \log n \leq (d(a, b) + d(b, c) + d(c, a)) \log n.$$
Divide by  $\log n$  and let  $n$  tend to infinity. See also Strassen [39, Theorem 6.6 and Corollary 6.7] for extraction by degeneration. For the ordinary extraction rate over  $\mathbf{C}$  in reciprocal convention see Vrana and Christandl [43, Theorem 1, (7)]. For the monomial form on graphs see [12, Theorem 1.44].  $\square$ 

<!-- page 12 -->

<span id="page-11-1"></span><span id="page-11-0"></span>

## Part II. Comparing tensors with two kinds of error

## 5. Modular comparison and Euclidean flats

In a trace we encounter an error small in norm together with an integral error divisible by a power of two. Neither controls the other. We will require spectral points to respect a comparison allowing both. Ordinary spectral geometry will still apply to such points, but we must establish anew that they realize Euclidean distances. In this section we pass from the comparison to a test involving only finitely many distances. If modular spectral spaces contain no Euclidean flat of a given dimension, they cannot even approximate the distances between the corners of the unit cube in that dimension.

5.1. Asymptotic comparison over the dyadic rationals. The dyadic comparison tests two tensors on all sufficiently large powers. At every coordinate the error may be the sum of a multiple of a prescribed power of two and a small residual. Both errors can occur at the same coordinate. We also bound the size of the tensor restrictions used in the test. A dyadic number has height at most h if its denominator in lowest terms and its absolute value are both at most 2 h . This bound includes the possible magnitude of an integer map entry. The maps in the definition have a height bound linear in the power being tested.

<span id="page-11-2"></span>**Definition 5.1.** For tensors  $X, Y$  with dyadic entries in specified bases on the same set of at least two points, write  $X \preceq_M Y$  if, for every  $\epsilon > 0$  and every positive integer  $c$ , all sufficiently large  $n$  admit a restriction  $P_n$  of at most  $2^{en}$  direct copies of  $Y^n$  such that

$$X^n = P_n + G_n + L_n, \quad (G_n)_i \in 2^{cn} \mathbb{Z}, \quad |(L_n)_i| \leq 2^{-cn}.$$

The restriction maps have dyadic entries of height  $O_{X,Y,c,\epsilon}(n)$ .

Call  $G_n$  the *high error* and  $L_n$  the *low error*, according to the two cutoffs on binary powers. The denominators of the next maps can reduce the exponent  $cn$  of  $G_n$ . Their magnitudes, together with the number of entries they combine, can enlarge  $L_n$ . Since the definition allows every fixed accuracy rate  $c$ , we can increase the rate of an inner comparison to allow for both losses.

<span id="page-11-3"></span>Lemma 5.2. The relation ⪯M defines a semiring preorder on rational tensors up to mutual restriction. It includes rational restriction, is preserved by grouping points and by adjoining trivial points, and is monotone for the rank of every bipartite flattening.

Proof. Every rational tensor has an integral representative after a scalar rescaling. To include exact rational restrictions, take the nth tensor power of the given tensor restrictions. The dimensions, entry magnitudes, and numbers of products per output entry are all at most 2 O(n) . Rounding each local rational entry to O(n) binary fractional places, with sufficiently large constant, produces the required absolute accuracy.

For  $X \preceq_M Y \preceq_M Z$ , we must substitute an approximation to  $Y^n$  into the maps producing the approximation to  $X^n$ . Fix this outer comparison first with half the allowed copy exponent and a slightly larger accuracy rate than required. The output term count, absolute amplification, and common denominator of products of its map entries are at most  $2^{Cn}$  for some fixed  $C$ . The denominator bound uses the dyadic form of the entries and the fixed number of points. Use the other half of the copy exponent for the inner comparison and a rate large enough to absorb these losses. The composed low errors sum to within the prescribed absolute error. The composed high errors retain the prescribed divisibility. Composing the tensor restrictions increases the heights by  $O(n)$ . This also shows independence of the chosen dyadic representatives.

*Flattening ranks.* Take integral representatives. Suppose the ranks of  $X, Y$  across a cut are  $r > s$ . From the flattening of  $X$  choose an invertible  $r \times r$  submatrix  $A$ , and choose  $\epsilon$  with

<!-- page 13 -->

2 ϵ s < r. On the submatrix indexed by the powers of the chosen rows and columns, a comparison would give the integer matrix

$$M = A^{\otimes n} + 2^{cn} N$$

within entrywise distance  $2^{-cn}$  of a matrix of rank at most  $2^{en}s^n$ . Here  $N$  is integral. The entries of  $(A^{-1})^{\otimes n}$  have denominators dividing  $|\det A|^n$ . Let  $v_2(|\det A|)$  denote the exponent of two in  $|\det A|$ . If  $c > v_2(|\det A|)$ , then  $(A^{-1})^{\otimes n}M$  equals the identity modulo two in the ring of rationals with odd denominator. Its determinant is odd in this ring, so  $\det M$  is a nonzero integer. The operator norm of the entrywise error matrix is at most  $r^n 2^{-cn}$ , so all but at most  $2^{en}s^n$  singular values of  $M$  are at most  $r^n 2^{-cn}$ . Every singular value is at most  $2^{O(n)}$  by the map bounds at the fixed rate  $c$ . Choose also  $c > 1 + \log r$ . The proportion of singular values with only the larger bound tends to zero, and their product with the others tends to zero. This contradicts  $|\det M| \geq 1$ .

Semiring operations. Tensoring with a fixed dyadic tensor can enlarge the absolute error and decrease divisibility by exponential factors at power n. Again, an increased starting rate absorbs them. When at least two points remain after grouping, take the tensor product of the maps in each group and restrict to matching direct-sum blocks. At a single point the comparison reduces to exact restriction. A nonzero supply produces any output, and if the supply is zero then the flattening test before grouping forces the output to be zero. An adjoined trivial point sums the copy labels.

For addition, compare  $X \oplus Z$  with  $Y \oplus Z$ . Flattening rank settles  $Y = 0$ . Otherwise take primitive integral  $Y$  and integral  $X, Z$ . Coordinate covectors select the entries of  $Y$ . A Bézout combination of these entries therefore supplies the unit from a fixed direct multiple of  $Y$  using integral maps. By expanding  $X$  in coordinates, a fixed multiple  $RY$  supplies  $X$  by integral maps as well.

In the  $n$ th power of a direct sum, each word in the two summands is a separate block at every point. If the word contains  $j \geq \theta n$  factors  $Y$ , apply the comparison at power  $j$ . With  $\theta > 0$  fixed, a sufficiently large comparison rate allows for the other  $n - j$  factors and for changing from power  $j$  to power  $n$ . In every remaining word use the integral restriction from  $R^j Y^j$ . Choose  $\theta$  small enough that  $R^{\theta n}$  meets the copy bound. The copies can be used on all words simultaneously because the maps at each point are block diagonal. This proves compatibility with addition.  $\square$ 

A modular spectral point is a spectral point over Q that is also monotone for ⪯M. We use modular for values and spaces built from these points. The modular spectrum is closed in the ordinary spectrum and contains every bipartite flattening rank. Strassen’s theorem compares powers with a subexponential multiplicity. Here we can absorb that multiplicity into Definition 5.1 itself. This will let us use weak spectral inequalities.

<span id="page-12-0"></span>Lemma 5.3 (Spectral comparison). For rational tensors X, Y on the same set of at least two points,

$$X \preceq_M Y \iff \varphi(X) \leq \varphi(Y) \text{ for every modular spectral point } \varphi.$$

*Proof.* Monotonicity gives necessity. Lemma 5.2 gives the hypotheses for the preordered-semiring form of Strassen's asymptotic spectrum theorem [44, Definitions 2.4, 3.1 and Theorem 3.22]. We apply it to the nonzero tensor classes. Projection gives  $X \preceq_{\mathrm{M}} X \oplus Y$ . The natural numbers embedded as sums of units have their usual order by flattening rank. Every nonzero tensor is at least the unit and at most a finite sum of units by exact restriction. The theorem therefore gives integers  $K_j = 2^{o(j)}$  with  $X^j \preceq_{\mathrm{M}} K_j Y^j$ .

To recover the defining test at all large powers  $n$ , take nonzero integral representatives with  $Y$  primitive. Given  $c, \epsilon$ , fix a block length  $j$  such that  $\log K_j < \epsilon j/3$ , and write  $n = jt + r$  with

<!-- page 14 -->

 $0 \leq r < j$ . Apply the comparison  $X^j \preceq_M K_j Y^j$  at power  $t$ . The  $K_j^t$  choices from the direct sum, together with the extra copies in the test, give at most  $2^{2ejt/3}$  copies. The leftover  $X^r$  is an exact integral restriction of a bounded multiple of  $Y^r$  as in the preceding proof. A sufficiently large block accuracy rate, for example  $cj + O_{X,j,c}(1)$ , preserves both precision requirements after introducing the leftover factors. For fixed  $j$ , the heights remain  $O(n)$ . Thus the required test holds for every sufficiently large  $n$ . A zero target is trivial, and flattening rank excludes a zero supply for a nonzero target.  $\square$ 

At an even radix, a high error still contains a power of two. The maps at the separate points can be rounded while keeping that error unchanged. Thus a comparison at any fixed even radix implies the dyadic comparison.

**Lemma 5.4** (Even radices). *For a fixed even integer  $D \geq 2$ , define  $X \preceq_D Y$  on integral representatives by Definition 5.1, replacing the two error scales by  $D^{cn}, D^{-cn}$  and allowing maps with entries in  $\mathbb{Z}[1/D]$  of absolute value at most  $D^{O(n)}$  and denominators dividing  $D^{O(n)}$ . Then  $X \preceq_D Y$  implies  $X \preceq_M Y$ . Consequently a modular spectral point is monotone for all these comparisons simultaneously.*

*Proof.* Use a radix- $D$  test with accuracy rate  $c + 1$ . Since  $D$  is even, its high errors belong to  $2^{cn} \mathbb{Z}$ . Once the maps are fixed, round their entries to sufficiently many  $O(n)$  binary fractional bits. There are at most  $2^{O(n)}$  products per output entry, each containing a fixed number of map entries of magnitude  $2^{O(n)}$ . Rounding adds at most  $2^{-(c+1)n}$  to the absolute error, leaving the dyadic copy and height bounds of Definition 5.1.  $\square$ 

5.2. Geodesic extensions and Euclidean flats. We now pass from a functional on finitely many points to the geometry of modular spectral spaces. The point is to insert positions on geodesics while retaining monotonicity for the two-error comparison.

Moving an index over a wire of length zero preserves its value. Thus a modular spectral functional descends to the metric quotient of its points. To restrict the placement to a subset  $S$  of positive diameter, evaluate  $H$  after inserting trivial factors at the other points and use the spectral point  $T \mapsto 2^{H(T)/\delta(S)}$ . The argument for finite lists in Section 3 gives compatibility with restriction, grouping, and insertion of trivial points. These operations retain modular monotonicity by Lemma 5.2. The monotonicity inequalities also pass to positive rescalings, completions, and pointed ultralimits, since the values on finite lists converge.

We adapt [32, Theorem 3.1(1)]. If the prescribed lengths of the two new wires were impossible, a finite set of tests would detect the failure. We turn these tests into a tensor comparison, then eliminate the new point while controlling heights and both errors.

<span id="page-13-0"></span>**Lemma 5.5** (Insertion on a segment). *Fix a modular spectral point on a finite set of points with the scale of its value equal to one. For  $a, b$  at distance  $d > 0$  and  $0 \leq \rho \leq 1$ , it extends, with its old evaluations unchanged, to a modular point having a marked point  $p$  at distances  $\rho d$  from  $a$  and  $(1 - \rho)d$  from  $b$ . It may coincide with an old point in the metric quotient.*

*Proof.* Write  $\varphi = 2^H$  for the old spectral point. Prescribe  $\varphi$  on old tensors with a trivial new factor. Prescribe  $2^{nd}$  and  $2^{(1-\rho)d}$  for the two new wires. Write  $f$  for these prescribed values and their formal products. If they have no modular realization, compactness gives a finite list of  $s$  nonzero tensors and  $\sigma > 0$ . Take as tests only old tensors with integral representatives and trivial new leg, together with one copy of each new binary wire. Values on formal products then follow by multiplicativity. At every modular point, some ratio of an actual to a prescribed value, or its reciprocal, is at least  $1 + \sigma$ .

<!-- page 15 -->

*One comparison for all the tests.* Form the product  $T$  of the eth powers of the list, where  $(1 + \sigma)^e > 8s$ . Make  $2s$  variants  $T_i$  by changing one exponent to 0 or  $2e$ . Choose positive integer multiplicities  $L, L_i$  with

$$\frac{1}{8s} < \frac{L_i f(T_i)}{Lf(T)} < \frac{1}{4s}.$$

For each modular point  $\psi$ , doubling the exponent of a test with  $\psi/f \geq 1 + \sigma$ , or deleting one with  $f/\psi \geq 1 + \sigma$ , gives a variant with  $\psi(T_i)/f(T_i) > 8s\psi(T)/f(T)$ . Hence some  $L_i T_i$  has strictly greater value than  $LT$ . By Lemma 5.3,  $LT \preceq_M \bigoplus_i L_i T_i$ .

*Eliminating  $p$ .* We replace the two bundles at  $p$  by wires between  $a$  and  $b$ , preserving the prescribed total length on the target and rounding up on the supply. For a product containing  $u$  wires  $ap$  and  $v$  wires  $bp$ , let its primed version replace these wires by  $\lceil \rho u + (1 - \rho)v \rceil$  wires  $ab$ . The two bundles at  $p$  in the target have equal size because each new wire occurs exactly  $e$  times in  $T$ . Contract them by the identity pairing in each copy and sum over copy blocks. At power  $n$  this gives exactly  $(LT')^n$ . The contraction has integral entries of magnitude at most one. Extra absolute accuracy in the original comparison allows us to sum its exponentially many entries, and the divisibility is preserved.

Pull the pairing covector back through the linear map at  $p$  on the supply side. In a word of the direct sum, let the total bundle sizes be  $u_*, v_*$ . The pulled-back entries form a  $2^{u_*}$ -by- $2^{v_*}$  matrix between  $a$  and  $b$ . Use binary wires to transmit the smaller bundle's index to the other end, where both indices are then available to evaluate the matrix entry. The primed supply has at least  $\rho u_* + (1 - \rho)v_* \geq \min(u_*, v_*)$  binary wires for this operation. The new dyadic maps have height  $O(n)$ , since their entries are sums of at most exponentially many products with a fixed number of original map entries per product. This gives the comparison  $LT' \preceq_M \oplus_i L_i T'_i$  on the original points.

Evaluate it at the original modular point  $\varphi$ . There  $\varphi(T') = f(T)$ , since the target's two bundles have equal size. Also  $\varphi(T'_i) \leq 2f(T_i)$ , since the rounding adds at most one wire of length  $d \leq 1$ . Summing and applying the choice of multiplicities gives a strict upper bound below  $Lf(T)$ , a contradiction.  $\square$ 

From cube corners to a flat. The ordinary geometry suffices to fill in a cube once we have its corners. To use it for the modular comparison we must do all the interpolation inside a space that retains modular monotonicity.

<span id="page-14-0"></span>Lemma 5.6 (Filling a cube). In a complete geodesic spectral space an isometry on the corners of a Euclidean cube extends to an isometric embedding of the solid cube.

<span id="page-14-1"></span>Proof. This is [32, Section 4.4]. The construction uses geodesic interpolation one coordinate at a time in the given space. □ Proposition 5.7 (Extension of a modular spectral space). Every finite modular spectral space embeds, with all its values, in a complete geodesic CAT(0) modular spectral space. There exists a modular spectral line. If there is no modular spectral (k + 1)-flat, the distance matrices of 2 k+1 points in all such spaces stay a positive uniform distance, in the maximum norm, from the corner distance matrix of the unit (k + 1)-cube.

Proof. Insert midpoints for all pairs of current points in successive finite rounds, using Lemma 5.5. For each insertion we normalize the current positive scale to one and restore it afterwards. A singleton needs no insertion. On the union, Lemma 3.2 applied to a binary wire bounds the distance between two midpoints by half the sum of the distances between corresponding endpoints. All six points lie in some finite round. Hence midpoints extend continuously to the metric completion and bisection gives geodesics, as in Proposition 3.3. Transport extends the spectral values to the completion, and the inequalities for modular

<!-- page 16 -->

monotonicity persist in the limit. The underlying ordinary spectral space is now complete and geodesic, so Theorem 3.4 makes it CAT(0).

For the cube exclusion argument compare [32, Section 7]. Two points with the flattening rank have distance one. The extension just constructed joins them by a segment. Dilating at its midpoint and taking a pointed ultralimit yields a modular spectral line. Now suppose cube-corner distance arrays approach the unit (k + 1)-cube array in a sequence of complete geodesic modular spectral spaces. The pointed ultralimit at one corner has an isometric image of the cube corners. It is geodesic by taking limits of segments. Pass to its completion and use Lemma 5.6 to fill the solid cube within the same modular metric space. Dilating at the cube’s center and taking a further pointed ultralimit gives a modular (k + 1)-flat. Its absence thus forces the uniform separation asserted in the proposition. □

Existence in every dimension. We have a modular line. If the next flat were missing, we would have a uniform obstruction to realizing a cube. We shall use that obstruction to prove the following theorem.

<span id="page-15-0"></span>Theorem 5.8 (Euclidean flats for modular comparison). For every positive integer d there is a modular spectral d-flat.

Suppose k + 1 is the first missing dimension. Sections 6–8 prove a lower bound with both errors for wires in the available k-flat. Sections 9–15 use cube exclusion to compress contractions and route permutations. The resulting computation produces a tensor violating that very wire bound. Throughout this contradiction we use only the k-flat.

Once the theorem is proved, we can choose evaluations that agree under every isometric embedding of one Euclidean configuration into another. We record this consequence separately from the dimension induction.

Corollary 5.9 (Invariant Hilbert-space functionals). There is a modular spectral functional for every rational tensor placed in any real Hilbert space, compatible on all finite configurations. For each fixed tensor its value depends only on the labeled distances between its legs. On nonzero tensors the system is jointly convex and positively homogeneous in the leg positions. Each binary wire has value equal to its Hilbert length.

Proof. Apply the frame construction in the proof of [32, Theorem 6.1] to homogeneous modular functionals supplied in each dimension by Theorem 5.8 and the dilation argument after (4.2). Specifically, for finitely many pairs of congruent placements of nonzero tensors in a finitedimensional subspace of ℓ 2 , one can choose a linear isometric embedding of that subspace in a sufficiently high dimension so that the values within each pair differ by less than any prescribed tolerance. This step uses translation invariance and (3.1) for the chosen functionals. Direct the choices by inclusion of finite test lists, inclusion of finite-dimensional subspaces and decreasing tolerance. Project first to the chosen subspace, then apply its isometric embedding. By transport these values are bounded on each fixed nonzero placed tensor. Taking a cluster point gives the isometry-invariant system on ℓ 2 . Each fixed placement eventually embeds isometrically, so every modular comparison persists by closedness. An arbitrary finite configuration in a real Hilbert space has an isometric copy in ℓ 2 . Its value is independent of this choice, and any finite compatibility or convexity condition can be checked by embedding the span of all its points together. □

5.3. Separate precision bounds for wire substitutions. We return to the proof of Theorem 5.8. The next two results use no assumption on the dimension of a flat. The contraction proof will compare a demand made of wires with a finite menu of possible supplies. A spectral inequality at every modular point yields an approximate restriction of large powers. For use

<!-- page 17 -->

in a contraction we need a finite decomposition into ordinary terms and both error terms. In the next lemma the accuracies may be chosen separately. The number of bits per unit of width needed to choose a correction term stays bounded independently of both accuracies. For now the width of a block  $X^m$  means its multiplicity  $m$ .

<span id="page-16-0"></span>**Lemma 5.10** (Wire templates). *On a fixed set of at least two points let a demand  $X$  and a finite list of alternatives  $Y_1, \dots, Y_t$  be products of binary wires. Assume that at every modular point  $\varphi(X) \leq \max_j \varphi(Y_j)$ . There is an integer  $M$  depending only on this list, with the following property. Fix  $0 < \delta \leq 1$  and positive integers  $c_L, c_H$ . At every sufficiently large  $m$  there is an entrywise identity  $X^m = Z + G + L$  with the following descriptions.*

1. (1)  $Z$  is an ordinary sum of at most  $2^{\delta m}$  terms. Each is a restriction of a product of at most  $m$  alternatives, possibly with repetition, using tensor restrictions with entries  $0, \pm 1$  and an overall factor  $2^l$ , where  $-(c_L + M)m \leq l < c_H m$ .
2. (2) The entries of  $G$  are integer multiples of  $2^{cHm}$ . It is a sum of at most  $2^{Mm}$  simple tensors with local entries  $0, \pm 1$ , scaled by  $2^l$  with  $c_H m \leq l \leq (c_H + M)m$ .
3. (3) Every entry of  $L$  has absolute value at most  $2^{-cLm}$ . It has a representation of the same kind and length as  $G$  with  $-(c_L + M)m \leq l \leq -c_L m$ .

*Proof.* For the blocking and expansion into words, compare the proof of [32, Theorem 12.1, pp. 59–60]. Here we use the modular comparison. For a large fixed  $b$ , the inequalities  $\varphi(X)^b \leq \sum_j \varphi(Y_j)^b$  give  $X^b \preceq_M \bigoplus_{j=1}^t Y_j^b$  by Lemma 5.3. Write  $m = bu + r$ ,  $0 \leq r < b$ . Apply the comparison at power  $u$  and expand  $X^r$  into its fixed coordinate sum. Each word in the resulting direct sum supplies  $bu \leq m$  alternatives, with repetition permitted. Choose  $b$  large enough that  $t^u 2^u$ , counting the words and the copies of the test at exponent one, has exponential rate strictly below  $\delta$  per  $m$ . Request enough precision for rates  $c_H + 1, c_L + 1$  per  $m$ , including the bounded remainder.

Next expand each local dyadic map into signed binary digits. At each binary place collect the digits of all entries into one matrix. Thus a term chooses one binary place for each map. The height is  $O(m)$ , and the arity is fixed, so this adds only a polynomial factor to the term count. Each term is now  $2^l$  times an integral tensor with entries of absolute value at most  $2^{M_0m}$  before scaling. This bound counts the assignments to the supplied binary wires, and  $M_0$  depends only on the finite list. Let  $D_X$  count the entries of  $X$  and fix an integer  $M > \max(M_0+3, \log_2 D_X + 2)$ . Add terms at  $l \geq c_H m$  to  $G$ , since they are divisible by  $2^{c_H m}$ . Add terms at  $l < -(c_L + M)m$  to  $L$ . Including the initial low error gives

$$|L_i| \leq 2^{-(c_L+1)m} + 2^{(\delta+M_0-c_L-M)m} \leq 2^{-c_L m}.$$
The remaining sum Z has the first description.

Counting discarded digit planes would retain a dependence on the heights of the maps. Instead we expand the two errors at the output, using  $X^m - Z = G + L$ . Since  $G$  is integral and  $X^m - Z$  has denominator at most  $2^{(c_L + M)m}$ , this denominator bound also holds for  $L$ . The term count gives  $|Z_i| \leq 2^{(c_H + M_0 + \delta)m}$ , so  $|G_i| \leq 2^{(c_H + M)m}$ . Expand each error coordinate by coordinate in signed binary digits. There are at most  $Mm + 1$  digits per entry, so each expansion uses at most  $D_X^m(Mm + 1) \leq 2^{Mm}$  simple tensors for large  $m$ . Thus the requested accuracies can affect how large  $m$  must be, but the same  $M$  works for all of them.  $\square$ 

<span id="page-16-1"></span>When several substitutions occur in one contraction, we bound the discarded terms by the total width at which each type of correction occurs. The low-error estimate first groups the other factors into Z + G. This keeps its absolute bound independent of the possible size of G. Corollary 5.11 (Products of templates). Take finitely many demands as above, with common parameters. For a product of their templates with positive integer widths summing to at most

<!-- page 18 -->

*Proof.* First sum terms with excessive low width, keeping  $Z + G = X^m - L$  together at all other factors. Each such entry is bounded by two, and there are at most  $2^B$  choices of low factors. Next expand the retained terms. Excessive high width contributes divisibility at least  $\alpha c_H B$ , and all other factors together lose at most  $(c_L + M)B$  binary places to denominators. This gives both bounds.  $\square$ 

## 6. A lower bound for shared indices at high precision

<span id="page-17-0"></span>Fix a dimension  $k \geq 1$  in which we have a modular flat. We will prove the error bound in this dimension, then use it on products of wires to construct a flat in the next dimension. Through out this argument the modular comparison concerns rational tensors. To estimate the spectral values of the approximant we work over  $F = \mathbf{R}$  or  $\mathbf{C}$ . Write  $\mathcal{P}_k$  for the pointwise supremum of the ordinary values over  $F$  on the whole Euclidean  $k$ -flat. In particular each wire carrying one bit has value equal to its length. Such ordinary systems exist. Indeed the modular flat gives ordinary rational points by restriction. On a finite set of points, Proposition 3.1 extends the point to  $F$ , preserving all rational evaluations. For any finite list of compatibility conditions extend on the union of the points and restrict. The conditions are closed, so compactness of the product of ordinary spectra gives the simultaneous extension.

We first consider errors with arbitrarily many bits of accuracy per label bit. We shall obtain this accuracy later at the boundary of a large box assembled from tensors with fixed errors. An upper bound on  $\mathcal{P}_k(A)$  bounds the value of  $A$  in every ordinary system on the whole flat. In order to apply Proposition 3.1 to the approximating tensor, we must test every ordinary spectral point  $f$  on the terminals. The distances defined by  $f$  may be quite different from the Euclidean distances. To measure the resulting distortion, for a fixed finite  $S \subset \mathbf{R}^k$  of at least two points put

$$t_f = \max_{P \subseteq S,\ |P| \geq 2} \frac{\log_2 f(D_P(2))}{\Delta(P)}.$$

The term  $P = S$  is  $1/\Delta(S) > 0$ , since  $D_S(2)$  is a direct sum of two units. The pair terms show that mapping each terminal to its point in the spectral space of  $\log_2 f$  is  $t_f$ -Lipschitz. In the value of the geometric functional on a product of shared labels on a Euclidean flat, each bit contributes  $\Delta(P)$  if it is shared on  $P$ . We call  $c$  a *spectral bound on the terminals* for  $A$  if  $\log_2 f(A) \leq t_f c$  at every such  $f$ . Products add bounds, tensor restrictions preserve them, and adding  $L$  tensors with legs on  $P$  increases the largest bound by at most  $\Delta(P) \log_2 L$ . Indeed a selector of size  $L$  on  $P$  has log value at most  $t_f \Delta(P) \log_2 L$ . The maps at the output points then identify the summands' blocks.

<span id="page-17-1"></span>**Theorem 6.1** (Lower bound at high precision). *Suppose a modular  $k$ -flat exists and  $Y_m$  is a product of shared labels on the fixed terminals  $S$  with  $O(m)$  bits in total and value  $w_m$ . Let  $A_m$  over  $F$  have spectral bound  $c_m \geq 0$  on the terminals. If  $\|Y_m - A_m\|_\infty = 2^{-\omega(m)}$ , then  $c_m \geq w_m - o(m)$ .*

For the second estimate, fix an even integer  $D \geq 2$  and suppose

$$c_m + \Delta(S) \log_2(2 + h_m) \geq w_m - o(m).$$

 $Y_m = A_m + P_m + N_m$ ,  $P_m \in D^{[\lambda_m^m]} \mathbb{Z}$  entrywise,  $\|N_m\|_\infty \leq D^{-\lambda_m^m}$ ,  $\lambda_m \rightarrow \infty$ , where  $D^{h_m} N_m$  is integral for a nonnegative integer  $h_m$ . Then  $c_m$  satisfies

<!-- page 19 -->

In particular, the first lower bound still holds when log2 (2+hm) = o(m). There is no magnitude bound on the entries of Pm.

The notation  $2^{-\omega(m)}$  allows every bound  $2^{-cm}$  with  $c > 0$  fixed and  $m$  sufficiently large. The conclusions hold also on subsequences. To see why a denominator term appears, put  $J = 2^m$ ,  $L = D^{m^2}$  and approximate the identity of order  $J$  by  $A_{ij} = L^{i-j}$ . This rank-one matrix agrees on the diagonal, has entries divisible by  $L$  below it and of magnitude at most  $1/L$  above it. Its small error needs  $h_m = m^2(J - 1)$ , so the logarithmic term alone gives the full leading term of the lower bound.

*Proof.* To construct fixed tensors for the comparison, suppose the lower bound in Theorem 6.1 fails by a linear amount. Put  $\ell_m = 0$  in the absolute-error case and  $\ell_m = \log_2(2 + h_m)/m$  in the lattice case. Suppose  $c_m + m\ell_m\Delta(S) \leq w_m - \varepsilon m$  along an unbounded sequence. Combine the labels on each subset into a single product alphabet and discard singleton factors by pinning one coordinate. The bit counts per  $m$  and the numbers  $\ell_m$  are bounded, since  $w_m = O(m)$  and  $\Delta(S) > 0$ . Pass to a subsequence on which they tend respectively to  $\rho_P$  on each subset and to  $\ell$ . Thus  $w_m/m \rightarrow y = \sum_P \rho_P\Delta(P)$ . Choose  $s > \limsup c_m/m$  and  $\xi > 0$  with  $s + (\ell + \xi)\Delta(S) < y$ .

We will construct fixed integral tensors  $T, X$ . The powers of  $T$  are obtained by restricting the target labels. The powers of  $X$  must supply the corresponding approximants at every ordinary spectral point, yet have smaller value than those of  $T$  on the given modular flat even after we add the denominator term. We include a summand for every possible maximizer in  $t_f$ . For small fixed  $\zeta > 0$  and a large integer  $h$ , let the target  $T$  have  $\lfloor h(\rho_P - \zeta)_+ \rfloor$  binary labels on each  $P$  of size at least two. The comparison tensor  $X$  is the direct sum over subsets with  $|P| \geq 2$  of  $D_P(2^{\lceil sh/\Delta(P) \rceil})$ . All points in  $S$  participate in the sum, using trivial legs outside each subset. For the divisible-error comparison let  $k_0 = \lceil h(\ell + \xi) \rceil$ . For absolute error alone let  $k_0 = 0$ . In both cases put  $X' = X \otimes D_S(2^{k_0})$ , supplying  $k_0$  additional selector bits on  $S$ . Let  $H_*$  be the modular functional for our placement in the assumed  $k$ -flat. Choosing  $\zeta$  small and then  $h$  large gives

$$H_*(X') \leq sh + O_S(1) + k_0 \Delta(S) < H_*(T).$$
Indeed the direct sum has finitely many summands and rounding increases each summand's value by at most  $\max_P \Delta(P)$ . For any ordinary  $f$ , choose  $P$  realizing  $t_f$ . The  $P$ -summand alone has log value at least  $(sh/\Delta(P)) \log_2 f(D_P(2)) = sht_f$ . Thus  $\log_2 f(X) \geq sht_f$  even though the maximizing subset may depend on  $f$ .

<span id="page-18-0"></span>For  $n = \lfloor m/h \rfloor$ , select coordinates of each target alphabet to obtain  $T^{\otimes n}$ . The subtraction of  $\zeta$  from every positive  $\rho_P$  ensures enough coordinates for all large  $m$ . Restrict the array and both errors by the same maps. For the restricted array  $A$ , the choice of  $s$  gives  $c_m < shn$  for large  $m$ , since  $hn = m - O(h)$ . Thus  $\log_2 f(A) \leq t_f c_m < n \log_2 f(X)$  at every ordinary  $F$ -point. The error conditions are preserved at scale  $n$ . In the lattice case the denominator exponent satisfies  $\limsup \log_2(2 + h_m)/n = h\ell < k_0$ . Lemma 6.2 below gives  $T \preceq_M X'$  in both cases. This contradicts  $H_*(X') < H_*(T)$  and finishes the proof of Theorem 6.1 once we have proved the lemma.  $\square$ 

**Lemma 6.2** (From a subsequence to modular comparison). *Let  $T, X$  be fixed nonzero integral tensors on a common set  $S$  of at least two points and suppose  $X$  has a unit coordinate. Fix  $F = \mathbf{R}$  or  $\mathbf{C}$ . Suppose that along an unbounded sequence of integers  $n$  there are arrays  $A = A_n$  over  $F$  with  $f(A_n) < f(X)^n$  for every ordinary  $F$ -spectral point. Use the dyadic modular preorder of Section 5. If  $\|T^{\otimes n} - A_n\|_\infty = 2^{-\omega(n)}$  along that sequence, then  $T \preceq_M X$ . If  $T^{\otimes n} = A_n + P_n + N_n$  meets the divisible error hypothesis of Theorem 6.1 at scale  $n$ , with fixed even radix and denominator exponent  $h_n$ , then*

<!-- page 20 -->

for any nonnegative integer  $k_0$  with  $\limsup_n n^{-1} \log_2(2 + h_n) \leq k_0$ .

The lemma passes from an unbounded sequence of accurate approximations to a comparison at *every* sufficiently large power. We first fix one accurate block of length  $n$  and then repeat it  $b$  times. A small fraction of inaccurate blocks can be expanded as sums of simple tensors. With both types of error, a coefficient from the divisible part can enlarge the small-error factors. On terms where the coefficient is too large for a norm estimate, we use the integral tensor  $T^n - P = A + N$  to recover divisibility.

*Proof.* In this proof all norms of arrays are maximum entry norms. Fix the allowed selector rate  $\eta > 0$  and the desired accuracy and divisibility exponents. We may leave slack in all three. Fix one sufficiently large  $n$  from the sequence, then take  $b \rightarrow \infty$ . All comparison identities involving  $A$  may now depend on  $n$ . We omit tensor symbols from powers.

*Realizing high powers of one approximant.* For  $A \neq 0$  at this fixed  $n$ , the strict hypothesis of Proposition 3.1 holds for  $A$  and  $X^n$ . It gives exact restrictions of  $A^s$  from direct copies of  $X^{ns}$ , with a copy bound independent of  $s$ . This comparison gives no growth estimate for the maps. Repeating one fixed batch gives exponential control of their entries with a small increase in the number of copies.

Choose a single long batch of this identity so its copy count uses at most  $\eta n/8$  bits per copy of  $A$ . Apply tensor powers of this batch and fixed identities for the bounded remainders. This realizes  $A^s$  by a sum of at most  $C_n 2^{\eta n s/8}$  restrictions with map entries bounded by  $D^{K_n(s+1)}$  for a constant  $K_n$ . Here and in the first case below one may take  $D = 2$ . For  $A = 0$  use the zero map.

Coordinate expansions of an arbitrary tensor in the format of  $T^{nj}$  use at most  $2^{conj}$  simple terms for a fixed  $c_0$ , all available from  $X^{nj}$  by pinning its unit coordinate.

*Small error alone.* Suppress the index  $n$  on  $P_n, N_n$ . First suppose  $T^n = A + N$  with  $\|N\|_{\infty} \leq 2^{-\lambda_n n}$ ,  $\lambda_n \rightarrow \infty$ . In  $(A + N)^b$  retain words with at most  $\delta b$  factors  $N$ , where  $\delta > 0$  is chosen so that their coordinate expansions use at most  $\eta nb/8$  bits. The discarded norm is at most  $2^{O(nb) - \lambda_n n \delta b}$ , because  $\|A\|_{\infty} \leq \|T^n\|_{\infty} + 1$ . Among retained terms the choices of the positions require at most  $b$  further bits. The preceding comparison supplies all  $A$  factors. For sufficiently large  $n$  the total count fits with slack, and the error rate can be made as large as prescribed.

The maps in these terms have magnitude exponential in  $b$  at fixed  $n$ . Since the target is real, take real parts, splitting each product of local complex maps into a bounded number of products of real maps. Rounding each map to sufficiently many  $O_n(b)$  binary fractional bits gives any prescribed additional exponential accuracy. Indeed dimensions, path counts, and map magnitudes all grow at most exponentially in  $b$  and the number of parties is fixed.

*An integral intermediate tensor.* For the divisible-error case put  $Z = T^n - P = A + N$ , which is integral. The exponent  $h_n$  clears denominators of both  $N$  and  $A$ . Fix a required divisibility  $D^{[Mnb]}$  and an absolute error bound  $D^{-Cnb}$ . We will expand into tensor restrictions whose maps have integer digits and whose scalars are powers of  $D$ . The absolute size and power of  $D$  will determine whether an omitted term meets either error bound. As above choose  $\delta$  small enough for coordinate expansion. If a large positive exponent makes the norm estimate useless, we shall write  $N = Z - A$ . Only  $A$  can then introduce denominators. Choose a threshold  $r$  so that fewer than  $r$  copies of  $A$  cannot exhaust the divisibility, while  $r$  or more copies will make progress in the expansion. Put

$$R = \lceil 4 + 4h_n/n + 4/\delta \rceil, \quad r = \lfloor b/R \rfloor.$$

*Digit expansion of a group of  $A$ 's.* When processing a group  $A^s$ , take the real part of the comparison just proved, since  $A$  is real in this case. Round every real map to  $O_n(b)$  radix- $D$ 

<!-- page 21 -->

digits, then expand each map by digit planes. With any prescribed error  $D^{-L_n b}$  this yields at most  $C_n 2^{ms/8} b^{O(1)}$  restrictions, each a tensor with integer map entries bounded by  $D$ , times a scalar  $D^d$ . Its unscaled tensor has norm at most  $D^{cns}$  for  $s \geq 1$ , with  $c$  independent of  $n$ , from the input dimensions and the entries of  $X$ . The exponents satisfy  $-O_n(b) \leq d \leq K'_n(s + 1)$ , and the upper bound is independent of the requested precision  $L_n$ . The case  $s = 0$  uses the scalar one. These bounds also apply to groups smaller than  $r$  in the first step.

*Limiting the number of  $P$  factors.* We first expand  $(P + Z)^b$ , keeping  $Z$  integral until we have used the divisibility of the  $P$ 's. At positions using  $P$ , expand  $P$  into signed integer digit arrays, each of maximum magnitude at most  $D$ , times powers of  $D$  with exponents at least  $\lceil \lambda_n n \rceil$ . If the sum  $d$  of these exponents is at least  $\lceil Mnb \rceil$ , the term is integral and belongs to the allowed lattice. For surviving terms the number  $p$  of  $P$  positions is at most  $Mb/\lambda_n + 1$ , less than  $\delta b/2$  for large  $n, b$ . Pad the list of exponents by zeros to length  $b$ . Its sum is below  $\lceil Mnb \rceil$ , so counting weak compositions gives at most  $\binom{\lceil Mnb \rceil + b}{b}$  lists for each choice of positions, independently of the magnitude of  $P$ .

*Deciding which terms to retain.* On the remaining positions expand  $Z = A + N$  and apply the digit expansion for the restriction on the  $A$  factors. Each resulting term has the form  $D^d U \otimes N^l$ 

up to reordering. Here  $l$  counts the unprocessed  $N$ 's and  $d$  includes all scalar exponents so far. The tensor  $U$  consists of the  $P$  digits and the unscaled integer restrictions for previously processed groups. Its entries are integral of magnitude at most  $D^{c'nb}$ , with  $c'$  independent of  $n$ .

1. (1) If  $p + l \leq \delta b$ , retain the branch and supply the  $P$  digits and remaining  $N$  factors by coordinate expansions.
2. (2) If  $p + l > \delta b$  and  $d \leq (M + 2)nb$ , discard the branch as an absolute error. Its norm is at most  $D^{(M + 2 + c')nb - \lambda_n n\delta b/2}$ .
3. (3) In the remaining case  $l > \delta b/2$  and  $d > (M + 2)nb$ . Expand  $N^l = (Z - A)^l$ . Words with fewer than  $r$  factors  $A$  have denominator dividing  $D^{h_n(r-1)}$ , since  $Z$  is integral. Since  $h_n(r-1) < nb/4$  when  $h_n > 0$ , they belong, after multiplication by  $D^d U$ , to the required lattice. If  $h_n = 0$  this is immediate. In each remaining word expand its  $Z$  factors as  $A + N$  again and process the entire new group of  $A$  factors.

Whenever the third case is used, the next group contains at least r previously unprocessed positions. Hence there are at most R + 1 generations of expansion.

*The term  $\log_2(2+h_n)$  in the description length per block.* Count the branches before including their coordinate expansions. Specifying the initial  $P$  positions and their digit exponents takes  $O_M(b \log(2+n))$  bits.

Counting a new subset at each return might require on the order of  $Rb$  bits. Instead we record the first time each position is processed. Each other position is either left as  $N$ , or first processed as  $A$  in one of  $R + 1$  generations. In the latter case record whether it passed through  $Z$  in that generation. These data describe all expansion choices, since any position remaining  $N$  at a later generation followed the unique route through  $Z$  in the previous return. For a partial history, also record the stopping generation and one bit per unfinished position if it has just been split using  $N = Z - A$ . Before that extra bit there are at most  $1 + 2(R + 1)$  codes per position. Including the bit and termination gives a description length in bits of at most

$$b \log_2(2R + 3) + b + O_n(\log b) \leq b \log_2(2 + h_n) + O_\delta(b) + O_n(\log b).$$

Finally, the selector counts for the group comparisons contribute at most  $\eta nb/8 + O_n(\log b)$  bits, because each position is processed at most once. For large  $n$  and then large  $b$  the number of histories, including partial ones, is less than  $2^{(k_0 + \eta/2)nb}$ . The  $nb$  copies of  $D_S(2^{k_0})$  supply  $k_0 nb$ 

<!-- page 22 -->

bits of shared selectors, which together with the permitted selectors suffice to encode these histories and the coordinate expansions.

*Choosing the accuracy and returning to the dyadic comparison.* Summing the discarded absolute errors still meets the target  $D^{-Cnb}$  with slack upon increasing  $n$ . The roundoff errors at group comparisons are bounded separately at their point of introduction. At that moment  $U$  has norm at most  $D^{c'nb}$ , the unprocessed factors outside the group are copies of  $N$ , and  $d \leq Mnb + K'_n(b + R + 1) + 1$ . This last inequality sums the positive increments over disjoint groups. Crucially,  $K'_n$  bounds the positive exponents before we choose the number of fractional digits.

Choose the precision  $L_n$  above to absorb these bounds, the number of histories, and the target accuracy. The scalar powers on retained terms have exponents  $O_n(b)$  in absolute value, and their coordinate expansions have radix height  $O_n(b)$  at fixed  $n$ . Encode an ordinary sum as a restriction of a full direct sum, placing each scalar in the map at one point.

Because  $D$  is even,  $D^{[Mnb]}$  is divisible by  $2^{[Mnb]}$ . Rounding only the final maps to dyadics of height  $O_n(b)$  incurs arbitrarily small additional absolute error at any prescribed exponential rate, just as in the first case. This leaves the integral lattice terms intact.

*Powers between multiples of  $n$ .* To obtain all sufficiently large powers, write their exponent as  $nb + j$ ,  $0 \leq j < n$ . Realize  $T^j$  exactly from a bounded number of copies of  $X^j$  by integral coordinate expansions. Tensoring it on preserves divisibility and increases the absolute error by at most a factor depending on the fixed block length  $n$ . The slack gives the desired modular comparison.  $\square$ 

## 7. Recovering a lower bound from boundary data

<span id="page-21-0"></span>To prove the finite-error estimate, we will repeat the target in a lattice box and contract the interior. The resulting boundary tensor need not be a product of shared labels. In each direction, some boundary indices determine all others on the support. We call those indices incoming. For a given direction, project each incoming point onto that direction and multiply the projected coordinate by the number of incoming bits at that point. Integrating the sum of these weighted coordinates over directions gives the boundary flux. We use it to test a proposed upper bound for the spectral values of an approximation.

A *uniform bound*  $M$  on a tensor means that its value at every nonexpansive (distance-nonincreasing) image of its points in a complete ordinary spectral space over  $F$  is at most  $M$ . By rescaling, a  $\lambda$ -Lipschitz image gives a spectral value of at most  $\lambda M$  for  $\lambda > 0$ . For a spectral point  $f$  on the terminals, even after adjoining more points, the terminal map into its spectral metric is  $t_f$ -Lipschitz. Extend that space by Proposition 3.3 and take  $\lambda = t_f$ : the uniform bound gives  $\log_2 f(B) \leq t_f M$  for the tensor  $B$  being tested. For a network on Euclidean points the sum of the bounds on its factors is a uniform bound on its contraction. To test the output, extend a nonexpansive map of its points first into a complete geodesic spectral extension and then to all interior points. The latter extension can be chosen nonexpansive, and every contraction now takes place at a single point. This uses the CAT(0) property of Theorem 3.4 and the generalized Kirszbraun extension theorem of Lang and Schroeder [24], in the form of Alexander, Kapovitch and Petrunin [1, Theorem 5.4].

On the unit sphere of  $\mathbf{R}^k$  use rotation-invariant measure  $\sigma$  normalized by

$$\int_{\mathbb{R}^k \cap P} \max_{v \in P} v \cdot g \, d\sigma(g) = \Delta(P) \quad (P \subset \mathbb{R}^k \text{ finite and nonempty}).$$

Equation (4.3) gives this normalization by Gaussian polar coordinates. For a tensor B in fixed local bases, its support is the set of index tuples on which its coefficient is nonzero.

<!-- page 23 -->

<span id="page-22-0"></span>**Lemma 7.1** (Boundary flux). *Suppose a modular  $k$ -flat exists. Fix a nonempty finite terminal set  $S_0$  in  $\mathbf{R}^k$  and finitely many hyperplanes through the origin. Their complement consists of open chambers. Place legs at points  $x_j \in S_0$ . For a unit direction  $g$  outside these hyperplanes let  $I_g$  be a set of legs constant on each chamber. At scale  $N \rightarrow \infty$  let the leg dimensions be arbitrary positive integers  $d_j$ , and put  $r_j = \log_2 d_j$ . Assume  $\sum_j r_j = O(N)$ . Let  $B$  be a nonzero tensor of entries  $0, \pm 1$  whose support projects bijectively onto the full set of input words on  $I_g$  for every such  $g$ . Let  $B'$  have uniform bound  $M \geq 0$  and approximate  $B$  with either error condition of Theorem 6.1 at scale  $N$ , requiring  $\log_2(2 + h_N) = o(N)$  in the divisible case. Then*

$$M \geq F_B - o(N), \quad F_B = \int \sum_{i \in I_g} r_j x_j \cdot g \, d\sigma(g).$$
For a label shared on a set  $P$ , take its maximizing point in direction  $g$  as the sole incoming leg. Every value there determines the entire support point, and the flux is precisely  $\Delta(P)$  times the number of bits. The same choice gives the sum of the individual widths for independent labels. The point of the more general formulation is that a boundary tensor can have many different sets of determining indices without itself factoring into shared labels.

**7.1. Moving indices and copying labels.** We will move the boundary indices and copy the labels they determine to obtain a large diagonal. The ideal tensor has readable labels, but its approximant may have entries where the readings disagree. We need operations that act integrally even on those entries. We adapt the convexity and copying constructions of [32, Lemma 3.2 and Propositions 3.3 and 5.2]. These operations return auxiliary diagonals. Use a fixed finite set of terminals containing all endpoints and intermediate positions, with the spectral bounds of Section 6. Suppose a preparation with bound  $c$  produces the desired tensor together with an independent diagonal of value  $w$ . We call the diagonal a *catalyst* and  $c - w$  the *adjusted bound* for the preparation. We subtract this value only when the same diagonal occurs in the target, so that its contributions cancel in the comparison. For a fixed number of legs with  $O(N)$  total bits, the following estimates hold for each fixed  $\epsilon > 0$  with additive error  $\epsilon N$  and returned diagonals of  $O_\epsilon(N)$  bits.

**Interpolating the endpoints.** Suppose each marked index  $i$  may be placed at  $a_i$  or  $b_i$ , and let  $\mu$  be any law on these joint choices, with marginal  $\Pr(b_i) = t_i$ . If the tensor has preparations with bounds  $c(e)$  at the joint placements  $e$  in the support of  $\mu$ , it has one with adjusted bound at most  $\sum_e \mu(e)c(e) + \epsilon N$  at the positions  $(1 - t_i)a_i + t_i b_i$ . We implement this movement with exterior multiplication and contraction. Their signed basis maps are integral, so the construction will also preserve divisibility of an input error.

We use binary blocks so that the construction is finite at each fixed accuracy. For an integer  $h$  to be chosen, split each moving index into  $h$ -bit blocks, using a basis injection and padding the last block by zero. Rounding nonintegral bit counts adds only  $O(h)$  bits per leg. Fix one block and write  $a, b$  for its endpoints,  $t$  for its marginal and  $p = 2^h$ . Omit constant moves and express the bounds in units  $\|b - a\|$ . Decompose the identity on the block into a sum in which each term is indexed by an interval  $[l, r]$ . Such a term permits the block to stay at either endpoint with adjusted bound zero. For a move from  $b$  to  $a$  the adjusted bound is at most  $r$ , and from  $a$  to  $b$  it is at most  $-l$ , up to  $O(1)$  per split. The bounds can be negative because we subtract the value of the geometric functional on the prescribed auxiliary output. That output need only be an independent diagonal after summing the branches. The identity starts with  $[-h, h]$ . At a split value  $c$  choose an exterior degree  $1 \leq d < p$  such that  $R_j = \binom{p}{j}$  satisfies  $\log(R_{d\pm 1}/R_d) \leq \pm c + O(1)$ . For  $0 \leq c \leq h$  take  $d = \lceil p/(1 + 2^c) \rceil$ . Then  $(p - d)/(d + 1) \leq 2^c$  and  $d/(p - d + 1) \leq 2^{1-c}$ , using  $d \leq 2(d - 1)$  for  $d \geq 2$  and  $2^c \leq p$  for  $d = 1$ . For negative  $c$  take the complementary degree for  $-c$ . On a fresh copy of  $\wedge^d F^p$  over the working field  $F$  use the

<!-- page 24 -->

signed basis matrices for exterior multiplication  $L_i$  and contraction  $D_j$ . Here  $L_i$  wedges with the  $i$ th basis vector and  $D_j$  contracts against the  $j$ th dual vector. They satisfy

$$D_j L_i + L_i D_j = \mathbf{1}_{i=j} I.$$

The intermediate degrees in the two products are  $d + 1$  and  $d - 1$ , respectively. The two terms transfer the old symbol  $j$  to the new symbol  $i$  and in sum return an independent  $R_d$ -dimensional wire between  $a$  and  $b$ . Either term keeps all previous bounds by performing both operations at the desired output point and supplying that wire. The first term also allows  $b$  to  $a$  with adjusted bound  $\log(R_{d+1}/R_d)$ , by creating at  $a$  and contracting at  $b$ . The second allows the reverse move with adjusted bound  $\log(R_{d-1}/R_d)$ . The two new intervals are  $[l, c]$  and  $[c, r]$ .

After  $s$  bisections the final interval is short enough to estimate the expected change in the bound. Split once more at  $c = r$  and put the output at  $(1 - t)a + tb$ . In the first term bring the parent output to  $b$ , use dimension  $R_d$  on the first part of the segment and  $R_{d+1}$  on the second. In the other term bring it to  $a$  and use dimensions  $R_{d-1}$  and  $R_d$ , respectively. Subtracting the value of the geometric functional on the full  $R_d$  wire leaves  $(1 - t) \log(R_{d+1}/R_d)$  and  $t \log(R_{d-1}/R_d)$ , respectively, not counting the move of the parent output to the chosen endpoint. Up to  $O(s)$ , starting at  $a$  the two adjusted bounds are at most  $-l + (1 - t)r$  and  $-tr$ , respectively. Starting at  $b$  both are at most  $(1 - t)r$ . Reserve wires for every node of the splitting tree and pass unused wires to the output. All branches now have the same auxiliary legs. The identity for  $D_j L_i + L_i D_j$  makes the diagonals on those legs independent of the original indices after summing over branches.

For each product branch choose joint endpoints minimizing the bound. The minimum is at most the  $\mu$ -average. The contribution from a start at  $a$  is at most  $-tr + (r - l)$  and from a start at  $b$  at most  $(1 - t)r$ , apart from the  $O(s)$  errors. The weights  $1 - t, t$  therefore cancel the contributions proportional to  $r$ . Since  $r - l = 2^{1-s}h$ , the total excess, including the term for summing over at most  $2^{(s+1)O(N/h+1)}$  branches, is  $O((N/h + 1)(2^{-s}h + s))$ . Choose  $s$ , then  $h$  sufficiently large. On the ideal tensor either endpoint implementation gives the same summand. Thus the endpoint preparations may have different errors. Each branch map has  $\ell^\infty$  operator norm  $2^{O_{s,h}(N)}$ , since it is a product of fixed finite block maps. Summing the branches therefore preserves accuracy of order  $2^{-\omega(N)}$  when the input has that accuracy. This also accounts for all returned wire bits.

**Copying on consistent inputs.** For the second operation assume that the ideal tensor has an  $r$ -bit label readable at every point of a nonempty set  $A$ . At each nonzero entry, this means that a point's own index determines the label. Extend each reading by zero to basis indices absent from the support. One may copy it to  $y$  with an increase in the adjusted bound of at most  $(\Delta(A \cup \{y\}) - \Delta(A))r + \epsilon N$ . A wire suffices if  $|A| = 1$ , and a local copy suffices if  $y \in A$ . Otherwise write  $|A| = s$ , use padded  $h$ -bit blocks of the label, and number the points of  $A$ . The output should copy the block value  $i$  at  $y$  and return equal auxiliary values at all points of  $A$ . Introduce fresh indices  $g$  at  $y$  and  $v_1, \dots, v_s$  at  $A$ , all ranging over  $0, \dots, 2^h - 1$ , and first impose

$$g = i + \sum_{j=2}^s v_j - (s - 1)v_1.$$
For a sum  $t$  of local integer quantities with  $|t| \leq B$ , its zero indicator is a sum of  $2B + 1$  products of local functions. Indeed it equals  $\sum_{\nu} a_{\nu} r_{\nu}^t$  using  $2B + 1$  distinct positive numbers  $r_{\nu}$  and Vandermonde interpolation. Thus this test uses a diagonal of dimension  $O_s(2^h)$  on  $A \cup \{y\}$ 

<!-- page 25 -->

and works over the reals as well. Impose two more equations, each summed over all blocks, with summands

$$g^2 - i^2 - 2i\left(\sum_{j=2}^s v_j - (s-1)v_1\right), \quad \sum_{j=2}^s v_j^2 - (s-1)v_1^2.$$

They are sums of local quantities, using the local copy of  $i$  at each point. For example, take a lone  $i$  or  $i^2$  from point 1 and each product  $iv_j$  from point  $j$ . This specifies the operation even when the readings disagree. The two zero tests use  $O_{h,s}(\log(N+2))$  bits. On a consistent input the first summand equals  $(g-i)^2$ , forcing  $g = i$  in every block. The second then equals  $\sum_{j=2}^s (v_j - v_1)^2$ , forcing all fresh  $v_j$  to agree while leaving their common value free. Thus each block returns an independent  $h$ -bit diagonal on  $A$ . We use  $h + O_s(1)$  bits per block on  $A \cup \{y\}$  and recover  $h$  bits on  $A$ . Taking  $h$  a sufficiently large constant gives the asserted adjusted bound. On an inconsistent input each point uses the label read from its own basis index. After summing the interpolation terms the whole map still has entries in  $\{0, 1\}$  and only  $2^{O_{h,s}(N)}$  output possibilities. The resulting integer matrix preserves divisibility and amplifies the absolute error by at most  $2^{O_{h,s}(N)}$ .

## 7.2. Decoding at distant points.

*Proof of Lemma 7.1. Choosing remote points for decoding.* If  $S_0$  is a singleton, symmetry and the constant incoming capacity give  $F_B = 0$ . Otherwise group together any legs at the same point that belong to  $I_g$  in the same chambers. The number of groups is bounded in terms of the fixed points and arrangement, and the flux and injectivity conditions are unchanged. We may insert trivial groups to keep the number of legs fixed. Write  $a = \log_2 |\text{supp } B|$ . By bijectivity  $\sum_{j \in I_g} r_j = a$  in every chamber. To apply Theorem 6.1, we want a common label for the support point. Each chamber can decode that label using only its incoming legs. We assign it a new point, called its pole. Refine the directional chambers by the coordinate hyperplanes and choose the poles so that each chamber has its own unique maximizing pole  $v$ , with  $v \cdot g > \max_j \|x_j\|$  throughout that chamber. Specifically, sum a normal of every hyperplane of the fixed arrangement, giving it the sign of that chamber. For  $g$  in the chamber the resulting vector has projection equal to the sum of absolute projections, strictly larger than that of any other pole. With unit coordinate normals the sum is at least  $\sum_i |g_i| \geq 1$ . One common dilation of all poles therefore suffices. Write  $P$  for their set and  $I(v) = I_g$  in that chamber.

*Comparing two placements of the replicated tensor.* For large fixed  $H$ , duplicate each leg  $j$  of  $B$  once per pole and place the copies at  $Hv + x_j$ . Thus each symbol of a support point occurs once per pole, but the coefficient of that point occurs just once. At this midpoint placement we can average the bounds for two preparations. At  $2Hv$  one exact diagonal of dimension  $2^a = |\text{supp } B|$  supplies the support point to every pole, which locally produces all its legs. One pole inserts its coefficient in  $B$ . The diagonal has value  $2H\Delta(P)a$ . At  $2x_j$  the approximate boundary preparation has bound at most  $2M$  after dilation, and local duplication of the basis labels preserves this bound. The midpoint construction gives the replicated tensor with adjusted bound at most  $H\Delta(P)a + M + \epsilon N$ .

*Sending only the determining indices.* The midpoint placement has put one copy near each pole. Leg  $j$  is now readable on  $A_j = HP + x_j$ . Copy it to the outer poles  $C_j = \{(H + 1)v : v \in P, j \in I(v)\}$  by the readable-label construction. After each copy we can enlarge the set of readers, so the width increments telescope. The total increase in the adjusted bound, up to an arbitrarily small multiple of  $N$ , is

$$\sum r_j(\Delta(A_j \cup C_j) - \Delta(A_j)) = \Delta(P)a - F_B + o_{H \rightarrow \infty}(1)N.$$

<!-- page 26 -->

For generic  $g$  with maximizing pole  $v$ , the difference of the two support functions stabilizes as  $H \rightarrow \infty$  at  $\mathbf{1}_{j \in I(v)}(v - x_j) \cdot g$ . It is uniformly bounded and  $\sum_{j \in I_g} r_j = a$ , so integration gives the identity.

*Recovering a large diagonal.* The copied incoming legs at each outer pole determine the support point by injectivity. Decode that point at every pole, reject invalid inputs and multiply by the sign of the decoded coefficient at one pole to cancel that coefficient's sign. Sum over all other original legs using all-ones functionals. This produces a diagonal of dimension  $2^a$  on  $(H+1)P$  together with all returned catalysts. Decoding and erasure increase the absolute error by at most  $2^{O(N)}$ . The value of the geometric functional on this outer diagonal is  $(H+1)\Delta(P)a$ . Subtracting the adjusted bound for the preparation from this gives at least

$$F_B - M - o_{H \rightarrow \infty}(1)N - O(\epsilon N).$$

In the second endpoint preparation the bound  $2M$  is valid at every  $f$  after dividing by  $t_f$ , since the map from  $x_j$  to the image of  $2x_j$  is  $2t_f$ -Lipschitz. All other bounds use only the fixed terminals of the construction. The choices minimizing the numerical bounds are independent of  $f$ .

To check divisibility, compare each implementation on the approximate input with the same implementation on  $B$ . Each branch uses the approximant at most once. Exterior multiplication and contraction have integer matrices, and the complete Vandermonde tests act by zero-one indicators. Duplication, erasure and the final signed decoding (sending unrecognized words to zero) likewise have integer matrices. The convex weights choose implementations and never enter their coefficients. Hence the final discrepancy is an integer linear map of the original discrepancy, of  $\ell^\infty$  operator norm at most  $2^{O(N)}$  including the sum over branches. Here the placements and block parameters are already fixed. The map preserves divisibility of the lattice term and the denominator bound of the small term, whose norm is still  $D^{-\omega(N)}$ . If  $M < F_B - \delta N$  along a subsequence, choose  $H$  sufficiently large and then  $\epsilon$  sufficiently small. The bound for the approximation then falls short of the combined value of the geometric functional on the output diagonal and the returned diagonals by  $\Omega(N)$ . They have  $O(N)$  bits in total, contradicting Theorem 6.1 in either case.  $\square$ 

## 8. The two-error bound for products of shared indices

<span id="page-25-0"></span>The boundary estimate requires precision growing faster than the number of boundary bits. We start with a single decomposition at fixed precision and repeat it in a lattice box. In the expansion, terms with many error factors gain precision in proportion to the volume of the box, whereas only a surface layer contributes boundary bits. A product containing both errors need not be small. We first sum over the divisible terms wherever we need a norm estimate. Only after removing the terms with too many small errors do we expand the remaining factors to test divisibility.

Let  $S$  be a nonempty finite subset of  $\mathbb{R}^k$ . Take a list  $P_1, \dots, P_h$  of subsets of  $S$ , allowing repetitions. For now let  $|P_\nu| \geq 2$  and let each alphabet size  $q_\nu$  be an integer at least two. Write

$$Y = \bigotimes_{\nu=1}^h \sum_{i=1}^{q_\nu} \bigotimes_{x \in P_\nu} e_i^{(\nu,x)}, \qquad w(Y) = \sum_\nu \Delta(P_\nu) \log_2 q_\nu.$$

Factors at the same point are grouped, and  $S$  can be taken to be the union of the  $P_\nu$ .

Use Shannon entropy in bits  $\mathsf{h}(p) = -\sum_i p_i \log_2 p_i$  with  $0 \log_2 0 = 0$ . The coefficient of each error in the next inequality measures the fraction of copies that may have to be corrected. The entropy term bounds the logarithm of the number of ways to place the corrections, normalized by the number of copies.

<!-- page 27 -->

<span id="page-26-0"></span>**Theorem 8.1** (Modular approximation of shared labels). *Assume a modular spectral  $k$ -flat exists. Let  $Y$  be a product of shared labels on  $S$  as at the start of Section 8. We allow singleton supports and alphabets of size one, requiring every support to be nonempty. Fix an even integer  $D \geq 2$ . Suppose  $Y = Z + L + G$ , with  $Z$  having entries in  $D^{-B}\mathbb{Z}$  and  $G$  in  $D^Q\mathbb{Z}$ , for integers  $B \geq 0$  and  $Q \geq 1$ . Write  $w = w(Y)$  and*

$$\epsilon = \frac{\|L\|_F}{\|Y\|_F}, \quad \alpha = \log_2(1 + 3\epsilon), \quad \beta = \frac{B}{B + Q}, \quad \theta = 1 - \alpha - \beta.$$

Fix  $F = \mathbb{R}$  or  $\mathbb{C}$  and let  $\mathcal{P}_k$  denote the supremum of the ordinary values over  $F$  on the whole  $k$ -flat. If  $\theta > 0$ , then

$$\theta(w - \mathcal{P}_k(Z)) \leq \alpha K_L + \beta K_G + \Delta(S) \mathbf{h}(\theta, \alpha, \beta), \quad K_A = \max\{0, \mathcal{P}_k(A) - w\}.$$
We set  $K_0 = 0$ . A common geometric upper bound for  $K_L, K_G$  is

$$\chi = \min_{o \in \mathbb{R}^k} \sum_{\nu=1}^n (\log_2 q_{\nu}) \sum_{x \in P_{\nu}} \|x - o\| - w.$$

$$\mu: \in P_\nu$$

In particular  $\mathcal{P}_k(Z) \geq w$  for every integer tensor  $Z$  congruent to  $Y$  modulo two.

With  $G = 0$ , the same bound holds for arbitrary  $Z, L$  over  $F$ , taking  $\beta = 0$  and requiring  $\theta = 1 - \alpha > 0$ .

8.1. Testing flat values using wires. Lemma 7.1 requires bounds at every nonexpansive image of the points, but a violation of the theorem would bound the value of Z only on flats. Auxiliary wires make up this difference. They lose value if a map shortens distances.

<span id="page-26-1"></span>**Lemma 8.2** (Testing an upper bound by wires). *Suppose  $Z \neq 0$  on  $S \subseteq \mathbf{R}^k$  and  $\mathcal{P}_k(Z) \leq b$ . For any  $b' > b$  and  $o \in \mathbf{R}^k$ , there are a finite set  $U \supseteq S \cup \{o\}$  and a product  $W'$  of binary wires on  $U$  such that at the image points of every nonexpansive map of  $U$  into an ordinary spectral space over  $F$ ,*

$$H(Z) + H(W') \leq b' + w(W').$$
*Proof.* Take increasing finite sets with dense union in  $\mathbf{R}^k$ , starting with  $S \cup \{o\}$ . At stage  $j$  place  $j$  copies of a binary wire on every pair of distinct points. In a nonexpansive image, gathering all the indices at the image of  $o$  gives a uniform upper bound on  $H(Z)$ . The value of every auxiliary wire is its image length. If the asserted value bound fails at arbitrarily large  $j$ , each fixed pair in the dense union can lose only  $O(1/j)$  in distance, since there are  $j$  wires on that pair.

Take the pointed ultralimit at the images of  $o$ . It contains the dense union isometrically, and its completion contains the whole flat. Proposition 3.3 preserves values in these two operations. The violating maps have  $H(Z) > b'$  because the value of the auxiliary wires is at most their original total length. The limiting flat has value  $H(Z) \geq b' > b$ , a contradiction.  $\square$ 

Call the auxiliary wires probes. The same argument tests finitely many upper bounds at once. Apply the lemma to each bound after choosing its two comparison levels, then multiply all the resulting probe tensors. In the inequality for one bound, every additional probe contributes at most its Euclidean length. This form applies to a zero tensor by omitting its test.

## 8.2. Proof of the two-error bound.

*Proof of Theorem 8.1. Testing the summands and their sum.* The bound  $K_A \leq \chi$  follows by sending every index to  $o$ . This also shows  $\chi \geq 0$  by applying the same construction to  $Y$ . If  $Z = 0$ , each nonzero entry of  $Y$  differs from  $G$  by at least one, so  $\epsilon \geq 1$ . Hence we may take  $Z \neq 0$ . We first treat supports and alphabets of size at least two. Suppose the bound fails and

<!-- page 28 -->

put  $d = w - \mathcal{P}_k(Z) > 0$ . For any fixed  $\delta > 0$ , Lemma 8.2 applied to the three upper bounds gives common probes  $P$  such that, at every nonexpansive image,

$$H(A) + H(P) \leq w + w(P) + k_A + \delta, \quad (k_Z, k_L, k_G) = (-d, K_L, K_G).$$

Zero summands can be omitted. At a general nonexpansive image, the length of a tree spanning the images of  $S$  could exceed  $\Delta(S)$ . Test the value of the selector itself to avoid this loss. Choose a second probe family  $P_0$  for the binary selector  $J$  shared on  $S$ , so  $H(J) + H(P_0) \leq \Delta(S) + w(P_0) + \delta$ . Enlarge  $Y$  by the wires  $P \otimes P_0^{\otimes 2}$ . The enlarged product has value  $w_* = w + w(P) + 2w(P_0)$ .

Include these new labels in the list $(P_\nu, q_\nu)$ for constructing the box and computing the boundary flux. We call one copy of the enlarged tensor a tile. Each probe raises the required boundary flux by its full Euclidean length. We add the same length to the bound for the approximation, where the probes control the loss from changing distances. The tile expansion uses $Y = Z + L + G$ with the probes unchanged.

*Determination from incoming boundary indices.* The point receiving a label must be allowed to vary with direction. A sum modulo  $q_\nu$  lets us solve for any one symbol. Let  $r$  count the distinct points after adjoining the probes. Use an abstract integer lattice  $\mathbb{Z}^r$  with one basis vector  $e_x$  for each distinct point  $x$  of the enlarged tile, and a linear placement  $\pi(e_x) = x$ . This avoids any integrality requirement on the physical positions. Write  $[R] = \{1, \dots, R\}$ . Put one tile at each  $o \in [R]^r$ , placing its leg, or *port*,  $(\nu, x)$  at  $\pi(o + e_x)$ .

For each label  $\nu$  and each lattice point  $y$  reached by at least one such port, put a tensor at  $\pi(y)$  with one port for every  $x \in P_\nu$ . It enforces the single equation that their symbols sum to zero in  $\mathbb{Z}/q_\nu\mathbb{Z}$ . Connect it to tile  $y - e_x$  if that tile is present. Every remaining check port is an external leg, also at  $\pi(y)$ . Identify the alphabet with residues modulo  $q_\nu$ . The check tensor has coefficient 1 on solutions of the stated equation and 0 elsewhere. Its ports are colocated, so it has value zero. The tile equalities and these checks give a normal graph realization of a code in the terminology of Forney [17]. Each internal symbol occurs in two local constraints and each boundary symbol in one. Where several lattice points occupy the same point, contract the indicated ports separately. Divide all positions by  $R$ .

To identify the determining boundary indices, take a direction  $g$  separating the points of every label. For label  $\nu$ , let  $x_\nu$  maximize  $g \cdot x$  on  $P_\nu$ . Orient the port  $x_\nu$  of each label into its tile and all other ports out of the tile. The parity check takes all but the maximizing port as input and determines that port. The incoming external legs are the unconnected nonmaximizing ports of the checks. The circuit so oriented has no directed cycle. Process tile centers in decreasing order of  $g \cdot \pi(o)$ , and process each check at  $y$  immediately before the level of its maximizing-port tile  $y - e_{x_\nu}$ , including levels outside the box. Indeed, for  $x \neq x_\nu$ ,

$$g \cdot \pi(y - e_x) > g \cdot \pi(y - e_{x_\nu}).$$

Thus every assignment to the incoming external legs extends uniquely.

This remains true if every leg of every tile and check is independently relabeled by a signed permutation. Its underlying permutation relabels the symbols bijectively, and the solution acquires a sign. In particular, after fixing such transformations the ideal boundary tensor has coefficients  $0, \pm 1$ . Its support projects bijectively onto the incoming boundary legs  $I_g$  in every chamber. Figure 1 shows a check for a three-point label.

*Counting the incoming bits.* Use  $t = R^3$  parallel copies with separate legs and write  $N = tR^{r-1}$ . We will record correction counts at each lattice center. The cost in bits is negligible on the boundary scale since  $R^r \log(t + 1)/N = O(R^{-2} \log R)$ . The number of external bits is  $O(N)$ , since for each label all missing neighboring tiles occur in a boundary layer of bounded

<!-- page 29 -->

<span id="page-28-0"></span>

$$\left.\begin{array}{l} y - e_b : u \\ y - e_c : v \end{array}\right\} \longrightarrow \underbrace{z = -u - v}_{\text{check } y} \xrightarrow{z} \underbrace{o = y - e_a}_{\text{copy tile}} \longrightarrow \left\{\begin{array}{l} o + e_b : z \\ o + e_c : z \end{array}\right.$$

**FIGURE 1.** An interior check before relabeling and division by  $R$ , for one label with values modulo  $q$ , shared on  $\{a, b, c\}$ , with  $g \cdot a > g \cdot b > g \cdot c$ . Tiles are ordered by decreasing projection onto  $g$ . The two earlier tiles centered at  $\pi(o) + a - b$  and  $\pi(o) + a - c$  supply the values at  $\pi(o) + a$ . The congruence there determines  $z$  modulo  $q$ . Tile  $o$  copies  $z$  to  $\pi(o) + b$  and  $\pi(o) + c$ .

thickness. If  $M_\nu$  is the number of checks for label  $\nu$  in a single box, then the incoming capacity is

$$A = t \sum_\nu (|P_\nu| - 1)(M_\nu - R^r) \log_2 q_\nu.$$

Indeed every check has  $|P_\nu| - 1$  incoming ports and each present tile supplies exactly that many of them. In particular  $A$  is independent of the chamber, and the logarithm of the support size is exactly  $A$ . Here and in Lemma 7.1, the bit count is the logarithm of the alphabet size. The block constructions used there can pad each grouped tensor factor to a power of two using fewer than one extra bit per group.

*Computing the flux.* Before moving the terminals to a fixed mesh, we compute the flux by starting with all incoming ports of all checks and then removing the interior ones. The sum over all incoming ports of the checks is linear in  $g$ , since the number at each check is independent of  $g$  and the ports are at the same point. Subtract the ports supplied by the included tiles. For each tile and label these are exactly the points  $o + e_x$  with  $x \neq x_\nu$ . All terms linear in  $g$  integrate to zero. More explicitly, the subtraction for a single tile and label adds

$$\frac{\log_2 q_\nu}{R} \left( \max_{x \in P_\nu} x \cdot g - \sum_{x \in P_\nu} x \cdot g - (|P_\nu| - 1) \pi(o) \cdot g \right).$$

The last two terms are linear in  $g$  and integrate to zero. The maximum contributes  $\Delta(P_\nu) \log_2 q_\nu/R$  per tile, with the directional measure normalized as in Lemma 7.1. The unrounded flux is therefore exactly  $Nw_*$ .

*Removing terms with too many small errors.* Take cutoffs  $l > \alpha$ ,  $u > \beta$  with  $l + u < 1$ . There are  $n = tR^r = RN$  tiles. First expand in  $L$  and  $Y - L$ , keeping  $Z + G = Y - L$  together to use its norm bound. Use one fixed generic sweep to find relabelings for which terms with more than  $\ln$  occurrences of  $L$  have small sum. The Frobenius norm is independent of the grouping of boundary legs, so only the ideal support needs to admit every sweep. Draw an independent uniform signed permutation on each leg of each tile and check, independently even at the two ends of an internal edge. Use the same chosen maps on a tile's legs for every summand of its expansion. If  $V$  is any one tile or check viewed as a matrix from its incoming to its outgoing labels, let  $d_{\text{in}}$  be the number of its input words. The transformed matrix satisfies

$$\mathbb{E}\, \widetilde{V}^* \widetilde{V} = \frac{\|V\|_F^2}{d_{\text{in}}} I.$$

Independent input signs kill the off-diagonal entries and independent input permutations act transitively on the joint input basis. For an ideal tile and each check there is exactly one completion per input, so this ratio is one. For  $Y - L$  or  $L$ , including all probes, it is at most  $(1 + \epsilon)^2$  or  $\epsilon^2$ , respectively. Start with the identity on the  $2^A$  possible incoming words. Conditional on the preceding steps of the sweep, the next randomized tensor is independent of their output. Apply the displayed Gram identity to that output, tensoring with the identity on

<!-- page 30 -->

the other open legs. Iterating bounds the root mean square Frobenius norm of a term with j corrections by

$$2^{A/2}(1 + \epsilon)^{tR - j} \epsilon^j.$$

By the triangle inequality in the space of square-integrable arrays (which does not require the terms to be independent), the discarded sum has root mean square norm at most

$$2^{A/2} \sum_{j > ln} \binom{n}{j} \epsilon^j (1 + \epsilon)^{n-j} \leq 2^{A/2} [(1 + 3\epsilon)2^{-l}]^n.$$

Here we inserted  $2^{j-ln}$  and used the binomial theorem. The bracket is strictly less than one since  $l > \alpha$ . Fix signed permutations meeting this bound. Since  $A = O(N)$  and  $n = RN$ , exponential decay in  $n$  dominates the factor  $2^{A/2}$ . The discarded tensor  $E$  has maximum norm  $2^{-\omega(N)}$ . In the case without a grid we have now obtained the required accuracy.

*Removing terms by divisibility.* For the grid case  $D^{Bn}E$  is integral. Indeed  $L = Y - Z - G$  and  $Y - L = Z + G$  both have denominator dividing  $D^B$ . There are  $n$  tiles, and the check tensors and signed permutations are integral. Now expand the remaining  $Z + G$  factors to test divisibility. Each occurrence of  $G$  contributes exponent at least  $Q$ , while each  $Z$  or  $L$  may contribute denominator exponent at most  $B$ . Thus with more than  $un$  copies of  $G$ , each term is divisible by  $D^{[uQ-(1-u)B]n}$ . Since  $u > \beta = B/(B + Q)$ , the exponent is  $\Omega(n)$ . Thus the signed ideal boundary differs from the retained tensor by  $E$  plus a  $D^{\Omega(n)}$ -divisible tensor.

Since  $n = RN$  and  $t = R^3$ , the clearing exponent of  $E$  satisfies  $\log_2(2 + Bn) = O(\log N)$ . Thus both errors meet the hypotheses of Lemma 7.1 at scale  $N$ . It remains to obtain a uniform bound for the retained tensor and to place its legs on a fixed finite set of terminals.

*Choosing the correction positions.* Work first before division by  $R$ . The number of choices throughout the box can be exponential in the volume, so it matters where one forms the sum. We first fix all counts at each center. Then the sum over positions within each center can be performed separately before the checks are contracted. For each lattice center  $o$  record the multiplicities of  $Z, L, G$  among its  $t$  parallel tiles, even when different centers map to the same point. Write  $p = p(o) = (p_Z, p_L, p_G)$  for their fractions. There are  $M \leq 2^{\text{th}(p)}$  ordered terms with these multiplicities. Use the common label  $D_S(M)$  as the selector, with value  $H(J) \log_2 M$  and no integer ceiling on  $\log_2 M$ . The probes factor out because every term in the sum has the same signed permutations on its probe legs. Put  $b = t^{-1} \log_2 M$ . The two copies of  $P_0$  per tile suffice because  $0 \leq b \leq \mathsf{h}(p) < 2$ . In detail, the combined value of the selector and these probes is at most

$$t[b(H(J) + H(P_0)) + (2 - b)H(P_0)] \leq t[2w(P_0) + \mathbf{h}(p)(\Delta(S) + \delta)].$$

All  $2t$  copies of  $P_0$  remain attached to the local sum, giving the selector estimate with slack at most  $2t\delta$ . The  $t$  copies of  $P$  give the individual summand estimates, with slack  $t\delta$ . Signed permutations preserve each value by local invertibility. Now let  $p = R^{-r} \sum_o p(o)$  denote the fractions over the entire box. Summing over centers and using concavity of entropy gives a spectral bound per tile before rescaling of

$$w_* - p_Zd + p_LK_L + p_GK_G + \Delta(S)h(p) + 3\delta$$

for the global fractions  $p$ . They satisfy  $p_L \leq l$ ,  $p_G \leq u$ .

*Using the largest allowed fractions.* It remains to compare the decrease  $d$  per occurrence of  $Z$  with the terms for both corrections and the choice of their positions. The ratio  $[p_L K_L + p_G K_G + \Delta(S) \mathbf{h}(p)]/p_Z$  is nondecreasing in each correction fraction. For example, at fixed  $p_G$  the derivative of  $\mathbf{h}(p)/p_Z$  with respect to  $p_L$ , multiplied by  $p_Z^2$ , is  $-(1 - p_G) \log_2 p_L - p_G \log_2 p_G \geq 0$ . Interchanging the fractions and taking continuous limits gives the other derivative and the boundary cases. Each excess term has a nonnegative coefficient and is nondecreasing after

<!-- page 31 -->

division by  $p_Z$ . Choose  $l, u$  sufficiently close to  $\alpha, \beta$ , so that even at  $(p_L, p_G) = (l, u)$  the ratio is strictly below  $d$ . Then take  $\delta$  sufficiently small. Since  $p_Z \geq 1 - l - u > 0$ , strict violation gives a bound per tile below  $w_*$  by a fixed amount for all retained count vectors. We fix the cutoffs and probes before increasing the side  $R$ . Thus after division by  $R$ , each such tensor has uniform bound  $N(w_* - \eta)$  for some fixed  $0 < \eta < w_*$ .

*Comparing on fixed terminals.* Lemma 7.1 requires a fixed finite terminal set as  $R$  grows. All boundary positions lie in a fixed bounded region. Move them to a sufficiently fine fixed mesh with weighted wire length at most  $\eta N/4$ , changing the flux by at most  $\eta N/4$  as well. Both claims follow from the  $O(N)$  bit count and finiteness of  $\sigma$ . Transport preserves the coordinates, both error bounds and the determining property: the incoming sets are still indexed by the same chambers of the original directions. At any nonexpansive image a spanning tree of this mesh bounds the value of a selector per bit. Thus summing over the at most  $(t + 1)^{3R^r}$  count vectors adds  $O(R^r \log(t + 1)) = o(N)$  since  $t = R^3$ . The resulting uniform bound falls short of the flux by  $\Omega(N)$ , contradicting Lemma 7.1.

*Singleton supports.* Delete alphabets of size one. Pin the singleton labels jointly by choosing one coordinate of each. All slices of the target have the same Frobenius norm and the same value  $w$ . Averaging the squared relative errors gives a slice with relative error at most  $\epsilon$ . Pinning preserves both grids and cannot increase any of the three suprema for  $Z, L, G$ . The selected slice of  $Z$  is nonzero by the argument at the start of the proof. If no shared label remains,  $w = 0$  and the left side is nonpositive. Otherwise apply the inequality to the slice. Its point width is at most  $\Delta(S)$ . After dividing by  $\theta$ , the upper bound on the difference is nondecreasing in  $\alpha$  by the ratio calculation above, and in each of  $K_L, K_G$ . Hence the original quantities give a valid upper bound. For congruence take  $B = 0, Q = 1, L = 0, D = 2$ .  $\square$ 

**8.3. Correlation and simultaneous tests.** We can replace closeness in norm by a lower bound on the relative length of the projection onto the target line. This relative length is the absolute cosine of the angle. Averaging on tensor powers gives the sharp coefficient below. For now each label is shared by at least two points and has at least two possible values.

<span id="page-30-0"></span>**Theorem 8.3** (Correlation with shared labels). *Assume a modular spectral  $k$ -flat exists. Fix the scalar field  $F = \mathbb{R}$  or  $\mathbb{C}$ . For any tensor  $X$  over  $F$  of the same format as  $Y$ , with absolute Frobenius cosine  $\gamma = |\langle X, Y \rangle| / (\|X\|_F \|Y\|_F) > 0$ ,*

$$\sup H(X) + \Delta(S) \log_2(\gamma^{-2}) \geq w(Y).$$
Here supH H(X) = Pk(X), with H ranging over the ordinary systems on the whole k-flat over F. The coefficient of log2 (γ −2 ) is sharp already for a single common label on S.

For sharpness, keep just  $1 \leq r \leq q$  of the  $q$  diagonal entries of a shared label on  $S$ . The resulting tensor has value  $\Delta(S) \log_2 r$  on every flat and its squared cosine is  $r/q$ .

*Proof.* For each  $\nu$ , independently act on all its legs by one common uniform permutation of the alphabet. Before applying the permutation, multiply the first  $|P_\nu| - 1$  legs by diagonal sign matrices. Choose all their diagonal entries independently and uniformly from  $\{-1, 1\}$ , independently of the permutation. Multiply the last leg by the product of these matrices. A mismatched symbol leaves a sign occurring only once, so averaging kills every inconsistent tuple. Permutation averaging makes the coefficient constant on consistent tuples. Over all  $\nu$  it is the orthogonal projection onto the line spanned by  $Y$ .

Apply this operation on tensor powers, with the alphabets enlarged to  $q_\nu^b$ . Scale  $X^{\otimes b}$  so that its projection is  $Y^{\otimes b}$ . For any  $\epsilon > 0$ , an average  $Z$  of  $\lceil \epsilon^{-2} \gamma^{-2b} \rceil$  independent samples then has

$$\|Y^{\otimes b} - Z\|_F \leq \epsilon \|Y^{\otimes b}\|_F$$

<!-- page 32 -->

for some realization. Indeed each sample has norm  $\gamma^{-b} \|Y^{\otimes b}\|_F$ , and averaging independent copies divides the variance by the sample count. For any ordinary flat functional,

$$H(Z) \leq bH(X) + \Delta(S) \log_2 \lceil \epsilon^{-2} \gamma^{-2b} \rceil.$$

Suppose the asserted inequality fails. Take  $0 < \epsilon < 1/3$  in the averaging step. Then  $bw(Y) - \mathcal{P}_k(Z)$  grows at least linearly in  $b$ , whereas  $L = Y^{\otimes b} - Z$  has  $\mathcal{P}_k(L) \leq bw(Y) + \Delta(S)$  by the sum inequality for large  $b$ . Theorem 8.1 with  $G = 0$  bounds this difference by a constant independent of  $b$ , a contradiction.  $\square$ 

<span id="page-31-0"></span>Corollary 8.4 (One averaged functional for all tests). Assume a modular spectral k-flat exists. For fixed F and k, there is a probability measure µ on the ordinary k-flat spectral functionals over F such that

$$\int H(X) d\mu(H) + \Delta(S) \log_2(\gamma^{-2}) \geq w(Y)$$

simultaneously for every test in Theorem 8.3. Integration gives a single functional additive on tensor products.

*Proof.* Fix a finite list of tests  $(X_i, Y_i)$ , with supports  $S_i$ , target values  $w_i$  and cosines  $\gamma_i$ . For any positive integer  $b$ , use the averaging step of Theorem 8.3 at relative error  $1/2$  to obtain  $Z_i$  of cosine at least  $\sqrt{3}/2$  with  $Y_i^{\otimes b}$ . Every flat spectral functional satisfies

$$H(Z_i) \leq bH(X_i) + \Delta(S_i) (b \log_2(\gamma_i^{-2}) + O(1)).$$

Applying the correlation theorem directly to a product of the  $X_i$  would multiply every logarithmic cosine term by the width of the union. The estimates for the  $Z_i$  already use the individual widths, and for fixed multiplicities the remaining cosine term is bounded independently of  $b$ .  $\square$ 

For nonnegative integers  $p_i$  of positive sum, the cosine between  $\otimes_i Z_i^{\otimes p_i}$  and its product target is at least  $(\sqrt{3}/2)^{\sum_i p_i}$ . Its endpoint set lies in the fixed union of the  $S_i$ . Apply Theorem 8.3 to this product, divide by  $b$ , and let  $b \rightarrow \infty$ . We obtain

$$\sup_H \sum_i p_i(H(X_i) - w_i + \Delta(S_i) \log_2(\gamma_i^{-2})) \geq 0.$$

Homogeneity in the multiplicities and continuity extend this to all nonnegative real weights, since the values of each fixed tensor are bounded.

The systems of spectral functionals on the flat, with the pointwise topology, form a compact Hausdorff space by taking the diagonal embedding of $\mathbf{R}^k$ in pointed ultralimits as in Lemma 8.2. If the convex hull of their displayed test vectors missed the nonnegative orthant, strict separation of this compact convex hull would give nonnegative weights violating the last inequality. Thus a finitely supported probability measure meets these finitely many tests. The probability measures on the compact spectral space are weak-∗ compact, and each test is a closed condition. The finite intersection property gives the stated measure. □

The same correlation inequalities hold if some supports are singletons or some alphabets have size one. Each such factor of Y is a product of local vectors. Contract those legs of X against the corresponding unit vectors. This preserves the absolute inner product with the normalized target and cannot increase the norm of X, so the cosine can only increase. Every H(X) can only decrease, w(Y ) stays fixed and the remaining point set has no larger width. Thus the reduced tests imply the original ones, also for the same measure in Corollary 8.4. If no factors remain, the desired lower bound is zero.

<!-- page 33 -->

**8.4. The two-error bound for the trace argument.** For the trace we bound both  $K_L$  and  $K_G$  using only the format. Count all  $D_Y = \prod_{\nu} q_{\nu}^{|P_{\nu}|}$  entries of  $Y$ , including zeros. Moving all indices to any one point of  $S$  gives

$$K_A \leq \chi \leq \text{diam}(S) \log_2 D_Y \quad (A = L, G).$$

Since the entropy of a distribution on three points is at most  $\log_2 3$ , Theorem 8.1 at radix 2 gives, whenever  $1 - \alpha - \beta > 0$ , the estimate

<span id="page-32-1"></span>
$$(1 - \alpha - \beta)(w(Y) - \mathcal{P}_k(Z)) \leq (\alpha + \beta) \text{diam}(S) \log_2 D_Y + \Delta(S) \log_2 3. \quad (8.1)$$

For $k = 2$ and $F = \mathbf{C}$ this is precisely (1.1), subject only to the existence of a modular plane.

Part III proves Theorem 5.8 and so completes the proof of Theorem 1.1.

To use this bound in Section 16 we must obtain a divisible tensor from the field trace. At a finite prime this requires subtracting lifts of local approximants and then approximating the corrections at the complex embeddings with the required spectral bounds.

**Wires between opposite coordinate vectors.** For wires stretched across opposite coordinate terminals the geometric excess vanishes. The full entropy estimate then permits even a denominator exponent larger than the number of wires. Replacing the entropy by  $\log_2 3$  before dividing by  $\theta$  could give a loss of order  $1 + B/E$  in the notation below. Keeping the entropy gives only a logarithmic loss.

<span id="page-32-0"></span>**Corollary 8.5** (Opposite coordinate terminals). *Suppose a modular  $k$ -flat exists. Let  $E \geq 1$ ,  $B \geq 0$  be integers. Take a product  $W$  of  $E$  binary wires, each joining  $-e_j$  to  $e_j$  for a standard basis vector in  $\mathbf{R}^k$ . Suppose a dyadic tensor  $Z$  of denominator dividing  $2^B$  agrees with  $W$  entrywise up to multiples of  $2^{4E}$  and absolute errors at most  $2^{-4E}$ . For fixed  $k$  and  $\log_2(B+1) = o(E)$ ,*

$$\mathcal{P}_k(Z) \geq 2E - O_k(1 + \log_2(1 + B/E)).$$

*In particular, if  $B \leq E^{1+o(1)}$ , the difference  $2E - \mathcal{P}_k(Z)$  cannot be as large as  $E^{1-o(1)}$  as  $E \rightarrow \infty$ .*

*Proof.* Apply Theorem 8.1 with  $D = 2$  and  $Q = 4E$ . The origin lies on every segment, so  $\chi = 0$ . There are  $2^{2E}$  entries of  $W$ , of which  $2^E$  are nonzero. The fixed placement gives  $\Delta(S) = O_k(1)$ , and the entry count gives  $\epsilon \leq 2^E 2^{-4E}/2^{E/2}$ . Consequently  $\alpha = O(2^{-7E/2})$  and  $\theta = (1 + o(1))/(1 + B/(4E))$ . In  $\mathsf{h}(\theta, \alpha, \beta)/\theta$  the first term is  $\log_2(1/\theta)$ , the second is  $o(1)$ , and the third is at most  $(1 - \beta)/(\theta \ln 2) = O(1)$ .  $\square$ 

<!-- page 34 -->

<span id="page-33-1"></span><span id="page-33-0"></span>

## Part III. Existence of modular spectral flats

## 9. Induction on the dimension of a flat

We now prove Theorem 5.8. The base case is the modular spectral line of Proposition 5.7. Suppose a modular  $k$ -flat exists but no modular  $(k + 1)$ -flat exists. By the same proposition, there is a uniform obstruction to realizing the corner distances of a Euclidean  $(k + 1)$ -cube. We use the coordinate frame, trivalent networks and compression, routing and diagonal argument of [32, Sections 8–16] to turn this obstruction into a shortening of tensor networks. The  $k$ -flat gives Corollary 8.5, a lower bound for the supremum  $\mathcal{P}_k$  over real systems on the whole flat, applied to approximations of the identity tensor on the coordinate frame

$$S_k = \{-e_i, e_i : 1 \leq i \leq k\} \subset \mathbb{R}^k.$$

Write  $\Delta_k = \Delta(S_k)$ . Choose  $E$  disjoint pairs of open binary indices, each with one index at  $-e_i$  and one at  $e_i$  for some  $i$ . Call each such pair a *rail*. Its two indices remain independent variables until an equality constraint is imposed. Let  $I$  impose this equality on each rail. The indices within a pair are a distance 2 apart, so each ordinary flat functional on these points assigns value  $2E$  to the product of the  $E$  equality tensors.

For  $k = 1$  the needed lower bound is particularly simple. There are just two points and the target is the matrix  $I_{2E}$ . At the precisions of Corollary 8.5 the small error  $L$  satisfies  $\|L\|_F/\|I_{2E}\|_F \leq 2^E 2^{-4E}/2^{E/2} = 2^{-7E/2}$ . The divisible error may be arbitrarily large. Theorem 2.1 gives rank at least  $(1 - o(1))2^E 4E/(B + 4E)$ . A matrix of rank  $r$  is equivalent under tensor restrictions to a wire of dimension  $r$ , so its value is  $2 \log_2 r$ . The rank bound therefore loses at most  $2 \log_2(1 + B/(4E)) + o(1)$  from  $2E$ . Thus the construction of the plane can use the matrix estimate at this step.

**Outline of the induction step.** We shall obtain a dyadic approximation to  $I$  whose value under  $\mathcal{P}_k$  is at most  $2E - \delta E$  for some fixed  $\delta > 0$ . The contradiction will depend on keeping the denominator exponent at most  $E^{1+o(1)}$  while retaining at least  $4E$  bits of both absolute and congruence precision.

First take many copies of a trivalent tensor network with integer entries and relatively few open indices. Write  $R$  for their tensor product. We shall construct a smaller network, with settings over which we sum, giving a tensor  $\hat{R}$  on the same indices. After fixing the open indices off the rails we will have

$$R - \hat{R} = C + G + L,$$

where  $C$  has value under  $\mathcal{P}_k$  at most  $(2 - d_*)E$  for some  $d_* > 0$ ,  $G$  is divisible by a large power of two, and  $L$  is small in absolute value. To use this gap we must arrange for a weighted sum of these differences over the assignments off the rails to approximate  $I$ . This last step will determine our choice of the original network.

(1) Section 10 uses the cube exclusion to replace groups of internal wires by wires of smaller total width. The resulting signed contraction is represented as computations with bounded integer storage and communication. (2) Section 11 divides their computation traces into word records and verifies memory accesses using tagged permutation gates. These check that the output addresses form a permutation and that each word equals the input at its address. This yields a smaller program on the same open indices. (3) Sections 12 and 13 replace the permutations by permutations with shorter addresses. When the local distance constraints fail, a wire substitution decreases a potential used to estimate route lengths. When the distances are consistent but too large, we add links that force the distances to change. Section 14 iterates this argument. Terms

<!-- page 35 -->

that already have sufficiently low spectral value contribute to C. Numerical truncations contribute to G and L.

(4) In Section 15 we program the original network to execute a further compression of the shortened network and add I. This further compression introduces only numerical errors. Subtraction isolates I and gives the contradiction to Corollary 8.5.

9.1. Replicating a computation. We call a tensor network with binary indices a trivalent program if its local tables satisfy the following conditions. Each local table has at most three indices and entries in {0, 1, −1}. The size of the program counts vertices and incidences up to a constant factor. For a fixed assignment of the open indices, or pins, an entry of the contracted tensor is the signed sum over internal assignments. A free internal bit is summed over its two values. Boolean gates, bit copies, tests that reject when a predicate fails, and signs each use a bounded number of trivalent gates.

An auxiliary check must preserve the signed sum. We therefore use deterministic checks for which each accepted input has exactly one extension to the auxiliary bits. Rejection gives none. Padding and unused guesses are fixed to prescribed values. We also sum contractions with dyadic coefficients. A bit string called the *descriptor* specifies one term, which is an integer contraction multiplied by  $2^j$  for an integer  $j$ .

All logarithms in this proof are binary. Let h tend to infinity through powers of two. For positive integers K, A put

$$V = 2^h, \quad T = 2^{(\log h)^4}, \quad H = h^K, \quad P = V/h^A.$$

Here  $V$  bounds the size of one program,  $T$  counts independent copies and  $H$  is the number of copies to be treated with a common instruction. The size allowed per open bit is  $V/P = h^A$ . Use  $T$  copies of one *elementary factor*, a trivalent program of size at most  $V$  with  $P$  open pins. Choose  $p/P$  to be a power of two in  $[1/(128k), 1/(64k)]$ . In each elementary factor designate  $p$  rails in each of the  $k$  directions, using disjoint pairs of pins. The total pin and rail counts are

$$e = TP, \quad E = kpT = \Theta_k(e).$$
In particular  $E = 2^{h+o(h)}$  and  $eh^{O(1)} = E^{1+o(1)}$ . The latter bound will ensure that a denominator exponent bounded by  $e$  times a fixed power of  $h$  meets the height hypothesis of Corollary 8.5.

To describe the shortened program in the available instruction space, we use single-instruction, multiple-data (SIMD) replication. Replace each base vertex by  $H$  copies indexed by  $r \in (\mathbb{Z}/2)^{\log H}$ . We call a copy index a *lane*. Each base edge has one prescribed displacement  $c \in (\mathbb{Z}/2)^{\log H}$  and joins copy  $r$  at one end to copy  $r \oplus c$  at the other, where  $\oplus$  on binary addresses is bitwise exclusive or. The open pins also come in bundles. A base vertex has an  $O(h)$ -bit description. If a local table varies with the copy, the description and the copy index determine it in  $h^{O(1)}$  time. The shortened program at the end of the construction uses identical tables within each bundle. Its size still counts all  $H$  copies.

<span id="page-34-0"></span>Call an overhead  $h^{O(1)}$  *basic* if its exponent is independent of  $K, A$  and the fixed requested precision rates. Constants and thresholds for  $h$  may depend on those quantities. Widths and capacities may be rounded by a constant factor when only bounds up to constants are used.

**Theorem 9.1** (Acceleration under cube exclusion). *Assume that a modular  $k$ -flat exists and a modular  $(k + 1)$ -flat does not. For each  $\epsilon > 0$ , every sufficiently large fixed  $K$ , and each fixed integer  $A \geq 1$ , the following holds at all large  $h$ . For the tensor  $R$  of the  $T$  independent copies of any elementary factor, there is a dyadic sum of programs  $\hat{R}$  on the same pins with the following properties.*

<!-- page 36 -->

## (1) For each fixed assignment of all nonrail pins, on the E rails one has

$$(9.1) \quad R - \hat{R} = C + G + L.$$

*The entries of  $C$  are dyadic with denominators at most  $2^{eh^{O(1)}}$ . At every ordinary real  $k$ -flat spectral functional on the specified points,  $C$  has value at most  $(2 - d_*)E$ , for a constant  $d_* > 0$ . The entries of  $G$  belong to  $2^{10000\mathbb{Z}}$ , and  $\|L\|_\infty \leq 2^{-10000E}$ . The constants are uniform in the elementary factor,  $h$  and the assignment of pins.*

(2) The sum  $\hat{R}$  ranges over valid descriptors  $\theta$ . Its term for  $\theta$  is  $2^{j(\theta)}$  times the output of one fixed trivalent program supplied with additional settings depending on  $\theta$ , with  $|j(\theta)| \leq V^3$ . The program has size at most  $eh^\epsilon$  and uses SIMD replication by  $H$ , with the external pins of each group of  $H$  elementary factors forming bundles. The lengths of descriptors and settings, including padding of their pin bundles, and the Boolean circuit size for computing validity, the exponent and the settings, are  $V^{o(1)}$ . The hardware and the circuits computing this information may depend on the elementary factor.

The description bound in the second assertion is essential. In Section 15 a program called the controller must transmit instructions through the open pins of the original network. Describing every gate separately would exceed its instruction space. Replication lets it describe each base vertex once.

Here is the size reduction that Sections 11–14 will prove. Starting from a trivalent program of size  $Y$ , the form using tagged permutation gates has size  $(Yh^{-a} + e)h^\kappa(\log h)^{O(1)}$ , where  $a > 0$  is fixed and  $\kappa > 0$  can be taken arbitrarily small. Reducing address lengths  $O(\log h)$  times yields a trivalent program of size at most  $(Yh^{-a} + e)h^{4\kappa}$ . Take  $0 < \kappa < \min(a/10, \epsilon/8)$ . The bound  $\kappa < a/10$  permits the address reduction, while  $4\kappa < \epsilon/2$  keeps the additive term  $eh^{4\kappa}$  below  $eh^{\epsilon/2}$ . Each pass multiplies the contribution from the initial size  $TV = eh^A$  by  $h^{-(a-4\kappa)}$ , so a fixed number of passes suffices.

Verification of a bounded computation. We use a random-access machine (RAM) on binary words with a prescribed bound on the number of steps. Its instructions include Boolean operations, shifts, addition and subtraction, comparison, jumps, and indirect addressing. A computation may guess at most one word per step, reject, or emit a sign. Its value is the signed sum of accepting paths. The trivalent verifier uses one free bit for each position of a guessed word. Instructions, addresses, intermediate values, and clocks all count toward the word and memory bounds. Outside the supplied input, memory starts at zero. An interpreter can read instructions from addressable memory and reject any outside its allowed bounds.

To check a proposed execution we have to compare a read with the last write at the same address, however far apart the two may be in time. For the verification by sorting memory accesses, see Gurevich and Shelah [20, proof of Theorem 2], as well as [32, Sections 10.4 and 16.2, especially p. 80] and the work of Ben-Sasson et al. cited there as [5]. Guess the chronological trace, including the program’s guesses, and check every processor transition. Number all accesses in execution order, including instruction fetches and the order of accesses within a step. Record the word immediately before and after each access, requiring equality for a read.

Sort the records by address and then by access number, using a fixed sorting network [5, pp. 309–310]. At each address, the first record must start with the correct initial value, and the value after each access must equal the value before the next access. With deterministic padding after termination, each accepting run has exactly one accepting trace, with the same sign.

A bitonic sorting network on  $N$  records uses  $O(N \log^2(2N))$  comparators. Each transition check and each comparator on  $w$ -bit words uses  $\text{poly}(w)$  bit gates, with input and output checks counted as well. If timestamps fit in a word, the sorting overhead is also polynomial in word length per step.

<!-- page 37 -->

**9.2. How substitution affects precision.** We will substitute for many wires in one contraction. To retain both error bounds through that operation, fix an integer  $z \geq 1$ . Call a term whose entries belong to  $2^z \mathbb{Z}$  a *high* error at level  $z$ , and a term with each entry of absolute value at most  $2^{-z}$  a *low* error at that level. Integer weights preserve the divisibility of the first term under summation. For the second, we must bound the sum of the absolute weights of the paths to each output entry.

<span id="page-36-0"></span>**Lemma 9.2** (Substitution at a prescribed exponent). *In each term of a dyadic sum of integer contractions, choose blocks of wires to replace jointly. A block has the form  $X_i^{m_i}$  with  $m_i$  a positive integer. Each demand  $X_i$ , together with its list of alternatives, is a fixed pattern of wires, called a motif, satisfying Lemma 5.10. Use a fixed finite list of motifs, with each power large enough for the templates used. Let  $U \geq 1$ ,  $b > 0$ , and suppose  $\sum_i m_i \leq bU$  in each term. For each output entry, cut both ends of all the selected wires. Assume the sum of the absolute weights of the remaining integer paths, over all their settings and free cut indices, is at most  $2^{bU}$ , before applying the scalar  $2^j$  of any setting.*

*Fix  $1 \leq z \leq bU$  integral and  $\delta > 0$ . Discard the terms outside the exponent window*

$$-z - (b + 2)U \leq j < z.$$
In the remaining terms expand the blocks by their templates. Retain at most δU total multiplicity in low corrections and at most δU in high corrections. More generally, in both cutoffs we may count each block with weight qimi, where qi > 0 is fixed for each motif. With sufficiently accurate fixed templates the change in the output is a high error plus a low error at level z. Each retained term has an exponent of absolute value O(U).

*Proof.* We truncate the scalar exponents first. We will then remove terms with too many low corrections before separating the high corrections from the ordinary terms. This order allows us to bound the absolute error without any size bound on a high correction. The contractions before replacement are integral, so a setting with  $j \geq z$  contributes a multiple of  $2^z$ . All settings below the window together contribute at most  $2^{bU}2^{-z-(b+2)U} \leq 2^{-z-1}$  to the absolute value of one entry.

Within the window let  $q_* = \max_i q_i$  on the finite list, taking  $q_i = 1$  for the unweighted cutoffs. Use the largest template constant  $M$  on that list. We follow Corollary 5.11, keeping track of exactly which sets the two cutoffs discard.

*First remove the low corrections in excess of the cutoff.* Group by the exact set  $A$  of factors using  $L_i$ . If  $\sum_{i \in A} q_i m_i > \delta U$ , then  $\sum_{i \in A} m_i > \delta U/q_*$ . At each factor outside  $A$  keep  $Z_i + G_i = X_i^{m_i} - L_i$  together. Its entries have absolute value at most two, regardless of the size of  $G_i$ . There are at most  $2^{bU}$  sets  $A$ , and the product of these bounds of two is at most  $2^{bU}$ . Before contraction the discarded sum thus has entries of absolute value at most  $2^{2bU - c_L \delta U/q_*}$ . Summing the paths and restoring the scalars multiplies this bound by at most  $2^{bU+z}$ . Choose

$$c_L \delta / q_* \geq 5b + 1.$$

Since  $z \leq bU$  and  $U \geq 1$ , the contribution is at most  $2^{-z-1}$  per output entry.

*Now expand the remaining factors.* In each term exceeding the high cutoff, the total multiplicity of the  $G_i$  exceeds  $\delta U/q_*$ . The other factors lose at most  $(c_L + M)bU$  binary places to denominators. Before applying the scalar the term is therefore a multiple of  $2^{[c_LH\delta U/q_* - (c_L + M)bU]}$ .

With  $c_L$  fixed, choose

$$c_H \delta / q_* \geq (c_L + M)b + 3b + 2.$$

At the bottom of the window the remaining exponent is at least  $(3b + 2)U - z - (b + 2)U = 2bU - z \geq z$ , and all outside path weights are integers. Adding the errors from truncating the window proves the assertion. In each retained term the template exponents have total absolute value  $O(\sum_i m_i) = O(U)$ , and the old exponent is  $O(U)$  as well.  $\square$ 

<!-- page 38 -->

An integer table with large entries can be expanded exactly into signed binary digit tables. Each term chooses one digit position for the whole table and adds its exponent to j. The bounds below count these choices in both the descriptor length and the path count. Each substitution gives a before-and-after tensor on the same external pins. Adding their entrywise differences therefore requires no further application of the substitution maps.

## 10. Compressing the internal wires of a replicated network

<span id="page-37-0"></span>In a contraction of tables with entries in {0, 1, −1}, each assignment of the internal bits contributes at most one signed term. Reducing the total number of internal bits therefore reduces the logarithmic bound on the number of such contributions. The replacements will use wires of unequal widths and sums with different scalar exponents. We must control total width while preserving the two error bounds of Lemma 9.2. We also keep the open bits in prescribed groups for later use in the controller.

**10.1. Compression to prescribed precision.** Use the parameters of Section 9. Partition the replicated network into pieces whose internal contractions will be handled separately. Each piece may be a connected component or a union of components. Call the pieces *graph blocks*. There are at most  $V^{o(1)}$  graph blocks. Graph block  $i$  has at most  $s_i$  base vertices of valence at most four, each with  $H$  replicas. Each base arc matches the replicas by a fixed translation of their binary indices. Give an empty graph block one scalar vertex of value 1 so that its lane counts are positive. Put

$$S_i = Hs_i, \quad S = \sum S_i, \quad s_i \geq V^{0.9}, \quad S \leq V^{1.2}.$$

The topology needs  $O(h)$  bits per base vertex. The base description and replica index determine the ternary table in basic time, as defined in Section 9. When all replicas of a vertex have identical tables, we can specify that fact and supply the table once in the base description. Let  $N_i$  be the contracted tensor of graph block  $i$  and let  $F_i \leq 4S_i$  be its total number of open bits. Put

$$\beta = .05, \quad U_0 = 2^{\lfloor \beta \log h \rfloor}, \quad Q = H/U_0.$$

For each open base leg, partition its replicas into  $U_0$  consecutive intervals, with  $Q$  bits in each. Send each such interval together in subsequent transfers, using one description for all its bits.

The compressed contraction will be a network of smaller computations connected by shared bit strings. A *task* is a bounded-step signed random-access computation on  $O(\log h)$ -bit words. It reads a header giving instructions for the chosen setting, a collection of open index intervals, and messages shared between tasks. We call each end of a message a *port*. The tensor of these computations contracts the shared messages and sums the accepting paths with their signs. The aggregate length counts a shared bit once, and the work includes reading each actual input bit. A common dictionary of  $V^{o(1)}$  bits may supply a ternary value at a binary key of length at most  $h^8$ . The computation reads the key one bit per step.

We distinguish two stages of checking. The settings announce *reports*, such as widths and load sums. The *public* procedure uses these data without reading the lane records. It checks totals and specifies the task network. The tasks must then verify all the announced data against their own records. Only the totals needed for common decisions pass between graph blocks. Write  $\xi$  for the common reports and  $\tau_i$  for the reports local to graph block  $i$ .

The load counts internal field widths, with an overhead per position defined below. Each of the  $N$  rounds halves its upper bound, from  $X_0$  initially to  $X_*$  at the end. The lemma allows an outer signed sum of entries, represented by a linear map  $\mathcal{L}_\eta$ , and measures both errors after that sum.

<!-- page 39 -->

<span id="page-38-0"></span>**Lemma 10.1** (Compression to prescribed precision). *Assume a modular  $k$ -flat exists and no modular  $(k + 1)$ -flat exists. There are  $0 < a < .001$  and an integer  $C_S \geq 1$  such that the following holds for all sufficiently large fixed  $K$ . Take*

$$X_0 = C_S S, \quad X_* = 2^{-N} X_0, \quad 1 \leq N \leq a \log h, \quad h \leq z \leq c_z X_*,$$

with  $N, z$  integral and  $c_z$  fixed. Allow an exterior setting  $\eta$  of  $V^{o(1)}$  bits with an integer exponent  $|j(\eta)| \leq V^4$ , and a linear map  $\mathcal{L}_\eta$  in which each output entry is a sum of at most  $2^{o(X_*)}$  input entries with signs. Replace

$$\sum_\eta 2^{j(\eta)} \mathcal{L}_\eta\Big(\bigotimes_i N_i\Big) \quad \text{by} \quad \sum_{\eta, \xi, (\tau_i)_i} 2^{j'} \mathcal{L}_\eta\Big(\bigotimes_i N_i'\Big).$$

The second sum ranges over valid settings. Validity means that the global and local checks in (3) pass. Individual tasks may still reject. For each setting, $N_i'$ is a network of tasks with the same open bits as Ni.

1. (1) *In every entry the difference is an integer multiple of  $2^z$  plus a number of magnitude at most  $2^{-z}$ . In the new expression the total number of surviving signed paths per output entry, over all settings and with powers of two ignored, is at most  $2^{X_*+o(X_*)}$ . Also  $|j'| \leq Sh$ .*
2. (2) *The internal messages in graph block  $i$  have total length  $W_i$ , counting each message once, where*

$$\sum_i W_i \leq X_* + Sh^{-.01}, \quad W_i \leq S_i h^{O(1)}.$$

All open intervals from one base vertex with the same interval number go intact to the same task. Work is at most $Hh^{O(1)}$ per task and $S_i h^{O(1)}$ per graph block. If the base description specifies one common table for all replicas of each vertex, work per graph block is at most

$$(F_i + W_i + S_i h^{-.04}) \text{ polylog } h.$$

The displayed powers $h^{O(1)}$, the header sizes and the numbers of ports per task are basic.

3. (3) Given $j(\eta)$, a global string $\xi$ determines $j'$, the $W_i$, and their validity checks, using $V^{o(1)}$ bits and work. Graph block $i$ uses at most $s_i h^{O(1)}$ bits of fixed data and work, with basic power, for its description, string $\tau_i$, local checks, and production of all task plans. A plan specifies headers, full message lengths and connections, index interval assignments and orders, and work caps. The bounds apply whenever the global check and that graph block’s local checks pass, including when some tasks will reject. One procedure works on all graph blocks, with uniform task code and at most $V^{o(1)}$ common advice depending only on parameters and sizes, including the dictionary.

**Proof of Lemma 10.1.** We first bound the total length of the internal messages, then describe the computations that check them. Regard a string of bits on an internal edge as a *field*. Give a field of width  $b$  and mass  $p > 0$  the energy  $b^2/p$ . By Cauchy–Schwarz,  $(\sum b)^2 \leq (\sum p)(\sum b^2/p)$ . Thus for masses summing to one the square root of total energy bounds total width. In the six-point construction of [32, Sections 12–13] we obtain an energy bound with leading term close to  $31/16$  times the old energy and place the wires so as to absorb at least half locally. The resulting factor  $31/32$  leaves room for a loss. As in that construction, we must control the energy when raising and then restoring the degree of the network. Here we must also include the energy of coding high and low corrections. Even a few corrections can offset the entire decrease if they concentrate on long wires. We shall regroup the replicas to bound this energy and show how to make the regrouping decisions from short reports.

<!-- page 40 -->

**10.2. Energy of a wire substitution.** We need a bound for one substitution that separates the energy of the ordinary terms from the energy needed to encode the corrections. On a fixed set of at least two points, use edges with distinct ends. Give a demand multigraph and a connected spanning supply multigraph positive rational edge masses  $p_e, q_e$  respectively. Measure demand widths  $v$  by  $\|v\|_p^2 = \sum_{\text{dem}} v_e^2/p_e$  and supply widths  $u$  by  $\|u\|_q^2 = \sum_{\text{sup}} u_e^2/q_e$ . Assume at every modular spectral point, with wire distances  $d_e$ ,

<span id="page-39-0"></span>
$$(10.1) \quad \sum_{\text{dem}} p_e d_e^2 \leq J \sum_{\text{sup}} q_e d_e^2.$$

Fix  $J' > J$ . Call a constant structural if it may depend on the fixed layout, masses and slack but is independent of the template scale and accuracy,  $K$  and  $z$ .

**The width vectors.** Use the discretization of [32, Theorem 12.1] with  $\sqrt{J} < \lambda < \lambda' < \sqrt{J'}$ . Round nonnegative  $p$ -unit vectors upwards on a rational grid fine enough that  $\sqrt{J}\|v\|_p \leq \lambda - 2\epsilon$  for every resulting  $v$  and some  $\epsilon > 0$ . Put  $t^2 = \sum_{\sup} q_e d_e^2$ . By Cauchy–Schwarz the demand value  $\sum v_e d_e$  is at most  $(\lambda - 2\epsilon)t$ . The maximum of  $\sum u_e d_e$  on the nonnegative  $q$ -ball of radius  $\lambda$  is  $\lambda t$ , attained for  $t > 0$  by  $u_e = \lambda q_e d_e / t$ . A finite rational  $\epsilon$ -net in this ball therefore supplies some  $u$  with supply value at least  $(\lambda - \epsilon)t$ , since the dual norm of the distance vector is  $t$ . This works also for  $t = 0$ . The choice of  $u$  may depend on the spectral point. The whole net gives a single list of alternatives for Lemma 5.10.

Clear all grid denominators by one positive integer  $\mathfrak{d}$ . At a sufficiently large fixed multiple  $m$  of  $\mathfrak{d}$ , apply Lemma 5.10 with power  $m/\mathfrak{d}$ , demand  $\mathfrak{d}v$ , and alternatives  $\mathfrak{d}u$ . The scaled demand has width  $mv$ . The triangle inequality bounds the  $q$ -norm of the supply word of an ordinary term by  $\lambda m$ , including a term that uses several alternatives. A selector of  $s$  bits specifies the ordinary term or signals one of the two corrections. Choose the ordinary selector rate sufficiently small that the two reserved codes and integer rounding still allow, for all large  $m$ ,

$$\lambda + (s/m) \|\mathbf{1}\|_q \leq \lambda'.$$

For a correction, use the empty supply word and append Cm bits to identify its signed coordinate term. The template bound on the number of these terms makes C structural. Each term uses maps with ternary entries and a single power of two. Its exponent may depend on the required accuracy.

For an actual demand vector  $b \neq 0$  of integer widths, take the rounded vector for  $b/\|b\|_p$  and concatenate  $u_b = \lceil \|b\|_p/m \rceil$  templates. The resulting demand dominates  $b$  coordinatewise. At both ends of each demand edge insert the pinning table

$$P(x, \hat{x}) = \mathbf{1}\{\hat{x} = (x, 0, \dots, 0)\}.$$

Contraction then gives the original wire on  $x$  exactly. For  $b = 0$  no template is required. **Ordering terms with prescribed counts.** Call one instance of the demand and supply graphs with widths  $b$  an *occurrence*. Number the terms in each expansion, including repetitions, and use these numbers as the fine types. For the outer sum specify the histogram of all types, including individual high and low terms. The counts fix the total power of two, the word length on each supply edge, and the weighted counts of both classes of corrections. They also fix the selector length, since precisely the corrected templates require the extra  $Cm$  bits. The weighted count for either class of correction is  $m$  times the number of corrected templates in that class. Thus a template of multiplicity  $m/\mathfrak{d}$  has weight  $m$  in the cutoffs of Lemma 9.2.

We use the selector check of [32, proof of Theorem 12.1]. For the related use of a selector on a tree see [33, Lemma 24.2]. Send the complete ordered selector sequence along each supply edge, followed by that edge’s word. At a party, check that the sequences on the incident edges agree, that the codes are valid, and that their histogram equals the specified one. Divide the

<!-- page 41 -->

word into the indicated consecutive fields and multiply the chosen local entries. A failed test contributes zero. Supply connectedness makes the selector identical at every party. Thus each ordered sequence with the required counts contributes once, and its power of two is counted once in the outer scalar. Restricting the histograms by the two weighted count limits gives the retained sum of Lemma 9.2.

**Squared-width bound.** At one occurrence write  $f$  for the sum of the two weighted correction counts and  $w^{\text{sup}}$  for the vector of full supply widths. Then

<span id="page-40-0"></span>
$$f \leq m + \|b\|_p, \quad \|w^{\sup}\|_q^2 \leq J' \|b\|_p^2 + C(m^2 + f^2). \quad (10.2)$$

Indeed  $mu_b \leq \|b\|_p + m$ , and the supply norm is at most  $\lambda'mu_b + C\|1\|_qf$ . On squaring, the slack  $(\lambda')^2 < J'$  absorbs the cross term. All argument and selector fields at this occurrence therefore have length  $O(m + \|b\|_p)$ , with a structural constant. If the widths are polynomial in  $h$ , a histogram uses  $O(\log h)$  bits since the number of fine term types is fixed. Its constant may depend on the template scale and accuracy. Squared rational comparisons suffice for the grid rounding and the ceiling in  $u_b$ . Checking counts and computing lengths and the exponent take  $(\log h)^{O(1)}$  bit operations.

10.3. A uniform decrease of energy. The next construction reduces energy by a fixed factor, apart from rounding and the correction terms. It raises the degree, so we also need to bound the energy when restoring the original degree.

Compute the energy and all load statistics on the disjoint union of the graph blocks. The choice of placement below will minimize the total energy, with no separate guarantee of a decrease in each graph block.

Take a directed multigraph with  $d$  numbered incoming and  $d$  numbered outgoing slots per base, for  $d$  a power of two. Each arc joins distinct bases by a translation of the lanes. A position is a base with a lane. With  $n$  positions the  $nd$  actual arcs each have mass  $p = 1/(nd)$  and integral widths  $w_e \geq 0$ . Define energy and position load by

$$Y^2 = nd \sum_e w_e^2, \quad \ell(x) = m + \sum_{e \ni x} w_e.$$

Open legs and previously cut fields remain arguments of the tables and are excluded from $Y$ and $\ell$. Write $M_1$ for the maximum, over bases, of the mean load on its lanes, and $M_2$ for the root mean square of the loads over all positions.

**The six-point substitution.** Use the following two groups of supply edges on six points  $A, B, C, D, M, N$ ,

$$(AC, AM, CM, DN), \quad (BC, BN, CN, DM).$$

Give each group relative masses  $(16/31)(1/2, 1/4, 5/6, 1)$ , summing to  $4/3$ , and demands  $AB, CD$  relative masses  $1/3, 1$ . By [32, Lemma 12.2], (10.1) holds with  $J = 31/16$  since Proposition 5.7 supplies the requisite CAT(0) metric. Fix rational  $31/16 < J'_s < 2$ .

We use precisely the slot assignment of [32, Lemma 13.2 and Section 13.3], independently within each graph block. For  $d \geq 2$  it consumes a fixed number of lane coordinates, leaving  $n' = n/K_d$  positions with  $K_d = 2^{2d+1}d$ . It bundles  $K_d/4$  wires at a time on  $AB$  and assigns  $3K_d/4$  other wires as individual  $CD$  demands to each bundle. Divide the total width of the  $AB$  bundle into  $3K_d/4$  nearly equal pieces, one per  $CD$  wire. Multiplying the relative masses by  $p$  preserves the total mass of the bundle, since  $(3K_d/4)(p/3) = (K_d/4)p$ . Concatenation does not increase energy by Cauchy–Schwarz. Splitting an integer width  $b$  evenly into  $s$  fields gives sum of squares at most  $b^2/s + s/4$  by the variance bound on consecutive integers. Thus the joint demand energy is at most  $Y^2 + O(n^2)$ .

<!-- page 42 -->

After the histograms have fixed the supply widths, choose one placement for all occurrences. Compare the two candidate energies after summing each over all graph blocks. The slot assignment divides the old positions into thick and thin positions. Thick positions stay at their packed points. Each thin position plays  $C$  in a unique bundle and moves to that bundle's  $A$  in placement 1 or its  $B$  in placement 2. Use this image in every occurrence of the position. Thus the image  $D^*$  of  $D$  may be determined by a different bundle in which  $D$  plays  $C$ . The identifications in each motif are as follows (cf. [32, Figure 6]).

|   | $A$ | $B$ | $D^*$ | Edges summed locally |
|---|-----|-----|-------|----------------------|
| 1 | $A, C, M$ | $B$ | $D, N$ | $AC, AM, CM, DN$ |
| 2 | $A$ | $B, C, N$ | $D, M$ | $BC, BN, CN, DM$ |

Within each row, the three groups of roles occupy distinct bases. The two lists of local edges in the table partition the supply edges. Thus the retained energies in the two placements add up to the full supply energy. Choose the smaller total, breaking ties deterministically. This retains at most half the energy because both placements use the same expansion before any points are identified. The local sums include selector bits.

As in the cited slot assignment, each role  $A, B, D^*$  occurs  $d(3K_d/4)$  times per new position. At any sufficiently large power-of-two output degree  $d'$  split each remaining type of relative mass  $q_e$  into  $\lfloor pq_e/p' \rfloor$  parallel slots of mass  $p' = 1/(n'd')$ . Orient types by role, so the number used in each direction is at most  $d(3K_d/4) \frac{4p}{3p'} = d'$ . Pad the common deficit by zero-width arcs as there. Taking  $d'$  large keeps at least a fraction  $1 - \delta_0$  of each mass, where we choose  $\delta_0 > 0$  so that  $\rho = J_s'/(2(1 - \delta_0)) < 1$ . Again split evenly. By (10.2), scaling energies by  $1/p$  over  $O(n)$  occurrences, the new energy is at most

<span id="page-41-0"></span>
$$\rho Y^2 + O\left(n^2 m^2 + n \sum f^2\right). \quad (10.3)$$

All constants here are structural, including the one in the rounding term.

**Restoring the degree.** To iterate, we must return to a fixed degree  $d_0$  with an energy factor independent of the degree reached. We shall distribute the slots of a high-degree vertex among ports. To reconnect the fields at those ports we need a graph of bounded degree whose edges control the mean squared distance over all pairs of ports. Here we use cube exclusion. If the energy required to reconnect the fields grew with the number of ports, it could absorb the entire decrease from the six-point substitutions.

More precisely, we need connected loopless symmetric multigraphs on arbitrarily large powers of two  $D_0$  of vertices (ports), of one fixed power-of-two degree  $d_H$ , with a constant  $\gamma_H$  such that at all modular wire distances

$$\frac{1}{D_0^2} \sum_{u,v} d(u,v)^2 \leq \frac{\gamma_H}{D_0 d_H} \sum_{(u,v) \text{ arc}} d(u,v)^2.$$

Here the sum at left counts all ordered pairs.

Apply the construction in the proof of [32, Proposition 11.2, Section 11.1] to the complete geodesic modular spaces. We justify this change of class since the proposition is stated for ordinary spectral spaces over a finite field. The class here is CAT(0) and uniformly excludes the  $(k+1)$ -cube at every scale by rescaling and Proposition 5.7. In the Grassmannian argument of [32, Lemma 11.3] the binary field only indexes the subspaces. The inequality for the means  $B_i$  of squared distances at Grassmann distance  $i$  (the codimension of the intersection in either plane) and the equality case use just quadrilateral comparison in CAT(0) spaces. In particular for a power of two  $b > k+1$ , on  $b$ -planes in  $\mathbb{F}_2^{2b}$  one has  $B_i \leq iB_1$ , with  $B_1 = 1$ ,  $B_b = b$  forcing the cube. If the uniform gap failed, normalize  $B_1 = 1$  and pass to a subsequence with convergent finite distance arrays. They are bounded by the mean inequalities. A pointed metric ultralimit

<!-- page 43 -->

at one marked point is still CAT(0) and realizes the limit array. The forced cube contradicts uniform exclusion already along the sequence. Thus for this fixed  $b$  we have  $B_b \leq (b - \varepsilon_b)B_1$  with  $\varepsilon_b > 0$  independent of the space.

The sparse matrices in [32, Section 11.1.2] use only this gap. The amplification in Section 11.1.3 of that paper uses barycenters in complete CAT(0) spaces and the balanced replacement product [37, Definition 6.6]. For related two-map estimates see [28, Theorem 1.13(V)] and [27, Corollary 1.9]. Thus the same one-map bound holds here. Take the loopless power-oftwo version described after Definition 11.1 of [32]. A disconnected graph violates the inequality on a line, available by Proposition 5.7.

Choose  $d_0 \geq \max(4, d_H + 1)$  a power of two. At degree  $D_0$  use the placement in [32, Section 13.4]. Split off  $\log D_0$  lane bits as a port number at each base, keeping  $n$  positions. On each old base arc and remaining lane concatenate the  $D_0$  fields in source order between the ports specified by the outgoing and incoming slot numbers. At mass  $p' = D_0 p / d_0$ , Cauchy–Schwarz bounds their energy by  $d_0 Y^2$ . A segment originally at port  $u$  now occurs at port  $v$  numbered by its slot. Tie the old half-field at  $u$  to that segment at  $v$ . This is a local equality for  $u = v$ . For  $u \neq v$  there is one such demand for each ordered pair on each of the incoming and outgoing sides. Summing the concatenation restores the old equalities. Apart from local ties there are two copies of the ordered distinct pairs per port set with mass  $p$ , of energy at most  $2Y^2$  in total. Supply them by the port graph arcs with mass  $p'$ , padding to  $d_0$  slots by empty arcs to the next port cyclically. Dividing masses by  $p$  gives (10.1) with  $J = 2\gamma_H d_0 / d_H$ . For fixed rational  $J'_f > J$ , (10.3) now holds with coefficient  $d_0 + 2J'_f$  in place of  $\rho$ .

Choose enough shrinks that the product of their coefficients and this last one is at most 1/4, then choose the successive degrees, ending at a port graph order. These shrinks followed by restoration make one compression block. Its position count falls by a fixed factor greater than two.

**Estimates after  $r$  blocks.** We carry out  $r$  consecutive blocks before the next repacking. Use primes for the output of this sequence. The estimates record the decrease in energy and track any large individual loads that could contribute to the weighted correction counts. For fixed structural  $r$  there is a structural  $A_r$  such that

<span id="page-42-0"></span>
$$\begin{aligned} Y' &\leq 2^{-r}Y + A_r \left( nm + \sqrt{n \sum f^2} \right), \\ M'_1 &\leq A_r M_1, \quad M'_2 \leq A_r M_2, \quad \ell'_{\max} \leq A_r \ell_{\max}, \\ \sum (f - A_r U)_+^2 &\leq A_r \quad \sum (\ell(x) - U)_+^2 \quad (U \geq m). \end{aligned} \quad (10.4)$$

Here  $y_+ = \max(y, 0)$ . The sums over  $f$  range over all motif occurrences in the sequence of  $r$  blocks. Composing the energy estimates and taking square roots gives the first line, since intermediate position counts are at most a structural multiple of  $n$ .

The remaining estimates concern which old positions supply the data at a new one. Both slot assignments commute with translation in the unconsumed coordinates. The assignment of [32, Lemma 13.2] has bounded ordered lists per representative position after a greedy scan of the bases. In degree restoration use arc and port order. These lists can be produced without enumerating lanes by sorting the  $O(h)$ -bit identifiers and adding lane displacements. At fixed degrees each old position occurs boundedly many times. The layout assigns a bounded list of contributing old positions to each new load and to the argument lengths and weighted correction count of each motif. By the field length bound after (10.2), each such quantity is bounded by  $C(m + \sum_x \ell(x))$  with the sum taken over its list. Composing the lists over these blocks preserves bounded length and bounded multiplicity of use of each old position. This controls the maximum. For second moments, Cauchy–Schwarz on each list and bounded

<!-- page 44 -->

multiplicity control the sum of squares, and the position count changes by a bounded factor. For the last line replace each contributing load by its upper bound  $U + (\ell(x) - U)_+$  and use  $m \leq U$  before squaring and summing. For  $M'_1$ , translate a final lane through the common remaining coordinates. Each contributor ranges over a translate of a slice of its old base's lanes, with only a fixed number of coordinates prescribed. Its mean on the slice is at most a structural multiple of the old base mean by nonnegativity. These estimates concern the replaced fields. Inherited open and cut arguments travel with the old tables.

**10.4. Repacking while preserving open intervals.** In a round we regroup the replicas and then run  $r$  compression blocks. The loss in (10.4) involves  $\sum f^2$  but Lemma 9.2 only controls  $\sum f$ . A bound on the sum alone would allow a few corrections to account for almost all the energy. By the last line of (10.4) it suffices to control the loads above a threshold at the start of the blocks. For related averaging by a common permutation see [33, Section 24.2 after (24.1), and Sections 24.3 and 26.2].

At degree  $d_0$  assume for reference load  $X$  and a fixed constant  $D \geq 1$  to be chosen that

<span id="page-43-1"></span>
$$\sum \ell \leq X, \quad M_1, M_2 \leq Dx, \quad x = X/n. \quad (10.5)$$

Here  $x \geq m$  since every position contributes at least  $m$ . Lane indices at every base have a high part with  $H_{\text{hi}}$  possible values and a low part. Both sizes are powers of two. A fixed high index and all its low indices form a coset. We may translate the low indices as a group but consume only high bits. Choose a fixed power of two  $R \geq \max(2, D^2)$  and assume  $H_{\text{hi}} \geq R$ .

Write  $\mu_v$  and  $a_v$  for the lane averages of  $\ell$  and  $\ell^2$  at base  $v$ . The grouping size should decrease as the mean load increases, with only a bounded change across an arc. For this purpose smooth the means by distance in the base graph and choose the power-of-two grouping factor

$$\nu_v = \max\Big\{x, \max_u (4d_0)^{-\mathrm{dist}(v,u)} \mu_u\Big\}, \quad t_v = 2^{\lfloor \log(Rx/\nu_v) \rfloor}$$

using distance in the undirected base graph. The inner maximum ranges over the component of  $v$ . Thus  $1 \leq t_v \leq R$  and adjacent grouping factors differ by a factor at most  $8d_0$ . The inequality  $t_v \mu_v \leq Rx$  bounds the mean amount of work in a group even at a base with large mean load. In new binary coordinates we group the  $t_v$  lanes that vary in the first  $\log t_v$  high bits and agree on the others. The remaining bits of the first  $\log R$  high coordinates become part of the new base address. The group count lies between  $n/R$  and  $6n/R$ . Indeed the number of bases at distance  $j$  from any one base is at most  $(2d_0)^j$ , so  $\sum_v \nu_v \leq x \#\{v\} + 2 \sum_v \mu_v \leq 3x \#\{v\}$ . All bases have the same number of lanes and  $1/t_v \leq 2\nu_v/(Rx)$ .

**Choosing the same coordinates in all graph blocks.** We need a single change of coordinates, shared by all graph blocks, for which few bases have a large slice mean and the group load sums have a controlled second moment. For new coordinates  $(g, l)$  use old high coordinate  $Ag + B$  in the binary field of order  $H_{\text{hi}}$ ,  $A \neq 0$ , and old low coordinate  $l + Mg$  for a binary linear map  $M$ . It suffices to take  $M$  from a list of  $O_R(\log H)$  maps such that

<span id="page-43-0"></span>
$$\left| \operatorname{avg}_M \chi(Mg') \right| \leq R^{-1} \quad (g' \neq 0, \chi \text{ a nontrivial low character}). \quad (10.6)$$

Independent random binary linear maps have unbiased signs in each of these tests. The exponential bound for sums of independent signs and a union bound over at most  $H$  tests give such a list. Here a low character is a function  $l \mapsto (-1)^{u \cdot l}$  on the low coordinates. The shear by  $Mg$  lets us average correlations between different high indices while transporting each low coset by a single translation.

<!-- page 45 -->

At  $v$  call the base exceptional if, for some setting of the first log  $R$  new high bits, the mean load over that slice exceeds  $\mu_v + x$ . For any group  $G$  at  $v$  let  $S_G$  be the sum of its old loads. Under uniform independent choices of  $A, B$  and the list index,

$$\mathbb{E} \frac{\#\{\text{exceptional bases}\}}{\#\{v\}} \leq D^2 R^2 / H_{\text{hi}}, \quad \mathbb{E} \sum_{v \in G} (S_G - t_v \mu_v)^2 \leq 2nM_2^2.$$

For the first bound, average the old loads over low coordinates. The  $H_{\text{hi}}/R$  old high coordinates in a slice have the one- and two-point marginals of sampling without replacement. The slice mean variance is therefore at most  $a_v R/H_{\text{hi}}$ . Apply Chebyshev and sum over the  $R$  slices and over bases. For the second bound center the loads at  $\mu_v$  and expand the square. For two distinct high indices in a group, condition on their distinct old high indices. Averaging the two loads over  $l$  and the shear list gives the product of their two low-coordinate means, up to an error at most  $1/R$  times the product of their low-coordinate root mean squares. Indeed, let  $F_1, F_2$  be the two rows of centered old loads as functions of the low coordinate, and  $g_1, g_2$  the distinct new high indices. With normalized Fourier coefficients, character orthogonality gives

$$\text{avg}_{l M} F_1(l + M g_1) F_2(l + M g_2) = \sum_{\chi} \hat{F}_1(\chi) \hat{F}_2(\chi) \text{avg}_M \chi(M(g_1 + g_2)).$$
The trivial character contributes the product of the row means. For every other character use (10.6), then Cauchy–Schwarz and Parseval. The row means sum to zero. Thus for two distinct rows sampled by  $A, B$ , the expected product of their means is nonpositive. The expected error bound is at most  $a_v/R$ . The diagonal terms contribute  $a_v - \mu_v^2 \leq a_v$  each on average. Thus a group contributes at most  $(t_v + t_v(t_v - 1)/R)a_v \leq 2t_va_v$  on average over the low coordinate and coordinate choices. Summing gives the estimate. Fix the first choice in a prescribed ordering for which both statistics are at most four times their respective bounds. Such a choice exists by Markov’s inequality.

**Setting aside the fields at exceptional bases.** Use the exceptional-base bound to remove their incident fields from the active width calculation. At every exceptional base cut each incident active arc and keep its field as a separate shared argument at the two ends. Later summation over the argument restores the original contraction. We may pad a *cut field* with bits forced to zero. We must still count these bits in the total communication, so we will bound the total cut width over all rounds. After the cuts each group moves as a whole. On an old base arc the lane mapping is still a translation in the new coordinates. Indeed, if  $T_0$  is the linear part of the change from new to old coordinates, the old displacement  $c$  becomes  $T_0^{-1}c$ . Because neighboring  $t_v$  are comparable, a group meets a bounded number of opposite groups on each arc. Partition each source group by its intersection with the translates of the opposite groups and concatenate the fields of each intersection in increasing source order. The matching field order at the opposite end is obtained by applying the old translation. Binary trees of bounded size split and concatenate these groups of routed data at either end. At each group table use one trunk for all outgoing fields and one for all incoming fields, branching at trivalent auxiliary tables. Add zero-width reverse arcs and pad equal in- and out-deficits to degree  $d_0$  by loopless zero-width arcs. For example, at a base with a deficit one may route the deficient slots around directed three-cycles through two fresh bases, filling their remaining slots with directed two-cycles. The auxiliary scalar tables contribute one. This gives the same contracted tensor, with the cut fields as arguments.

<!-- page 46 -->

We have kept the tensor unchanged. To estimate the new loads, use a bar for the resulting layout. There is a constant  $C_0$  depending only on  $d_0$  such that

<span id="page-45-0"></span>
$$\begin{aligned} n/R \leq \bar{n} \leq C_0 n/R, \qquad & \bar{M}_1, \bar{M}_2 \leq C_0 X/\bar{n}, \\ \bar{\ell}_{\max} \leq 2R\ell_{\max}, \qquad & \bar{Y} \leq C_0 X, \\ \sum (\bar{\ell} - C_0 R x)_+^2 \leq C_0 n D^2 x^2. \qquad & \quad (10.7) \end{aligned}$$

The position-count bounds follow because each group base has a bounded number of auxiliary bases. For the load bounds, each position arising from a group has load at most  $2S_G$  because its internal fields all arise from the incidences of that group. For a nonexceptional base, averaging  $S_G$  over the lanes of any one new base gives at most  $t_v(\mu_v + x) \leq 2Rx$  by the slice bounds. All active widths vanish at the exceptional bases. This proves the estimate on  $\bar{M}_1$ . The square estimate for  $S_G - t_v\mu_v$ , with  $t_v\mu_v \leq Rx$ , bounds the positive-part tail in (10.7). It yields  $\bar{M}_2 = O(Rx)$  since  $R \geq D^2$  and  $\bar{n} \geq n/R$ . Finally  $\bar{Y} \leq \sqrt{d_0}\bar{n}\bar{M}_2$  and  $Rx = O(X/\bar{n})$ .

<span id="page-45-1"></span>10.5. Halving the load and controlling numerical errors. The last line of (10.7) bounds the sum of squared excesses of the loads after repacking. By (10.4) we can also bound the sum of squares of the weighted correction counts in terms of their total. This will let us halve X while preserving both moment bounds.

At every substitution substep, allow high corrections of weighted count at most  $\delta X$  and low corrections of weighted count at most  $\delta X$ , each over all graph blocks together. Write  $f$  for an occurrence's combined weighted count and  $F = \sum f$  for the total over the round. The last inequality of (10.4), applied at threshold  $C_0 Rx$ , and (10.7) imply

$$\bar{n} \sum f^2 \leq B_r(XF + D^2 X^2/R).$$

Indeed  $f^2 \leq 2uf + (f - u)_+^2$  with  $u = A_r C_0 R x$ , and  $\bar{n} = O(n/R)$ . In particular, the first term uses only the total weighted count  $F$ , and we can make the second term small by increasing  $R$ . The constants  $A_r, B_r$  here are independent of  $D, R, \delta$ . After the  $r$  blocks, the sum of loads is at most  $mn' + 2Y'$  by Cauchy–Schwarz on the arc widths. Hence

$$\sum \ell' \leq 2^{1-r} C_0 X + O_r(X/R + \sqrt{XF} + DX/\sqrt{R}).$$

We used  $mn \leq X$  and  $n' \leq \bar{n}$ . Choose  $r$  so that the first term is at most  $X/4$ , then  $D \geq 2A_r C_0$, then  $R$  sufficiently large, also making  $\bar{n} \leq n$ . Finally choose  $\delta > 0$  small enough, since  $F = O_r(\delta X)$ . The new loads sum to at most  $X/2$  and  $M'_1, M'_2 \leq A_r C_0 X / \bar{n} \leq D(X/2) / n'$ . This proves (10.5) with reference load  $X/2$ .

**Starting the induction and bounding the number of rounds.** To start the load induction, subdivide base self-loops by identity tables and pad to degree  $d_0$  as above. Carry the open fields as table arguments at every step. Let  $\kappa_0 = .25$  and  $w = 2^{\lfloor \kappa_0 \log h \rfloor}$ . Bundle the replicas at a base in groups varying over the bottom  $\log w$  bits. Their within-group XOR displacements are just permutations of the arguments of the group table. Each such group gives one position. Its initial internal load is at most  $O(w)$  once  $h$  is large compared with the fixed  $m$ . Taking  $C_S$  sufficiently large makes (10.5) hold.

Fix  $\gamma = .002$ . In a round, the number of consumed high bits is bounded, base counts and maximum loads grow by at most constant factors, and the number of earlier tables and fields contributing to any particular new position, counted with multiplicity, is bounded. These constants are structural, as in (10.4) and (10.7). Choose  $0 < a < .001$  small enough that the product of any of these growth factors through  $a\log h$  rounds is less than  $h^\gamma$  with a fixed power of slack. With the leading  $\log U_0$  lane bits initially high, we consequently have, throughout,

$$H_{\text{hi}} \geq h^{\beta-\gamma}, \quad \#\{\text{bases in graph block } i\} \leq s_i h^{\gamma}, \quad \ell_{\text{max}} \leq h^{\kappa_0+\gamma}.$$

<!-- page 47 -->

In particular all required high bits exist. There are  $O(S/w)$  positions, and the expression for a table at one position has at most  $h^\gamma$  nodes when expanded back to initial positions. A node here stores a local contraction or field operation, without expansion into its bit assignments. For the cut fields use the fixed padding length  $\lceil h^{\kappa_0+\gamma} \rceil$ . Only  $O(1/H_{\text{hi}})$  of the bases are exceptional per round. Their degrees are bounded, hence the total length of all such fields through the  $N$  rounds is at most

<span id="page-46-0"></span>
$$O(N(S/w)h^{-\beta+\gamma}h^{\kappa_0+\gamma}) \leq Sh^{-.03}. \quad (10.8)$$

**Keeping both precisions in the full contraction.** Repacking preserves ternary entries. It only takes products and introduces routing tables. At a substitution fix the histograms, select the placement and perform the local sums. Each involves boundedly many fields of length  $O(h^{\kappa_0+\gamma})$  and ternary maps, giving integers of magnitude at most  $2^{O(h^{\kappa_0+\gamma})}$ . A table  $T$  with these integer entries has the exact expansion

$$T = \sum_{d \geq 0} 2^d T_d, \qquad T_d(v) = \operatorname{sgn}(T(v)) \operatorname{bit}_d(|T(v)|).$$

The entry bound makes  $\lceil h^{.3} \rceil$  levels sufficient. Expanding the surrounding contraction uses one level for the entire table in each summand and transfers that level to the outer exponent. This restores ternary tables at every position, including after the final substitution.

For the error calculation apply Lemma 9.2 at the current reference load  $X$ , with requested exponent  $2z$ . We need to bound the multiplicities in that lemma and the size of the full integer contraction in which the substitutions occur. At every substep, the total internal width, the total width of the demands opened at both ends, and the total template scale are all  $O(X)$ . This uses bounded incidence throughout the fixed sequence of blocks and the initial bound  $mn \leq X$  for additive overheads. A cut wire contributes only its padded width to the logarithmic path count, which is  $o(X_*)$  in aggregate by (10.8) and  $a < .001$ . External signed sums also add  $o(X_*)$  per output entry. Including the earlier substitutions, each path uses  $V^{o(1)}$  exterior bits and  $O(S/w)$  histograms or levels of  $O(\log h)$  bits at each of  $O(\log h)$  substeps. The settings thus require  $o(X_*)$  bits per path. Given such choices all placements, cuts and reports are determined. After opening the demands, the sum of the absolute integer path weights per output entry is therefore  $2^{O(X)}$  uniformly. Choose a common constant  $b \geq 2c_z$  for this bound and for the sum of block multiplicities in Lemma 9.2. The constant  $b$  is independent of the accuracy and  $m$ , which we choose next. The threshold for  $h$  may depend on both. A corrected template has multiplicity  $m/\mathfrak{d}$ . Use the weighted cutoff of Lemma 9.2 with weight  $\mathfrak{d}$  per copy. Each corrected template thus counts as  $m$ , with a limit of  $\delta X$  for each class of corrections. Then choose the required accuracies and, last, a sufficiently large common multiple  $m$  in Lemma 5.10. Estimating errors in the full expression at each substep avoids any further multiplication of errors from earlier rounds.

The absolute errors sum to  $O(\log h)2^{-2z} \leq 2^{-z}$  since  $z \geq h$ , and the divisible errors sum to a multiple of  $2^z$ . Each updated exponent after substitution and before digit expansion is  $O(S)$  by Lemma 9.2, and the digit choices can then add at most  $O((S/w)h^{.3})$ , giving  $|j'| \leq Sh$ . Finally the active fields have total width at most  $X_*$ . Together with cut fields, histories and exterior sums this leaves at most  $2^{X_*+o(X_*)}$  summation paths. We now turn this expansion into tasks with bounded communication. The records must determine the contractions without introducing extra witnesses for any surviving term.

10.6. Dividing the computation into bounded tasks. Following [32, Lemma 13.3], use ordered lists to verify the contraction. We must also check two correction counts and digit levels. The task connections and message lengths must be set before any task reads the lanes. For example, a choice between the two placements depends on the energies summed over all

<!-- page 48 -->

graph blocks. The reports supply these totals in advance. We now explain who checks each report and why an incorrect report contributes zero.

**Checking aggregate loads.** Given unweighted layouts and grouping decisions, use the representative slot lists above and intersect the translated groups in repacking. Computing  $t_v$  needs only bounded-radius neighborhoods since  $\mu_u \leq Dx$ . At each base fix a high index. Its cost of low indices moves by a known XOR translation to a single coset, including at the shear  $(g, l) \mapsto (Ag + B, l + Mg)$ . Several cosets can reach one destination. Their order is fixed even when widths depend on the lane.

For each base report load sums and squared sums. For *every* candidate transform report slice sums and sums of squared centered group loads. There are  $O(h^{2\beta} \log h)$  candidates since  $H_{\text{hi}} \leq U_0$ . Report also the energies of both placements, the two weighted correction counts separately, population counts, histogram and level contributions to exponents, and total widths per arc bundle. Use these data to choose the first passing transform, determine the exceptional bases, choose the better placement with fixed tie breaking, and enforce the load, truncation and exponent tests. Clear denominators for the comparisons, fixing rational tolerances and rounding rules. All public aggregates fit in  $O(h)$  bits.

The setting  $\xi$  gives each  $W_i$  and the totals or maxima per graph block for each quantity aggregated across blocks. These determine the global checks and  $j'$  given  $j(\eta)$ . With basic numbers of reports per block per phase,  $O(\log h)$  phases and  $V^{o(1)}$  graph blocks this takes  $V^{o(1)}$  bits and work. Local settings  $\tau_i$  give the base reports. Check aggregation against  $\xi$  and issue headers, ports, lengths, work caps and interval assignments. There are  $O(s_i h^\gamma)$  bases per phase. High indices, ancestor lists and candidate transforms all have basic size, so the description length and the work are both  $s_i h^{O(1)}$  with basic power.

**Reconstructing the local tables.** At each position store its table as a tree. Leaves denote groups of  $w$  original replicas with bottom-bit displacements. Internal nodes specify operations, ordered children, widths, slices, ties, summed fields, roles, histograms and digit levels as applicable. A cut exposes its padded argument and zero constraint. Inherited arguments follow subtree order. The  $O(h^\gamma)$  nodes each need polylog  $h$  lane-dependent bits by using local references, polynomial widths and fixed motif types.

Use tasks on low cosets, combined into base tasks as necessary. In a bounded number of phases per substep read old width arrays, compute demands, guess each histogram once and check its counts. Scan the bundles for a shrink and the port sets for restoration, sending widths and role descriptions to the new positions. For subdivisions use common origins at both ends. Gather old trees at the specified placements and the new role data to build the new trees, guessing each digit level once. Check each public report against the corresponding local calculation. Insert report-based decisions into subsequent headers. Send arrays in the prescribed XOR order, with canonical encoding, padding and all copies checked at their source. Allow  $O(h^{2\gamma} \text{ polylog } h)$  bits per record including trees, and  $O(h^{4\gamma} \text{ polylog } h)$  work per position even for quadratic scans and joins.

For mixing, scan once per transform using indexed access and a polynomial basis for binary field arithmetic. This adds  $O(h^{2\beta} \text{ polylog } h)$  work per lane. For  $L$  lanes at  $v$ , verify

$$L \sum_G (S_G - t_v \mu_v)^2 = L \sum_G S_G^2 - t_v \Big(\sum_x \ell_x\Big)^2$$

by using  $L/t_v$  groups with  $\sum_G S_G = L\mu_v$ . Multiplication by the common lane count  $L$  clears the denominator from the mean before the public procedure adds the reports. Such local calculations fit in  $O(\log h)$ -bit words since  $L \leq H = h^K$  and loads are polynomially bounded. Leave comparisons with  $X/n$  and other global  $O(h)$ -bit tests to the public procedure.

<!-- page 49 -->

Evaluating the contraction. Use an evaluation task per final base. Send one string per active base arc in source lane order. Parse it by translation and the checked widths, testing the total at both ends. On each cut base arc send one message per old high index containing the padded cut fields over the low coset in source order. The two translated cosets have fixed final bases, so each such message needs two ports even if both go to one task. The ancestor and high-index bounds give only a basic number per final base. Each open interval of Q bits comprises the groups of w replicas in one initial low coset. Hence all intervals at an initial base with that high index go together to one task.

Query the dictionary once per position with the tree, ordered argument layout, original leaf tables and actual active, cut and open bits. Headers supply original descriptors and coordinate maps. For varying tables generate the  $w$  bounded-valence tables per leaf from the descriptors. For uniform tables supply a single constant-size table per leaf in the header. The key records it once, with a flag instructing the dictionary to use it for all  $w$  replicas. Expanding the table  $w$  times in the key would already take on the order of  $w$  steps per position. There are  $O(h^\gamma)$  leaves and field occurrences, each using  $O(h^{\kappa_0+\gamma})$  bits. With tree and delimiters each key fits in  $h^8$  bits. Precompute the ternary answers by finite contractions and digit extractions, assigning zero to malformed keys. The common dictionary uses  $2^{O(h^8)} = V^{o(1)}$  bits. Once the task has assembled its key, it sends the key to the dictionary one bit per step. It rejects a zero answer and otherwise returns the sign. With uniform tables the work apart from input bits is  $O(h^{4\gamma} \text{ polylog } h)$  per position plus basic work per task. Precompute interval endpoints and stream the input bits to their places in polylogarithmic time per bit per endpoint.

Multiplicity, work and message lengths. Given the exterior setting, fixing histograms and digit levels determines all reports and records including padding. Conversely, on accepting paths the checks force these values in order, from means to group sizes, motif choices to energy comparisons and widths to parsed words. Each surviving nonzero assignment therefore has a unique extension with its sign. Absorbed selector sums are evaluated inside the tables. This proves the claimed path bound.

Including canonical padding, the metadata work and traffic at graph block i, except for generating replica-dependent truth tables, are at most

$$s_i h^{O(1)} + O\left((\log h) s_i h^\gamma (H/w) (h^{2\beta} + h^{4\gamma}) \text{ polylog} h\right) \leq S_i h^{-0.07}.$$

The first term sums the additional work and traffic over tasks and bases. It is absorbed by taking  $K$  large. In the second term the power of  $h$  relative to  $S_i$  is  $\gamma - \kappa_0 + \max(2\beta, 4\gamma) = -0.148$  before logarithms. Count each shared string once in  $W_i$ . The active widths sum to at most  $X_*$ , the padded cut widths sum to at most  $Sh^{-0.03}$ , and hence  $\sum_i W_i \leq X_* + Sh^{-0.01}$ . In the uniform-table case, reading the open legs and both ends of all messages gives total work of the graph block

$$(F_i + W_i + S_i h^{-0.04}) \text{ polylog } h.$$

For varying tables, generating the individual leaf truth tables takes a basic polynomial in  $h$  per position. All cases use at most  $H h^{O(1)}$  work per task and  $S_i h^{O(1)}$  work and traffic per graph block. Headers and the number of ports per task have basic size.

The allowed work must be determined before the tasks receive their inputs. Set each cap using the work to process the header, number of positions, table rule, and specified input lengths, including one step to read each input bit. Round bounds with slack. The global checks enforce the caps on every  $W_i$ , on  $\sum_i W_i$ , and on  $|j'|$ . The public procedure for block  $i$  enforces the bounds for that graph block given its  $W_i$ , including sums of task caps. It checks that  $W_i$  equals the sum of the listed internal message lengths, counting each shared string once. Use unique encodings, zero unused fields and reject an overlong list before allocating it. These

<!-- page 50 -->

bounds consequently hold for the issued plans even on inputs on which tasks later reject. A task exceeding its cap rejects. All graph blocks use the same procedures and bounded-step task code. Apart from the input graph descriptions, all the advice is common parameter data, comprising the dictionary, motif data, shear lists and binary-field representations in V o(1) bits. This completes the proof of Lemma 10.1.

10.7. Matching and sorting the records. To verify the computations we will sort records of memory accesses. We will also need to assign the active inputs of a partially used permutation to distinct positions in a shorter list. For this second operation we use the following sparse matching result of [32, Lemma 10.2], with m targets and n candidate slots.

<span id="page-49-2"></span>**Lemma 10.2** (Linear-time sparse compaction). *Fix  $C \geq 1$ . For all positive integers  $m, n$  with  $n \leq Cm$  there is a bipartite graph on  $n$  inputs and  $m$  outputs, with degrees bounded in terms of  $C$  alone. Given any subset of at most  $\lceil m/2 \rceil$  active inputs, a deterministic algorithm finds a matching of all of them to distinct output neighbors in  $O_C(m)$  word operations. The graph is given by its adjacency lists and may be fixed as advice at each size.*

To sort longer lists we use the columnsort construction of Leighton [25, Section 2 of the MIT report] in the form of [32, Lemma 14.2], taking N as the base length. The record count includes fixed permutations, since each recursive pass there rearranges at most a constant times its padded volume.

<span id="page-49-1"></span>**Lemma 10.3** (Lifting a short sorter). *Let  $N \geq 16$  be a power of two. Given a device that stably sorts  $N$  records, one can stably sort any list of length  $L \geq N$  by fixed permutations, sentinel padding, and calls to that device. For absolute constants  $C, C_0$ , the total number of input positions in the calls and in the fixed permutations is at most*

$$CL(1 + \log(L) / \log N)^{C_0}.$$

*If  $L \leq N^c$  for a fixed  $c$ , the circuit has a bounded number of layers of calls and  $O_c(1 + L/N)$  calls in total. Compare equal keys at every stage by the record's original position.*

## 11. Reducing compression to exact permutation calls

<span id="page-49-0"></span>Lemma 10.1 replaces a tensor contraction by short computations on words of  $O(\log h)$  bits. To implement those computations inside the accelerated circuit, we verify their traces in packets of  $\Theta(h/\log h)$  records. Each packet fits in one word of the larger verifier. This keeps the overhead polylogarithmic and lets exact tagged permutations perform the sorting needed to check memory accesses.

We use the *tagged permutation* of [32, Definition 8.1]. A tagged permutation rearranges a list of words according to an address attached to each output. For positive integers  $g, w$ , let  $n = 2^g$ . The tensor  $\text{Tag}(g, w)$  has words of  $w$  bits each, with  $n$  input words,  $n$  output words and  $g$  address bits at each output. Its entry is one if the addresses form a permutation of  $0, \dots, n-1$  and each output equals the input at its address. All other entries vanish. A switchable call has one further index. At flag one it gives this tensor. At flag zero it fixes all data words to zero and the addresses to the identity permutation. We call  $g$  the *height* of a call and  $nw$  its *volume*. With the addresses given, the tensor just checks the input and output words. It can also serve as a sorting device by checking that the outputs are in order and breaking ties by input address.

**Stages and their descriptors.** To repeat the reduction we need its output to have the same block structure and short description as its input. A *stage* represents a tensor on the original pins of the  $T$  elementary factors. It is a sum over descriptors  $\theta$ , each carrying an integer exponent  $|j(\theta)| \leq V^3$  and scalar  $2^{j(\theta)}$ . A summand is a product of identical configurable blocks,

<!-- page 51 -->

each accommodating b elementary factors with all P pins per elementary factor, where b divides T. A descriptor assigns elementary factors to block slots by a permutation and supplies binary settings. The descriptor length, total settings length, and Boolean circuit size for checking the descriptor and computing its exponent, settings and permutation of the T elementary factor labels are V o(1). Blocks have no connections to one another. Their common hardware is independent of the descriptor. In a trivalent stage it uses the trivalent integer tables of the acceleration theorem. A tag stage may in addition use the tagged permutation tensors Tag(g, w), with the switchable version allowed when specified. The size includes incidences at pins and at permutation calls. The rail pins remain open tensor indices in this construction. Block counts and numbers of elementary factor slots per block are powers of two.

Set  $g_0 = h - (A + 10) \log h$  and  $n_0 = 2^{g_0} = P/h^{10}$ . Thus  $g_0 \sim h$ , but even one padded call per elementary factor uses only  $Tn_0 = e/h^{10}$  word positions in total. For the tagged permutations of Section 13 set  $w(g) = [g^{1+\kappa}]$ , where  $\kappa$  can be chosen arbitrarily small, independently of the bundling exponent  $\kappa_0 = 1/4$  in Section 10.5.

<span id="page-50-2"></span>For the descent using exact contractions over a finite field see [32, Proposition 14.1]. Here Lemma 10.1 bounds the change in the contraction and we keep the permutation calls exact.

**Lemma 11.1** (One compression step). *Assume there is a modular  $k$ -flat and no modular  $(k+1)$ -flat. Let  $a$  be the exponent of Lemma 10.1 and fix  $0 < \kappa < 1$ . Take  $K$  sufficiently large, independently of  $A$ . Suppose a trivalent stage has size at most  $Y$ , where  $e \leq Y \leq V^{1.1}$  and  $\log b = O((\log h)^2)$ . Put  $D = Yh^{-a} + e$ . There is a tag stage of size*

<span id="page-50-1"></span>
$$Dh^\kappa(\log h)^{O(1)}$$

using only nonswitchable Tag(g0, w(g0)) calls. The number of elementary factors per block grows by at most a polynomial in h. Entrywise the change in the represented tensor is an integer multiple of 2 2048E plus an error of magnitude at most 2 −2048E.

*Proof.* We first implement a computation on  $O(h)$ -bit words using exact permutation calls. We can then check many steps of a task at once by packing their  $O(\log h)$ -bit records into one of the larger words.

**Exact verification with tagged permutations.** A bounded-step signed random-access program with  $O(h)$ -bit words and a limit of  $L \leq V^3$  word steps can be implemented by a trivalent network with  $\text{Tag}(g_0, g_0)$  calls, of total size

$$(11.1) \quad O((L + n_0)h(\log h)^{O(1)}).$$

Include program, advice and inputs in  $L$ . Use the chronological trace check of Section 9, with guesses of whole words, all signs, instruction fetches and prescribed padding. Local word operations take  $h(\log h)^{O(1)}$  trivalent gates, using successive controlled shifts for variable offsets. Lemma 10.3 sorts the  $O(L)$  memory records in bounded layers with  $O(1 + L/n_0)$  short sorts since  $\log(2+L)/\log n_0 = O(1)$ . Pad shorter lists. For each short sort, guess source tags and use them in common for the  $O(1)$  fields of  $g_0$  bits per record. Check order with original positions and distinct padding, resolving any remaining ties by local source position. This forces every tag, uses  $O(n_0 h)$  gates per short sort and leaves one trace per computation path with the correct sign.

**Packing short steps.** A direct application would use about  $h$  gates per task step. Instead, for a task of cap  $L' \leq h^{O(1)}$  including input bits, given its inputs packed consecutively the large-word verifier uses

<span id="page-50-0"></span>
$$(11.2) \quad O((1 + L'/h)(\log h)^{O(1)})$$

<!-- page 52 -->

word operations with at most  $V^{1/2}$  bits of common tables. Use  $O(L')$  records with at most one memory access each. Instruction, registers, time, address, values, guesses and signs fit in  $O(\log h)$  bits. Initialize inputs in order. After the task assembles a dictionary key, record the query in consecutive steps, starting with a marker and length, followed by one read per key bit and then the answer. The memory check below verifies the bits read from the assembled key. Guess packets of  $t = \Theta(h/ \log h)$  records for a power of two  $t$ , using at most  $h/100$  bits per packet with canonical padding. Check transitions and input initialization from neighboring packets and corresponding input bits. Two packets also cover any query starting in the first since  $h^8 + O(1) < t$  eventually. Use the common dictionary answers and accumulate sign parity.

For the memory check pad to a power of two at least  $t$ , sort by address and time, then check adjacent records. At each layer of Batcher’s bitonic network [5] each partner differs by one fixed index bit. A bit among the lowest  $\log t$  bits pairs records within one packet. A higher bit pairs the packet with the one obtained by flipping that address bit. The layer and packet indices fix all comparison directions. Thus all these checks and operations use common tables with keys below  $h/4$  bits and outputs of  $O(h)$  bits, meeting the size bound. There are  $O((\log h)^2)$  layers and  $O(1 + L'/t)$  packets, proving (11.2). The entire verification after guessing the trace is deterministic.

**Compressing a group of blocks.** Combine  $H$  old blocks into each of  $I_s = T/(bH)$  graph blocks, taking one identical block per lane. Here  $H = h^K$  and  $\log T = (\log h)^4$  ensure divisibility for all large  $h$ . The resulting lane displacement on every bundled connection is zero. Settings pins may be assigned different values in different lanes. As upper bound on the number of base vertices per graph block use  $s = \lceil Y/(I_s H) \rceil$ , and put  $S_i = Hs$ ,  $S = I_s S_i$ . Then

$$S = Y + O(T) \leq V^{1.2}, \quad s \geq bP \geq V^{.9}, \quad \sum F_i \leq e + V^{o(1)},$$
where  $F_i$  counts the open legs, including settings. The base tables are uniform across lanes. In Lemma 10.1 the exterior setting is the old descriptor. Its linear action fixes settings pins and permutes elementary factor labels, so that each output entry selects one input entry.

With  $X_0 = C_S S$ , take

$$N = \max\{1, \min([\lfloor a \log h \rfloor, \lfloor \log(X_0/e) \rfloor])\}, \quad X_* = X_0/2^N, \quad z = 2048E.$$
If the first cutoff is smaller,  $X_* = \Theta(Yh^{-a})$ . If the second is smaller,  $X_* = \Theta(e)$ . Rounding  $N$  up to one when necessary changes  $X_*$  by at most a factor of two. Thus  $X_* = \Theta(D)$ , so  $z$  is within the allowed precision for a sufficiently large fixed  $c_z$ . Lemma 10.1 thus gives the two error bounds in the statement. The remaining operations preserve the compressed sum exactly. Append the verified global setting  $\xi$  to the old descriptor  $\theta$ . The pair  $(j(\theta), \xi)$  determines the new exponent  $|j'| \leq Sh \leq V^3$  and graph-block message length bounds  $W_i$ , with

$$\sum W_i = O(D), \quad W_i \leq S_i h^{O(1)}.$$

The remaining choices  $\tau_i$  of public settings are local to the graph blocks, hence their sums can be performed inside each graph block.

In a large-word program at graph block  $i$  guess  $\tau_i$ , check it and generate the plans. Guess each message once and copy to both ports. Distribute the inputs and headers, check each task by (11.2) and multiply the signs, requiring canonical padding. Store the  $H$  bits per base pin consecutively in lane order. By the interval property, packing takes  $O((W_i + F_i)/h)$  operations plus constant work per endpoint, using shifts and masks even at unaligned ends. The base description, public procedure, endpoints and startups require  $s$  times a basic polynomial in word operations. Initializing common tables and advice takes  $O(V^6)$  operations. Taking  $K$ 

<!-- page 53 -->

sufficiently large absorbs both in  $S_i h^{-1-.04}$  since  $s = S_i/h^K$  and  $S_i \geq V.^9$ . Thus the uniform table work estimate allows the following cap, rejecting invalid or overlong computations,

$$(11.3) \quad L_i = O\left(\frac{F_i + W_i + S_i h^{-.04}}{h} (\log h)^{O(1)}\right).$$
<span id="page-52-1"></span>**Uniform block sizes.** The work limits  $L_i$  can vary greatly. Padding all blocks to the largest limit could erase the reduction in work. We group blocks so that one program of fixed size suffices for every group. Round the caps in (11.3) using the bounds in the global setting. They sum to at most  $L_{\text{tot}} = (D/h)(\log h)^{O(1)}$ , since  $a < .001$ . Each is at most  $(L_{\text{tot}}/I_s)h^{O(1)}$  by  $S_i = S/I_s$  and  $D \geq Yh^{-a}$ . Choose a power of two  $d_b = h^{O(1)}$  dominating this ratio, common to all descriptors. It divides  $I_s$  for large  $h$ . Sort the graph blocks by decreasing cap and assign successive graph blocks to the  $I_s/d_b$  blocks in cyclic order. For any such block, the sum after its first entry is bounded by the sum of the averages of the preceding groups of  $I_s/d_b$  entries in the sorted list. Each preceding group has that many entries, so the sum of their averages is at most  $d_b L_{\text{tot}}/I_s$ . The whole cap is therefore at most

$$\max_i L_i + \frac{d_b}{I_s} L_{\text{tot}} \leq \frac{2d_b}{I_s} L_{\text{tot}}.$$

Only the global setting and the old descriptor are needed for this rearrangement. Sorting  $V^{o(1)}$  cap records, assigning the  $T$  elementary factor labels, and supplying the configuration data still takes  $V^{o(1)}$ .

Each new block runs its listed programs for the graph blocks sequentially, using the same fixed packed layout of inputs, program and advice and the same hardware for the combined cap. Separate address ranges for the graph blocks require only  $O(h)$ -bit addresses. The number of elementary factors in the block increases by  $Hd_b = h^{O(1)}$ . By (11.1) the aggregate size with address length  $g_0$  is at most

$$O\left((L_{\text{tot}} + Tn_0)h(\log h)^{O(1)}\right) = D(\log h)^{O(1)},$$

since  $Tn_0 = e/h^{10}$ . Expand each data word to  $w(g_0)$  by fixing all extra bits to zero on both sides of the call. The size increases by a factor  $O(h^k)$ , as asserted.  $\square$ 

We have reduced the size of the program by using exact permutation calls. Expanding a call of height  $g_0$  directly into a sorting network could undo this reduction. We next use cube exclusion to shorten the addresses.

## 12. Local distance tests for permutation routing

<span id="page-52-0"></span>Splitting a permutation into smaller ones shortens the addresses, but a word may now have to travel many times. We will install additional links, called *probes*, only when the change they force in the proposed distances reduces our routing bound by more than the extra length allowed for padding on these links. The basic observation is Euclidean. If  $u$  is a displacement of length at most one and  $\alpha$  is a unit vector, then

$$\|M\alpha + u\| - M = \langle u, \alpha \rangle + O(M^{-1}).$$

Thus a long segment measures a short displacement in a specified direction. If many consecutive displacements have large positive components in the same direction, a link of length one between the endpoints forces at least one of those components to decrease.

We adapt the geometric part of the argument of [32, Sections 9.1–9.5]. Its exact finite-field routing theorem does not apply to our comparison. The layout, probe rule and parts of the exposition follow that work. We give the changes required in the distance tests here and the changes to the tensor identities in Section 13.

<!-- page 54 -->

<span id="page-53-0"></span>

*[Diagram: four vertical columns, each with a center point at height 0 and end points at heights $+Me_j$ and $-Me_j$ (a bracket labeled $2M$ spans the total height), solid links joining each center to both ends; a dashed horizontal link joins the centers of the first two columns, and a dashed horizontal link joins the top ends of the last two columns; the columns are labeled "columns".]*

Figure 2. One coordinate direction, with selected links shown. Each solid column joins opposite ends through its center. A tile joins the same two columns in every layer. A probe joins two centers. The dashed links have scale t, length one and a padding term. Their ends may be separated in a local test. To bound a discarded term in Section 13.2, we place each layer at one point, so these wires have value zero. Fixed joins of length zero are omitted.

**Columns and links for a permutation.** Set  $n = 2^g$ ,  $w = w(g) = \lceil g^{1+\kappa} \rceil$ ,  $R = nw$ ,  $0 < \kappa < 1$ . Take rational  $1 < p_0 < 1 + \kappa/2$  and  $t = 2^{-W}$  with  $W$  a sufficiently large integer and  $Wp_0$  integral. For a permutation of  $n$  words, use the layout of [32, Section 9.2], with  $g, p_0$  in place of  $h, p$ . By Lemma 9.4 there, with scale one and  $d = 1/t$ , the words follow  $N = 18(d - 1) + 1$  successive stages. Each stage consists of groups with input and output lists of equal length  $2^{tg+O_W(1)}$ , at most  $C_W n$  positions on either side in total. Each word uses one matched input-output pair (a *tile*) per stage. Tiles in a stage have distinct inputs and outputs. The lists and identifications between stages, including those with the external lists at the two boundaries, are fixed. Given the tags, one can compute the tiles in  $O(n)$  operations on  $O(g)$ -bit words with  $O(n)$  words of advice.

Each position has a column, with a point in each layer 0,  $\pm M e_j$  ( $1 \leq j \leq k$ ), where  $M$  will be a large integer. Opposite ends on one axis form a *catalyst* pair. We adjoin identity wires between them to the target. Later, inserting these identities along the original rails will let us subtract their known lengths (Section 14). Call the point in layer zero the center. The bounded-degree core graph consists of

- • links in each column from the center to each end of length  $M$ , and between ends on different axes of length  $\lceil \sqrt{2M} \rceil$ ,
- • links at each layer along tiles of length one, along fixed identifications of length zero, and along fixed joins of length zero from outputs to inputs within a group.

For any fixed  $\delta > 0$ , take the joins from the sampler of [32, Section 9.2, item 2], meeting every pair of subsets of relative size at least  $\delta$  on opposite lists. A probe selection adds a matching of length-one links between input and output centers within groups.

We bound the weighted wire length, including a term for padding. For now divide by the volume  $R = nw$  of one permutation. Count  $b\lambda/R$  for  $b$  bits on a link of length  $\lambda$ . For each tile link and probe, both of scale  $t$ , we add a *padding term*  $t^{p_0}/n$  on installation. This bounds the contribution of the unused part of the last word sent along that link. There are  $nN$  tiles and  $1 + 2k$  layers. The padding terms for the core sum to  $(1 + 2k)Nt^{p_0} \leq 1$ . For these links use distinct slots, grouped by stage, group, layer and round of installation, with  $O(2^{tg})$  slots per group. Reserve separate slots for successive rounds of probe selection, up to a fixed number of rounds. Every other link has scale zero with two fixed slots and no padding term. The slots are fixed before reading the tags. In Figure 2 the dashed links join points in the same layer. Later we shall identify all the points of each layer to estimate the spectral value of a term.

<!-- page 55 -->

**Local distance constraints.** A *demand pair* is a pair of points between which we may need to send bits. We keep a list of such pairs, with a prescribed core route of length  $a_i$  for pair  $i$ . Each word has its data pair of external centers with route of length  $N$  through the corresponding tile centers. Each tile  $b \rightarrow c$  gives  $2k$  further pairs from the center of  $b$  to an end  $M\alpha$  of  $c$ ,  $\alpha = \pm e_j$ , with a route of length  $M + 1$ . Call these the *signed tile pairs*. Their distances will measure the components of the displacement from  $b$  to  $c$  in the  $2k$  signed directions. All occurrences count separately. Put  $T_0 = t^2$ ,  $H_0 = [32k/T_0]$ . Choose  $4kH_0\delta C_W < T_0^2/(8k)$ . At each point take a ball in the undirected core of fixed hop radius independent of  $M$ . Choose the radius so that for each data path the ball at its first center contains every column along the path. Require the same for each chain of  $H_0$  distinct tiles linked by joins.

For each pair propose a distance  $0 \leq x_i \leq a_i$ . Require on each ball a modular spectral metric over  $\mathbf{Q}$  realizing those distances and catalyst distances  $2M$ , with core links and any tested probes bounded by their lengths. Test precisely the pairs with both ends in the ball. Each ball may use its own metric, but the proposed distances are common to all balls. For a given metric take the largest absolute error in an equality or positive violation of an upper bound. The ball's *discrepancy* is the minimum of this quantity over the metrics, allowing zero scale. The infimum is attained since the zero metric gives a bound and the sum of wire distances on a core spanning tree bounds the scale by restriction to the diagonal. Use compactness of the normalized modular spectrum and the zero metric on singletons. Call a sequence *consistent* if the discrepancies summed over roots and divided by  $n$  tend to zero as  $g \rightarrow \infty$ . For *core consistency* we test only the core links, without probes. This mean is uniformly Lipschitz for  $\|x\|^2 = \langle x, x \rangle$ ,  $\langle x, y \rangle = n^{-1} \sum_i x_i y_i$ , by bounded overlap and the maximum-norm Lipschitz bound one on each ball. Fixed tolerances with slack need only finite tables on nets of finitely many ball formats. Their use as advice requires no decision algorithm for modular monotonicity.

The routing argument uses a convex function f of the proposed distances with weight s. When f is too large, we seek probes that force a change in every consistent array. At s = 1 we also test the mean distance of the data pairs.

The Bregman divergence measures the change in f beyond its linear approximation at the initial distances. The following result shows that a multiple of this divergence strictly exceeds the sum of the padding terms for the probes. In Section 13 we use this strict inequality to decrease the potential in the estimate for route lengths. We verify the condition in [32, Proposition 9.3, (9.2)] for the modular construction. See also Section 9.5 there.

<span id="page-54-0"></span>Theorem 12.1 (Distance changes forced by probes). Assume a modular k-flat exists and a modular (k + 1)-flat does not. For M sufficiently large set

$$v_i = (x_i - M)_+ \quad (i \text{ a signed tile pair}), \quad f(x) = c_0 \|x\|^2 + \frac{W^{-4}}{nN} \sum_i (v_i/T_0)^2,$$

where  $c_0 > 0$  is rational and small enough that the first term is at most  $W^{-4}$  throughout the box. At fixed rational  $0 < s \leq 1$  the excess is  $f(x) - j(s)$ , where  $j(s) = W^{-2} \min(s^{-1}, t^{-8})$ . At  $s = 1$  take the larger of  $f(x) - j(1)$  and the mean data distance minus one. On the  $g^{-2}$  grid one can select probes with total padding term  $P$  such that, along any core-consistent sequence of grid arrays with strictly positive lower limit of the excess and any sequence  $x'$  consistent with those probes,

<span id="page-54-1"></span>
$$(12.1) \quad \liminf_{a \rightarrow \infty} \left[ \frac{s}{2} \mathcal{D}_f(x', x) - P \right] > 0, \quad \mathcal{D}_f(y, x) = f(y) - f(x) - \langle \nabla f(x), y - x \rangle.$$

Here the gradient uses the normalized inner product above. Selection takes O(n polylog g) advised operations on O(g)-bit words.

<!-- page 56 -->

*Proof. Coordinates on a path or chain.* The common coordinates in [32, Lemma 9.5, p. 43] come from successive splittings of parallel sets of lines in a limit space (Bridson–Haefliger Theorem II.2.14, cited there). The proof requires only extension to complete geodesic CAT(0) spaces, exclusion of a unit  $(k + 1)$ -cube even in a pointed limit, and compactness for a fixed bounded ball pattern. Proposition 5.7 gives the first two properties, since rescaling preserves modularity, and the tree bound above gives the third. Take  $\eta = T_0/(100k)$ . For sufficiently large  $M$ , on a path or chain in a ball of sufficiently small discrepancy, the lemma gives points  $z_b \in \mathbb{R}^k$  for its columns in a single coordinate system. In this configuration the two sides of every join or fixed identification coincide. On a data path the distance between the two assigned endpoints differs from the proposed distance by at most  $\eta$ . On a chain a tested probe joining the endpoints bounds their assigned distance by  $1 + \eta$ . For the signed pair of a tile  $b \rightarrow c$  in direction  $\alpha$  we have

$$|v_i - \langle z_c - z_b, \alpha \rangle_+| \leq \eta.$$
The coordinate system may depend on the path or chain.

*Finding a positive proportion of large displacements.* We give the counting argument of [32, Sections 9.4–9.5] with  $T_0, H_0$  in place of  $T, H$ . Positive limiting excess forces  $s \sum_i \text{signed}(v_i/T_0)^2 \geq nN$  eventually. Indeed, for  $s < t^8$  the bound  $v_i \leq 1$  gives  $f(x) \leq W^{-4}(1 + 2k/T_0^2) < j(s)$ . For  $s \geq t^8$  failure of the claimed inequality gives  $sf(x) \leq 2W^{-4} < sj(s)$ . At  $s = 1$ , suppose again that the claimed inequality fails. We must also rule out excess coming from the mean data distance. The squared length of a displacement is the sum of the squares of its positive components along the  $2k$  signed axes. Its length is therefore at most  $(\sum_{\text{on tile}} v_i^2)^{1/2} + \sqrt{2k\eta}$ . Sum along the paths, omitting the  $o(n)$  bad roots whose data distances are at most  $N$ . Each tile occurs on one path, so Cauchy–Schwarz bounds the mean data distance by  $\eta + N(T_0 + \sqrt{2k\eta}) + o(1) < 1$  in this case.

Mark each eligible tile by one signed direction with  $s(v_i/T_0)^2 \geq 1/(4k)$ , breaking ties deterministically. Unmarked tiles contribute at most  $nN/2$  to the weighted sum, and a marked tile contributes at most  $2k/T_0^2$ . Hence at least  $T_0^2 nN/(4k)$  tiles are marked. Within each group take a maximal collection of tile-disjoint chains of  $H_0$  tiles with a common mark, using joins between successive tiles. Bounded degree and fixed chain length allow a greedy linear scan.

For the sampler estimate of [32, Section 9.5], let  $a = \lceil \delta l \rceil$  for a group of list length  $l$ . If  $2H_0 a$  unused tiles had the same mark, partition them into  $H_0$  sets of  $2a$ . Starting from the first set, at least  $a$  tiles of each successive set are reachable. Indeed, the joins from  $a$  distinct outputs miss fewer than  $a$  of the next inputs by the sampler property. This gives a further chain. Summing over the  $2k$  marks and all groups leaves at most  $4kH_0 \delta C_W n N + o(n)$  unused marks, since the minimum list length tends to infinity. Our choice of  $\delta$  thus gives  $\Omega(n)$  chains.

*The decrease forced by the probes.* Install a probe between the endpoints of each chain. In the new array  $x'$ , all but  $o(n)$  of these chains admit the coordinate description above, since their starting centers are distinct. On each such chain some marked  $v_i$  must decrease by at least half. Joins have zero displacement, so the signed components along the common mark telescope to the projection of the displacement between the endpoints. If none decreased by half, that projection would be at least  $H_0(T_0/(4\sqrt{k}) - \eta) > 1 + \eta$ . For the function  $u \mapsto (u - M)_+^2$  the divergence is at least the squared change in  $(u - M)_+$ , as one sees by separating the two sides of  $M$ . The contribution of that coordinate to  $(s/2)\mathcal{D}_f$  is therefore at least

$$\frac{sW^{-4}v_i^2}{8nNT_0^2} \geq \frac{W^{-4}}{32knN}.$$

This exceeds twice the padding term  $t^{p_0}/n$  for large  $W$ , since  $N = O(t^{-1})$  and  $p_0 > 1$ . Distinct chains use distinct coordinates, proving the strict margin.  $\square$ 

<!-- page 57 -->

### 13. ROUTING TAGGED PERMUTATIONS WITH SHORTER CALLS

<span id="page-56-0"></span>We return to the notation of Section 11. A parent call  $\text{Tag}(g, w)$  has  $n = 2^g$  words of width  $w = w(g) = \lceil g^{1+\kappa} \rceil$  and volume  $R = nw$ .

We replace calls at height  $g$  by calls at two smaller heights. Calls at the larger of these two heights move data words. Calls at the smaller height verify the recorded route computation and use negligible total volume. To decide whether a term needs shorter calls at all, place each layer at a single point and compare the weighted length of links between layers with the value of the catalyst identity. A term whose spectral value falls sufficiently short of the catalyst value can be set aside without further routing. It still contributes to the decomposition. In the other terms, Theorem 12.1 will limit how much data the shorter calls have to move.

The smaller calls that check the routing will be needed only at a later step of the iteration. We call these *delayed calls*. A *cell* groups parent calls whose replacements must be implemented together. The *physical* volume counts all the calls installed in the circuit. The *enabled* volume counts nonswitchable calls and calls with flag one. The distinction will allow us to repeat the reduction.

<span id="page-56-2"></span>**Lemma 13.1** (One layer of tagged routing). *Suppose a modular  $k$ -flat exists and no modular  $(k + 1)$ -flat exists, so Theorem 12.1 applies at dimension  $k$ . One may choose an arbitrarily small dyadic  $t = 2^{-W}$  from an infinite sequence tending to zero. There are integers  $M \geq 1$ ,  $b_0 \geq 0$ , and a constant  $0 < d < 1/10$  with the following properties. Use  $V = 2^h$ ,  $T = 2^{(\log h)^4}$  and  $(\log h)^2 \leq g \leq h$ . The two shorter heights are*

$$g' = \lfloor tg \rfloor - b_0, \quad (t/2)g^{1-d} \leq l \leq (2/t)g^{1-d},$$

where  $l$  may be any integer in the indicated range. Take  $r \leq T$  cells with  $m \geq 1$  calls per cell, and assume  $V^{0.9} \leq U = rmR \leq V^2$ . The construction specifies a common reserve of  $N_c = O(R)$  catalyst bits for each parent, independent of the precision parameter  $c$  below. Here the subscript stands for catalyst. Each bit joins the opposite terminals of one coordinate axis of the cell's  $k$ -frame. Denote the product of these identities for one parent by  $I_c$ .

For each fixed positive integer  $c$  and sufficiently large  $h$  there is a decomposition on all external indices

<span id="page-56-1"></span>
$$(13.1) \quad (\text{Tag}(g, w) \otimes I_c)^{\otimes rm} = G + L + \sum_{\zeta} 2^{a(\zeta)} \bigotimes_{i=1}^r D_i(\zeta).$$

Here  $G$  is entrywise divisible by  $2^{cU}$  over the integers,  $\|L\|_{\infty} \leq 2^{-cU}$  entrywise,  $D_i$  is integral, and the integer exponent satisfies  $|a(\zeta)| = O_c(U)$ . The descriptor  $\zeta$  supplies  $O(h)$  bits per cell. Its validity, exponent, classification, and local settings and counts are computable by Boolean circuits of size  $V^{o(1)}$ . There are two classes of valid descriptors.

1. (1) For a discarded descriptor, place each cell on any unit  $k$ -frame in an ordinary real spectral flat, with its noncatalyst ports at the origin. Independently choose a spectral functional  $H_i$  in each cell. Then

$$\sum_i H_i(D_i) \leq 2rmN_c - U/(2M).$$

1. (2) For a retained descriptor, identical hardware in every cell realizes  $D_i$  using its local settings. It has trivalent vertices and shorter calls, of total size  $O_c(mR \text{ polylog } h)$  including incidences.

We call the height- $g'$  calls first children. They are switchable, of physical volume  $O(mR)$  in each cell and total enabled volume at most  $100U$  across all cells. The enabled count in each cell is prescribed by  $\zeta$ . The trivalent part enforces this count even with all call incidences free.

<!-- page 58 -->

The delayed calls at height l are nonswitchable and have total physical volume o(mR) in every cell. After cutting out all calls and freeing their incidences and the external ports, the trivalent part has at most 2 BmR nonzero assignments in each cell.

The constants in Nc = O(R), the height-g ′ physical volume, and B are independent of c. All estimates are uniform over the indicated heights, cell counts and multiplicities once c is fixed.

For this comparison only, write  $K = 2MrmN_c$  for the total unnormalized length of the reserved catalyst wires and  $C_{\text{cross}}$  for the weighted length of the links between layers. Including the padding terms, we will bound the total weighted length of the routes by  $K + 11U$  after the numerical truncations. If  $C_{\text{cross}} < K - U$ , scaling distances by  $1/M$  gives the required decrease in the spectral bound directly. Otherwise  $12U$  bounds the contribution of the scale- $t$  same-layer links. Only those links need implementation by shorter calls. In particular, “discarded” in the lemma means set aside from further routing. These terms are still summands of (13.1), distinct from the numerical errors  $G, L$ .

13.1. Bounding the wire length for one permutation. There are two ways to decrease the potential for the remaining demands. A failed distance test allows a substitution with smaller weighted length on that ball. If the tests pass but the proposed distances are too large, a probe forces them to change. To estimate both decreases we adapt the potential argument and parts of the exposition of [32, Proposition 9.3]. Its local replacements must now carry scalar exponents and two correction terms. We first treat the extra length for communicating the corrections separately. The constants called structural below are independent of the numerical precision.

A local substitution. We seek a finite list of supplies of smaller weighted length, at least one of which meets the demand at each modular spectral point. The choice may depend on the point.

Fix a ball of positive discrepancy and consider only pairs with both ends in the ball. Demand one bit on every demand pair with positive assigned distance and on every catalyst pair. Let  $L_e$  be the sum of their assigned distances. We have  $L_* > 0$ , since otherwise the zero metric would pass the test. The supply candidates are demand pairs at their assigned distances, catalyst pairs at  $2M$ , and tested links at their lengths. For a demand pair used as a supply, add its width back to the remaining demand. Route each supply catalyst through its column center, a length of  $2M$  per bit, and use each link at its stated length. Raise these lengths and assigned distances slightly to positive rational numbers  $l_e$ . They can be chosen together with a number  $L_- < L_*$  so that every normalized modular spectral point, with pair distances  $d_e$ , satisfies

$$\sum_{e \text{ a supply}} d_e < L_- \max_{e \text{ a supply}} d_e / l_e.$$
e demanded

The maximum on the right is positive for every normalized point on a nonsingleton ball. Indeed the wire distances on a spanning tree sum to at least the value one of the binary diagonal shared by all points.

If the assertion failed for these numbers decreasing to the original lengths and distances and L− ↑ L∗, rescale each violating metric so the maximum ratio is one. Compactness and the bound from the core tree give a limiting system respecting all caps. The demanded distances sum to at least L∗, so every demanded cap is attained. The demand pairs with zero assigned distance have zero distance by their caps. That would give discrepancy zero. A singleton ball can be served locally.

Choose a large integer  $q$  and demand  $q$  bits on each indicated pair. Supply alternatives are single pairs  $e$  with  $\lfloor qL_-/l_e \rfloor$  bits. Compactness gives the uniform strict slack needed to round these widths. The demand value is at most the maximum alternative value at every

<!-- page 59 -->

modular spectral point. Each supply option has strictly smaller weighted length in the assigned distances.

For discrepancy above any fixed positive threshold a finite list of such substitutions suffices. Indeed there are finitely many ball formats and we can keep each chosen demand list fixed on a neighborhood where its distances stay positive and the decrease remains strict. Other demand pairs may acquire positive distances without joining the list. Cover the closed set of arrays at or above the threshold by finitely many such neighborhoods with slack. We can then use finite tables for the tests.

Apply Lemma 5.10 at a large fixed power so each demand has width  $b$ , a multiple of  $q$ . Each ordinary term selects supply bits from the alternatives, signed local digit tables and a scalar power of two. Its code needs at most  $\rho b + 1$  bits for arbitrarily small fixed  $\rho > 0$ . Each correction term uses no supply wires and has a code of length  $O(b)$  with constant independent of numerical accuracy.

To repeat the substitution J times, first specify the histogram of term choices. Inside the network sum over all ordered words with this histogram, communicating the word along the bounded core tree. Each word fixes the order of use of the supply bits, and each histogram fixes their numbers and the combined scalar exponent. For example, the three orders AAB, ABA, BAA have the same histogram, so they pass the same widths to the next step and each contributes once to the local tensor.

First decrease  $\rho$  and then increase  $b$  so that the weighted length still decreases after transmission of the ordinary codes and correction indicators along the tree. Count the additional bits encoding a correction separately. Their weighted length is  $O(b)$  per corrected block, with a structural constant.

**A potential for the remaining demands.** Let  $wz_i$  be the number of bits still required on demand pair  $i$ . At the proposed distances  $x$  the normalized weighted length is  $\sum_i (wz_i)x_i/R = \langle z, x \rangle$ , since  $R = nw$ . Let  $S_0$  include all normalized routing lengths and padding terms except the additional lengths for correction codes. Subtract  $2M/R$  for each catalyst bit taken from a fresh reserve. For each unused catalyst bit make the same subtraction and route the bit through its center, adding back exactly the amount subtracted. The protocol in the proof of [32, Proposition 9.3, pp. 35–38] uses the potential

$$S_0 + F_s(z), \quad F_s(z) = \max_{0 < x < a} \{ \langle z, x \rangle - sf(x) \}.$$

Here  $f$  is strongly convex with constant  $\mu = 2c_0$  and bounded Lipschitz gradient vanishing coordinatewise at the corresponding lower face. Write  $x = x_s(z)$  for the unique maximizing array of proposed distances. The optimality condition in coordinate  $i$  and the explicit formula for  $f$  give

$$z_i \geq s \nabla_i f(x) \geq s \mu x_i.$$
At the lower face the first inequality follows from  $z_i \geq 0$ . Thus a positive distance guarantees a positive remaining demand. Cap the normalized demands at a fixed integer larger than all gradient coordinates by core routing, which leaves the potential unchanged since  $x_i = a_i$  above the cap. Both potential and maximizer can be computed to coordinate accuracy  $o(1)$  by tables of the one-variable piecewise quadratic problems on the  $1/w$  mesh for the demands, rounding the maximizer to the grid. These tables have polynomial size in  $g$ . On bounded demands and  $s$  bounded away from zero, the derivatives of  $F_s$  are  $(x, -f(x))$  with a uniform quadratic remainder. Indeed, adding the two optimality inequalities for  $x_s(z)$  and  $x_{s'}(z')$  and using strong convexity gives

$$\mu \min(s, s') \|x_s(z) - x_{s'}(z')\| \leq \|z - z'\| + C|s - s'|,$$

<!-- page 60 -->

where C bounds the gradient norm. Evaluate each maximum at the other maximizer to obtain the asserted remainder.

*Decrease from inconsistent distances.* The maximizing distances give the first variation of  $F_s$  with respect to the demands. The local substitution must give a uniform first-order decrease in the potential, keep widths bounded in units of  $w$  and determine the new demands in each summand. These properties hold for *every* histogram, including corrections, with their extra code lengths kept apart. Indeed at fixed positive mean discrepancy one can greedily select  $\Omega(n)$  disjoint failing balls by bounded overlap. Repeat the chosen substitution  $\lfloor \alpha w / b \rfloor$  times on each for small fixed  $\alpha > 0$ . The inequality for the demands and uniform positive lower bounds for the selected distances allow this for all large  $g$ . The linear change in potential is at most  $-\Omega(\alpha)$ , including the catalyst subtractions and ordinary codes. The remainder is  $O(\alpha^2)$  since each affected normalized demand changes by  $O(\alpha)$ . Thus each such round decreases the potential by a fixed amount.

*Decrease from probes.* At small core discrepancy and excess above  $1/4$  on the rounded array  $\bar{x}$ , install the probes selected at  $\bar{x}$ . For sufficiently small fixed tolerances before and after installation,  $(s/2)\mathcal{D}_f(x', \bar{x}) \geq P + 2\xi$  for some fixed  $\xi > 0$  and every  $x'$  passing the new test within tolerance, by (12.1). Otherwise a sequence of vanishing tolerances and nonpositive limiting margin contradicts that equation. Keep the probe list and its padding term fixed as rounding may change the marks. Replacing only  $\bar{x}$  in the divergence by  $x$  changes it by  $o(1)$  uniformly, by bounded diameter and Lipschitz gradient. Installing probes changes the tests but leaves  $F_s(z)$  unchanged. To exploit the separation between the old and new distances we hold back half the demands. As we restore them, the divergence gives a lower bound on the drop in the derivative of the potential relative to its value at the old distances.

Start with half the demands and parameter s/2, adding the other half at rate z/s on a fixed fine mesh up to s. Before each increment apply local reductions until the current maximizer x ′ passes the tests for the core and the current probes. Earlier probe links remain paid for, but we no longer test them. By box optimality at x,

$$\langle z/s, x' \rangle - f(x') \leq F_s(z)/s - \mathcal{D}_f(x', x) \leq F_s(z)/s - 2(P + \xi)/s.$$

The left side is the derivative of the potential as we add demands at rate  $z/s$  and increase the parameter at unit rate. Over the interval of length  $s/2$  this adds at most  $F_s(z)/2 - P - \xi$  before discretization. The starting value  $F_{s/2}(z/2) = F_s(z)/2$  thus leaves room for the padding term  $P$ . The quadratic remainders sum to  $O(\text{mesh size})$ . Rounding to whole bits while restoring the exact totals introduces an error of  $o(1)$ , leaving a decrease of at least  $\xi/2$ .

We can stop even if the tests keep failing. Let  $B_{\text{clip}}$  bound  $\langle a, z \rangle$  over clipped demands and let  $\gamma > 0$  be a uniform lower bound on the decrease per local round. After  $L$  rounds with  $L\gamma > P + B_{\text{clip}} + 2\xi$ , add the remaining reserve directly and finish increasing the parameter. All the additions together cost at most  $B_{\text{clip}}$ , and increasing the parameter alone cannot increase  $F_s$ . The decreases thus cover the padding term and leave room for rounding.

*Total weighted length for one permutation.* We now add the data and then reduce the coefficient of  $f$ , following the schedule in [32, proof of Proposition 9.3, pp. 37–38]. Start at  $s = 1$  with zero demands and total core padding term at most one. Add  $w$  bits to each data demand, then decrease  $s$  to a fixed rational  $s_0 > 0$  with  $s_0 f(a) < 1$ , both on fixed fine rational meshes. Reduce excess to at most  $1/2$  before each increment by reductions or probe installations, using fixed slack above  $1/4$  and testing only the core to select new probes. In the first phase the rate of increase is the mean proposed data distance, at most  $3/2$ . In the second it is  $f(x)$  per unit decrease in  $s$ , at most  $j(s) + 1/2$ . Since  $\int_0^1 j(s) ds = W^{-2}(1 + 8W \ln 2) \leq 1$ , each phase increases the potential by at most two including rounding. Taking  $x = a$  in the maximum shows that the remaining core routes have normalized weighted length  $\langle z, a \rangle \leq F_{s_0}(z) + s_0 f(a) < F_{s_0}(z) + 1$ .

<!-- page 61 -->

Here too we can cap the number of reductions and installations. Even without a bound on the excess, injecting all the data costs at most  $N$ , the length of each data route. Decreasing  $s$  costs at most  $f(a)$  in total. Finishing all clipped demands directly costs at most  $B_{\text{clip}}$ . Choose the cap so that the accumulated minimum decreases exceed  $N + f(a) + B_{\text{clip}}$  plus initial padding and rounding slack. At the cap finish the remaining work directly. This argument allows  $S_0$  to be negative because of the catalyst subtractions. Fix the meshes, tolerances and local bounds on the decrease before choosing the numerical precision. We have  $S_0 \leq 10$ .

Pad by null operations to a fixed number  $D_0$  of replacement steps. The reserve per column is  $O(w)$ , so  $N_c = O(R)$  per parent. In unnormalized units the wire lengths times widths, plus the padding term  $t^{p_0}w$  for each installed link of scale  $t$ , total at most

<span id="page-60-1"></span>
$$10R + 2MN_c + \text{weighted length of extra codes.} \quad (13.2)$$

Each parent has $O(n)$ links of bounded incidence, each of width $O(w)$. These constants and the number of steps were fixed before the numerical accuracy. Increasing the block sizes afterwards preserves the uniform margins for sufficiently large g.

<span id="page-60-0"></span>**13.2. Truncating the sum and classifying the terms.** To control both numerical errors and the bound for the sum, we group the terms in each cell by their histograms of substitution choices. At every substitution, guess the histogram, include prescribed padding for unused fields, and verify the result. For fixed accuracy and menu the list of counts is fixed. Each count is  $O(w)$ , so each histogram takes  $O_c(\log g)$  bits. The addresses and all these histograms determine the subsequent substitutions and routes, the exponents, the corrected widths and the widths on each link. The sum over actual words realizing a histogram stays inside its network. The length estimate for a route already includes the wires needed to communicate these words.

**Realizing a fixed history.** The layout, bounded-radius greedy choices and subsequent control take  $O_c(n \text{ polylog } g)$  advised RAM operations on  $O(g)$ -bit words. Indeed a substitution releases a bundle of known length irrespective of the order of terms in its histogram. Assign it a consecutive part of the bits for its demand pair, with offsets kept by the two ends. Since the number of steps and the local incidence are bounded, each point represents its outstanding widths, catalyst allocations, concatenations, and routed widths by bounded lists of offsets. The order of use *inside* a bundle is determined locally by the histogram word. Thus control never enumerates the  $w$  bits in a word.

Exact length counters use unnormalized rational units on a fixed denominator. Multipliers in their sums are fixed constants or  $O_c(\log g)$ -bit integers. The per-parent counters fit in  $O(g)$  bits. An addressed marker array verifies that the original tags form a permutation.

For given control settings the local network needs  $O_c(w \text{ polylog } g)$  trivalent gates per point. It guesses the words and the bits on the contracted indices, checks codes, histograms and padding and applies the chosen signed tables. Inside a point, prefix sums and shifts or a sorting network on  $O_c(w)$  bit records implement the assignments to bundles. Each record needs only  $O_c(\log g)$  bits of local address. The inputs to these deterministic operations can be held in fixed buffers of  $O(w)$  freely guessed bits per point, with constant independent of the precision. Indeed the outstanding, routed and catalyst bits have structural width bounds at each of the finitely many steps, and each corrected or ordinary block needs only  $O(b)$  wire and code bits with a structural constant. Invalid settings or offsets are rejected and unused bits are set to zero. The larger gate count for decoding a precision-dependent finite table adds no nondeterministic choices.

**Truncation over the whole product.** Sum first over all address assignments, pinning each external tag to its chosen value. In *each* of the  $D_0$  steps perform the substitution simultaneously at all cells and parents. Regard earlier tag and histogram choices as the settings of Lemma 9.2,

<!-- page 62 -->

and carry forward their total scalar exponent. The amount replaced per step is O(U) with a structural constant.

We also need a bound independent of precision on the number of paths of nonzero weight after cutting the selected wires. Before restoring the scalar, the sum of their absolute weights is at most  $2^{O(U)}$  with a structural constant. Indeed, the addresses and histograms use  $O_c(rmn(g + \log g)) = o(U)$  bits. The vector of outstanding widths, all indices at the boundaries of the local digit maps, the coded words, the routed and catalyst bits, and both ends of the currently replaced demands together have structural size  $O(U)$  by the preceding buffer bound. All local factors before the scalar belong to  $\{0, 1, -1\}$ .

Apply Lemma 9.2 at exponent  $(c+1)U$ , taking its constant  $b$  at least  $c+1$ . This enlargement leaves the actual path count unchanged. Retain up to  $\delta U$  bits in low corrections and independently up to  $\delta U$  in high corrections at each step, where corrected widths are measured in bits per demand of the motif. Use the weighted cutoff in the lemma, with  $q_i$  the number of bits per demand in one copy of the motif. Since the weighted wire length for encoding a correction is at most a fixed multiple of its width, choose  $\delta > 0$  independently of the precision so that the total weighted length of all extra codes is at most  $U$  over the  $D_0$  steps. Now choose template accuracies and block sizes. A histogram determines its exponent and total corrected widths, so these tests retain or remove each histogram in full. Lemma 9.2 bounds the sum of all the removed terms, including the out-of-range old exponents. Telescoping gives an integer multiple of  $2^{cU}$  plus an absolute error of at most  $D_0 2^{-(c+1)U} \leq 2^{-cU}$  in each entry. Retained final exponents have magnitude  $O_c(U)$ .

Separating the cells after truncation. The truncation tests couple different cells. To recover a product of cell tensors, we fix the contributions of each cell to the tests before summing over its local choices.

At each cell record the exponent increments and both corrected widths by step, the total weighted length including padding terms and extra codes, the weighted length between layers, the weighted length on links of scale  $t$  including padding terms, and the number of active batches specified below. Each of these finitely many counts or fixed-denominator totals has  $O(h)$  bits, since  $U \leq V^2$ . The list of cell records is  $\zeta$ .

Public tests add the records, check the successive truncations, and extract the scalar  $2^{a(\zeta)}$ . Each cell sums over the local addresses and histogram histories giving its specified record leaving this scalar outside the product. These choices have no remaining condition coupling different cells, so their sum is the product in (13.1). All  $D_i$  are integral. A record without a compatible history gives zero. We can publicly reject any summaries violating bounds obeyed by all compatible histories. The  $r \leq T$  records and the computation on them have size  $V^{o(1)}$ .

**Terms of small spectral value.** The numerical truncation is now complete. Among descriptors in the surviving sum distinguish those whose spectral value is already small enough. Set them aside as the discarded class of Lemma 13.1, without replacing any calls in them. The criterion is

$$C_{\text{cross}} < 2MrmN_c - U.$$

After dividing layer positions by  $M$ , each fixed-address, fixed-histogram term in a cell has value at most its weighted length between layers divided by  $M$ . All its same-layer maps are local and a link length dominates the distance traveled. The lengths for all codes, including corrections, were counted on the installed links. The number of these summands per cell has logarithm  $O_c(mn(g + \log g)) = o(mR)$ , and the width of the fixed terminal set  $\{0, \pm e_j\}$  is a constant. By (3.2) summation thus adds at most  $o(mR)$  per cell, hence  $o(U)$  in all. This proves the discarded bound, with the stated  $U/(2M)$  slack. For retained records the total weighted length including padding terms is at most  $11U + 2MrmN_c$  by (13.2). Since the links of scale

<!-- page 63 -->

t stay within one layer, their total weighted length including padding terms is consequently at most 12U. This is the bound that controls the enabled volume. Figure 2 shows why the two contributions can be separated.

## 13.3. Transporting data and verifying the routes.

Packing the links into calls. For pruning and transport we adapt [32, Section 10.4 and Lemma 10.5]. We pack the verification records as in the proof of [32, Proposition 10.4].

Put  $w' = w(g')$ . For each installed link of scale  $t$ , concatenate all uses in a fixed order at both ends. Split the result into  $w'$ -bit transports, padding the last one with zeros. For large  $g$ ,  $w'/w \leq t^{p_0}$ , so the padding term bounds the contribution of this padding. Such links have length one. Hence the padded bit total is at most  $12U$ . We next group the transports into calls.

Within each parent duplicate slots for source and destination sides and for splitting links. The duplication factor is bounded structurally because  $w'/w \geq t^{1+\kappa}/2$  for large  $g$ . Pack the original groups into predetermined groups of capacity  $C2^{tg}$  by filling one group until the next item no longer fits, choosing  $C$  large enough that each item is at most half capacity. There are  $O(1 + n/2^{tg})$  groups per parent, each with  $O(2^{tg})$  slots. These constants may be fixed before  $b_0$ .

The compaction lemma requires each batch to fill at most half of the child's list. Within each group arrange the actual transports in batches of at most  $2^{g'}/2$ , filling all but the last. Allocate a fixed physical child for every possible batch and enable precisely the nonempty batches. A child carrying a full batch has volume  $2^{g'}w'$ , twice the number of transported bits. Thus all full batches together use at most  $24U$  enabled volume. The excess for incomplete last batches in all groups is at most

$$rm O(1 + n/2^{tg}) 2^{\lfloor tg \rfloor - b_0} w'.$$

Fixing  $b_0$  sufficiently large makes this at most  $U$ . Hence the enabled volume is at most  $25U$  and we may publicly enforce the weaker cap  $100U$ . The *physical* volume per cell is structurally  $O(mR)$  even before pruning. Also check the prescribed number of enabled calls directly against their flags in the trivalent part. This ensures the count on any verifying path when child incidences are freed.

For each batch, compact the active source slots and the active destination slots into the child's two lists. There are at most a fixed multiple of  $2^{g'}$  candidate slots and at most  $2^{g'-1}$  active slots. Lemma 10.2 supplies bounded-degree switches with deterministic linear-word-time control. Set the tags from the actual transport pairs, matching remaining slots in order with zero words. Disabled calls use their prescribed inactive assignment. Groups of scale zero have bounded cardinality and need only local switches. Thus all these routings have unique extensions for their auxiliary bits.

The masks, copying and shifts use  $O_c(R\text{polylog } g)$  gates per parent. Computing switch settings, tags and the summaries fits the preceding bound on RAM operations. Guesses for words and contracted indices, even with the calls cut, have structural width  $O(R)$  per parent.

**Verifying the route with negligible additional volume.** The data calls now fit the enabled-volume bound. It remains to verify the deterministic control computation. Check a guessed RAM execution by sorting its memory-access records and scanning for consistency, using times to order accesses at each address. Include initial memory and canonical padding. In the final scan skip dummy slots, keeping the preceding real record for comparison using  $O(g)$  gates per slot. Each parent has  $O_c(n\text{ polylog } g)$  records of  $O(g)$  bits and, excluding the sort, verification uses  $O_c(ng\text{ polylog } g) = o(R)$  gates. The cell's summed records and flag counts fit

<!-- page 64 -->

 $O(h)$  bits. Adding  $O(h)$  gates per parent or per first child is negligible here because  $g \geq (\log h)^2$ . We next show how to sort the records with total physical volume  $o(R)$  in calls at height  $l$ .

To sort  $2^l$  records of at most  $w(l)$  bits stably, guess the sorted list and the input indices. Test their matching with a single call and check order by the pair (key, input position of the current sort). This determines all witnesses uniquely. Lemma 10.3 lifts such a sort to any length  $L \geq 2^l$ , using fixed rearrangements and bottom sorts with

$$O\left(L(1 + \log(L)/l)^{C_0}\right)$$

total bottom slots, for an absolute  $C_0 \geq 1$ . Carry the input position of the current list and padding indicators through the lifting network. We choose  $d > 0$  sufficiently small that

$$1 + d(C_0 + 2) < (1 + \kappa)(1 - d).$$
A pack of  $b' \asymp g^{d(C_0+2)}$  records, with  $b'$  a power of two, then fits in  $w(l)$  bits including  $O(g)$ -bit keys, positions and auxiliary fields.

**Keeping the order through a radix pass.** Pad to at least  $n$  records. Make stable radix passes, least significant digit first, with  $\lfloor l/3 \rfloor$  bits per digit. The real records may have dummy slots between them. In each block of  $2^{l-1}$  slots, stably sort by digit with dummies last. Round the length of each run of equal real digits up to a multiple of  $b'$ , filling the gaps with dummies. No pack then contains two different real digits. The number of extra slots needed per block is  $O(b'2^{l/3})$ , including rounding the dummy run. Give all blocks the same enlarged length, a multiple of  $b'$  still below  $2^l$ . A scan determines the destination of each old record and dummy. Use one delayed call in reverse for each block to insert the gaps: put the old slots on its output side and attach to each the address of its new slot. As in [33, Section 18.2], fill the remaining output slots, a contiguous suffix, with fixed dummy words and require their addresses to increase strictly. Bijectivity forces the unique increasing list of complementary addresses. Thus even on dummy slots the reverse call has a unique extension. The comparisons use  $O(l)$  gates per slot.

Stably sort the packs by their common real digit over the entire list with the length-lifting lemma, using their current pack positions to break ties and placing empty packs last. For any one digit, stability within each block and stability of the pack sort across blocks together preserve the original order of the real records. Consequently each pass sorts that digit stably even in the presence of gaps.

There are  $O(g/l)$  passes. The length expands per pass by a factor  $1 + O(b'2^{-2l/3})$  plus  $O(2^l)$  for end padding, so it remains  $O_c(n \text{ polylog } g)$ . For the current length  $L$  the total slots in bottom sorts and realignments are

$$O(L + (L/b')(1 + \log(L)/l)^{C_0}) = O(L).$$

Here  $L/b' > 2^l$  for large  $g$ . The total delayed-call volume is therefore

$$O_c(n \text{ polylog } g \, w(l) g/l) = O_c(R g^{-d\kappa} \text{ polylog } g) = o(R).$$
All addresses, checks, scans and packing circuits have size linear in this volume. For exact calls the memory trace and all auxiliary sort lists are forced by the computation. This accounts for all the delayed calls.

Counting paths when the calls are removed. Finally cut all the calls and free the incidences and external ports. Their total width per cell is structurally O(mR). A false memory trace might now pass the tests. Include every bit of the control record and delayed-sort circuitry, including the bits of such traces, in the o(mR) term. The trivalent gates comparing the total number of flags with the prescribed count remain in place. For the wider circuits that route the words, guess only the fixed structural buffers. Given the buffers and control bits, processing,

<!-- page 65 -->

checking and replication are deterministic. An out-of-range offset causes rejection. This bounds the total number of paths by  $2^{BmR}$  with  $B$  structural, and finishes the proof of Lemma 13.1.

## 14. Iterating the compression step

<span id="page-64-0"></span>Lemma 11.1 reduces the stage size by introducing exact tagged permutations. We eliminate them in descending order of height. At each height we merge some blocks into cells, distribute enabled calls among the cells, and apply Lemma 13.1 simultaneously to the cells. There is a difficulty with repeating this step. Its discarded terms have spectral value below that of the new catalyst identities, whereas we need a strict decrease on the original open pins. We insert each catalyst identity along an original rail. When estimating the length needed to reconnect the rail we can then subtract the length of that identity. Thus at each height we compare with the same external rail tensor, even when previously inserted pairs have become part of a cell’s hardware.

<span id="page-64-1"></span>**Lemma 14.1** (Descent to a smaller trivalent stage). *Assume the hypotheses of Lemma 13.1. Use the parameters of Lemma 11.1, with  $0 < \kappa < a/10$  and  $e \leq Y \leq TV$ . Suppose the entering trivalent stage has size at most  $Y$  and  $b$  elementary factors per block, where  $\log b = O((\log h)^2)$ . One obtains a trivalent stage of size at most*

$$(Yh^{-a} + e)h^{4\kappa}.$$

The number of elementary factors per block is multiplied by a power of two at most $2^{O((\log h)^2)}$. For each fixing of the nonrail pins, the difference between the two stages has two parts.

(1) The first is a sum of at most $2^{V^{o(1)}}$ dyadic tensors, each of value at most $2E - \delta E$ on the unit terminal frame at every ordinary real $k$-flat spectral functional, with denominators at most $2^{eh^{O(1)}}$.

(2) The second is the sum of a tensor of entrywise integer multiples of $2^{1800E}$ and a tensor of entrywise absolute value at most $2^{-1800E}$.

Here  $\delta > 0$  is independent of  $h$ , the stage and the fixed pins.

*Proof. Heights and volume bounds.* The number of calls may grow as the addresses shorten. We allow a factor  $2^{13}$  in the volume bound at each height and choose  $t$  small enough that the product of these factors is  $O(h^\kappa)$ . Set  $D = Yh^{-a} + e$ . Lemma 11.1 gives a tagged stage of size  $O(Dh^\kappa \text{ polylog } h)$ , with calls at  $g_0 = h - (A + 10) \log h$ . Choose the constants of Lemma 13.1 with  $13/ \log(1/t) < \kappa$  and set

$$g_{i+1} = \lfloor tg_i \rfloor - b_0, \quad J = \min\{i : g_i < (\log h)^2\}, \quad R_i = 2^{g_i} w(g_i), \quad \mathcal{W}_i = 2^{13i} \lceil D h^{2\kappa} \rceil.$$

At  $i < J$  delay verification to the first later  $g_j$ ,  $j \leq J$ , at most  $g_i^{1-d}$ , or to  $\lfloor g_i^{1-d} \rfloor$  if none exists. In the latter case the threshold is below  $g_J$ , so the delayed call is below the exact-evaluation cutoff as well. These choices are admissible since  $g_{i+1}/g_i \rightarrow t$  uniformly. Reserve heights below  $(\log h)^2$  for exact evaluation. We have  $J \leq 1 + \log h / \log(1/t)$ , so  $e \leq \mathcal{W}_i = O(Dh^{3\kappa})$ . Also  $TR_i = o(e)$  since  $2^{g_0} = P/h^{10}$ .

**Distributing the calls.** Three bounds enter the iteration. The physical volume determines the number of switches we must install. The enabled volume bounds how many calls we must replace, and the number of assignments controls the amplification of the numerical error. At height  $g_i$  require equal physical capacities for the blocks, with total volume at most  $C\mathcal{W}_i$ , where  $C$  is structural. Each descriptor prescribes enabled counts per block, enforced even with all calls cut open, totaling at most  $\mathcal{W}_i/16$  in volume. Nonswitchable calls always count. These bounds hold initially by the size estimate.

<!-- page 66 -->

The bound on total enabled volume need not give the same capacity requirement in every cell. To use a common number of parents we distribute the enabled calls as follows.

Merge groups of  $d_b$  blocks into  $r$  cells with  $d_b \geq 16C$  a fixed power of two. Assign blocks cyclically in decreasing enabled count, breaking ties by index. Each cell’s load exceeds the average by at most one block load, so its volume is at most  $\mathcal{W}_i/(16r) + C\mathcal{W}_i/(rd_b) \leq \mathcal{W}_i/(8r)$ . Use  $m = \lceil \mathcal{W}_i/(rR_i) \rceil$  parents per cell. Since  $rR_i \leq TR_i = o(e)$  their total volume  $U_i = rmR_i$  lies between  $\mathcal{W}_i$  and  $2\mathcal{W}_i$ , hence between  $V$ <sup>.9</sup> and  $V^2$  for large  $h$ .

At most  $m/8$  of at most  $Cm$  slots per cell are enabled. Lemma 10.2 assigns them to distinct parents by bounded-degree switches. Check counts, route both tags and words, enforce the inactive convention on disabled slots and fill spare parents by zero words with identity tags. The extension is unique by deterministic assignment. Linear word time for planning requires  $mh^{O(1)} = o(mR_i)$  gates including advice by verification of the memory trace, since  $g_i \geq (\log h)^2$ . Switches and flag copies use  $O(mR_i)$  gates.

Insert the required catalyst identities as described below and apply Lemma 13.1 to all cells at once. Append its descriptor. In retained terms first children have enabled volume  $\leq 100U_i \leq 200\mathcal{W}_i$  and physical volume  $O(\mathcal{W}_i)$ . Delayed calls due next have volume  $o(\mathcal{W}_i)$  by the uniform little-oh estimate summed over geometrically growing bounds. Since  $2^{13}/16 > 200$  the enabled bound propagates. A fixed  $C$  suffices as the physical bound for children is independent of  $C$ . Cell hardware is identical and the count checks persist, with mergers adding counts.

**Using the original rails.** We adapt [32, Lemmas 15.2–15.3 and Section 16.1]. Each cell contains  $E/(kr)$  rails per direction from its old blocks. Arrange cells in disjoint  $k$ -dimensional grids with power-of-two side  $q \asymp \mathcal{W}_i/E$ , taking the implied constant large enough that  $(q - 1)E/(kr) \geq mN_c$ . This is possible since  $N_c = O(R_i)$ . For its new catalyst pairs each cell selects distinct rails of the appropriate direction from other cells along its axis line. The inequality above gives enough distinct rails for each cell separately. Different cells may select the same rail, since their new identity wires will lie in series. Use the same assignment in each grid, fixed by the slots.

Connect the events on each rail in axial order, from one exterior pin to the other. The original cell contributes its old rail pins, and each other cell using the rail contributes a catalyst pair. With identities at these pairs, the two exterior pins force the respective bits up to the original cell, where they remain independent. The tensor is unchanged. After substitution each grid becomes one block. The merger factor  $d_b q^k$  is polynomial in  $h$  as  $Y/E = O(h^A)$ . Including the initial merger,  $O(\log h)$  layers multiply block occupancy by  $2^{O((\log h)^2)}$ . All divisions are exact since the counts are powers of two and  $\log T = (\log h)^4$ .

To estimate a discarded term, start with any ordinary real functional on the  $k$ -flat. By Section 4 it suffices to bound a homogeneous functional dominating it. Homogeneity lets us move the terminals far from the grid and divide the resulting bound by the dilation factor. Place terminals at  $\pm Le_j$  with  $L = L_0 q$  and center every grid at the origin with spacing three. Put the old hardware, including previous splicings, at the cell centers. Catalyst ports lie on unit frames around them. Lemma 13.1 bounds the substituted factors together by  $2rmN_c - U_i/(2M)$ . Figure 3 shows the connecting wires whose lengths remain to be counted.

Along one rail the axial projections sum to  $2L$  including a length two at each catalyst pair. Only the two end segments have transverse displacement  $O_k(q)$ . Their axial lengths are at least  $L - O(q)$ , so their excess is  $O_k(q^2/L)$  for large  $L_0$ . Over all rails the connecting wires therefore have total length at most  $2LE - 2rmN_c + O_k(Eq^2/L)$ . The subtracted term is precisely the length of the catalyst segments already included in the bound on the substituted factors. All other operations are local. Adding the two bounds and dividing by  $L$  bounds the unit-frame

<!-- page 67 -->

<span id="page-66-0"></span>

|     | catalyst | rail pins        | catalyst |   |
|-----|----------|------------------|----------|---|
|     |          | ❝ ✻ ❝ same point | 2 Ok(q)  |   |
| Lej |          |                  |          | L |

FIGURE 3. The dashed segment from  $-Le_j$  to  $Le_j$  has length  $2L$ . The middle part of the rail lies on a parallel line at transverse distance  $O_k(q)$ . Solid segments connect successive points along the route. Each dotted segment joins catalyst terminals two units apart and is already counted in the bound for the corresponding cell. The two open circles mark the original cell's attachment points, which occupy the same point. Only the sloping end segments have a transverse displacement and hence contribute excess length over axial projection. Distances are schematic.

value by

$$2E + O_k(E/L_0^2) - U_i/(2ML_0q) \leq 2E - \delta E$$

for large fixed  $L_0$  and some fixed  $\delta > 0$ , since  $U_i/q = \Omega(E)$ . Indeed the excess per rail is of order at most  $L_0^{-2}$ , while the decrease per rail is bounded below by a positive constant times  $L_0^{-1}$ .

**Propagation of numerical errors.** The descriptor carries every cell permutation, merger, setting and exponent increment. With at most  $T$  records of  $V^{o(1)}$  bits per layer and  $O(h)$  extra bits per cell, checking and generating these data takes  $V^{o(1)}$  gates. Individual flags and rail bits stay in the hardware.

We need to count assignments before choosing the precision  $c$ , since the absolute error must remain small after summing over these assignments. Before each substitution the number of contributing assignments with exterior pins free, summed over descriptors, is at most  $2^{C_1 \mathcal{W}_i}$  with  $C_1$  independent of precision. Cut the parents, catalyst identities and all outstanding calls. Initially there are  $o(\mathcal{W}_0)$  incidences. At each layer  $j$ , compaction and splicing add  $O(\mathcal{W}_j)$  incidences, and retained hardware adds  $O(\mathcal{W}_j)$  to the log count by Lemma 13.1, even after cutting all calls. Identifying ports only decreases the count. Sum geometrically and add  $V^{o(1)}$  for the log descriptor count.

Choose a single integer precision  $c > C_1 + 5000$  in Lemma 13.1. Before every substitution retain precisely those old exponents  $j$  satisfying

$$-2048E - (C_1 + 2)\mathcal{W}_i \leq j < 2048E.$$

Terms above the interval contribute integer multiples of  $2^{2048E}$  since all unscaled tables are integral. The path bound shows that the total absolute contribution below the interval is less than  $2^{-2048E}$ . For retained exponents the high error in the routing lemma remains a multiple of  $2^{2048E}$  after contraction, since  $cU_i + j \geq 2048E$ . The total absolute low error is at most  $2^{C_1\mathcal{W}_i + 2048E - cU_i} \leq 2^{-2048E}$ . These estimates use  $U_i \geq \mathcal{W}_i \geq e \geq E$ . Every new exponent is  $O_c(\mathcal{W}_i)$  in absolute value, whether its term is kept or discarded. Since  $\mathcal{W}_i \leq eh^{O(1)} = V^{1+o(1)}$ , a kept exponent satisfies the stage bound  $|j| \leq V^3$ , and all dyadic denominators divide a common power of two of exponent at most  $eh^{O(1)}$ . The number of discarded products summed over all descriptors and layers remains  $2^{V^{o(1)}}$ . Telescoping the substitutions and the error of Lemma 11.1

<!-- page 68 -->

gives the two numerical bounds in the statement. Indeed, all high errors are divisible by  $2^{2048E}$ , and  $O(\log h)2^{-2048E} \leq 2^{-1800E}$  for the low errors.

**Eliminating the remaining exact calls.** At the last layer the accumulated hardware has size  $O_c(\mathcal{W}_{J-1} \text{ polylog } h)$  by summing the sizes of the routing and compaction circuits. All remaining calls have height less than  $(\log h)^2$  and total physical volume  $O(\mathcal{W}_{J-1})$  by the same geometric sum. To implement these calls exactly, use a bitonic sorting network [5] on the output records ordered by tag. Check the sorted tags against their positions and compare their words with the input list. Include the inactive branch on a switchable call. This deterministic computation has a unique internal extension and size at most a polylog  $h$  factor times its volume. The total fits  $Dh^{4\kappa}$  for sufficiently large  $h$ , as required.  $\square$ 

*Proof of Theorem 9.1.* First take  $0 < \kappa < \min(a/10, \epsilon/8)$  and then choose  $K$  as in Lemma 11.1. The exact product of  $T$  elementary factors starts with one elementary factor per block, exponent zero and size at most  $TV = eh^A$ . At a descent by Lemma 14.1 the size bound changes by

$$Y \mapsto h^{-(a-4\kappa)}Y + eh^{4\kappa}.$$

After $j$ descents the size divided by $e$ is at most

$$h^{A-j(a-4\kappa)} + \frac{h^{4\kappa}}{1 - h^{-(a-4\kappa)}}.$$

For fixed  $j > A/(a - 4\kappa)$  this is  $o(h^{\epsilon/2})$ , since  $4\kappa < \epsilon/2$ . If the starting size already fits the  $eh^{\epsilon/2}$  bound, no descent is needed. Otherwise one may stop as soon as the bound is reached, so the input size cap at every descent stays between  $e$  and  $TV$ . Also the number of bits indexing an elementary factor inside a block remains  $O((\log h)^2)$ . Each term set aside for its small spectral value has denominator dividing a common  $2^{eh^{O(1)}}$ . For each ordinary functional the value of their sum is at most the largest summand value plus  $\Delta_k V^{o(1)} = o(E)$ . It therefore falls short of the target value by a fixed positive fraction. Summing the numerical errors of the finitely many descents gives the asserted bounds of  $2^{1000E}$  and  $2^{-1000E}$ .

**One network for all permutations of the factors.** The descents permit the assignment of elementary factors to blocks to vary with the descriptor. The theorem requires fixed connections at the external pins, so we must realize all these permutations inside one SIMD network. Group the identical final blocks into replicas of size  $H$ , which divides the number of blocks. In the numbering of the internal elementary factor slots let the replica occupy the low  $\log H$  bits, and bundle equally indexed pins, including configuration pins. Use the same convention for the exterior elementary factor numbering. For each descriptor insert a permutation network taking exterior elementary factor labels to their required internal slots. Its layers pair addresses differing in one specified bit. Indeed, in the first and last layers choose the same bit and route through two half-sized subnetworks. Use the entering pairs as vertices on one side and the exiting pairs on the other. Each elementary factor gives an edge from its entering pair to its exiting pair, so this bipartite multigraph is 2-regular. Alternating colors along its cycles send one edge at each pair to each subnetwork. Recursing proves that  $O(\log T)$  layers suffice and gives the switch settings deterministically in  $T^{O(1)} = V^{o(1)}$  Boolean work. This is the binary Beneš network. For rearrangeability with prescribed switch sizes see [7, Section IV, Theorem 1]. The coloring gives the settings for our order of the address bits. Compare [33, Section 17.2].

Each switch copies and selects a lane of  $P$  bits, with one fixed setting for the lane. If the switched address bit is a replica bit its partner is reached by the corresponding XOR displacement. For a base-address bit the two endpoints have the same replica index at different base vertices. The layer logic is identical in all replicas, with variable settings supplied at pins. The extra size is  $O(TP \log T) = O(e \log T)$ , so the total is at most  $eh^\epsilon$  for large  $h$ . All

<!-- page 69 -->

configurations, including the settings of these switches, still have both bit length and Boolean circuit size bounded by $V^{o(1)}$. □

## 15. Recovering the identity on the original rails

<span id="page-68-0"></span>The acceleration theorem writes the difference between the original and shortened tensors as a tensor of value below $2E$ on the rails together with two controlled errors. We now choose the elementary factors and their settings so that the difference of the resulting contractions approximates the rail identity. Still assuming that a modular $k$-flat exists and a modular $(k + 1)$-flat does not, we use the diagonal argument of [32, Section 16]. A deterministic program $u$, the controller, will prescribe a contraction $Z(u)$ of the elementary factors leaving the $E$ rails open. Substituting the accelerated network gives $\widehat{Z}(u)$, and the difference, up to two errors, has spectral value strictly below that of $I$. To run this new calculation on the original factors, we compress it once more to $F(u)$, incurring only numerical errors. Both comparisons hold for every $u$. Only at the end do we choose $u$ so the original contraction adds the identity $I$ to $F(u)$, as in Figure 4.

$$\begin{array}{ccccc} Z(u) & \xrightarrow{\text{replace elementary factors}} & \widehat{Z}(u) & \xrightarrow{\text{compress plan}} & F(u) \\ Z(u) & \xleftarrow{\text{execute plan and add } I} & F(u) & \text{for the chosen } u & \end{array}$$

<span id="page-68-1"></span>**FIGURE 4.** For every controller program  $u$ ,  $Z(u) - \widehat{Z}(u)$  is a sum of a tensor of spectral value below  $2E$  and two controlled errors, and  $\widehat{Z}(u) - F(u)$  contributes only controlled errors. For the program chosen in the proof,  $Z(u) = I + F(u)$ .

Adding the two differences gives the decomposition of I.

**15.1. The controller and its input.** Use the parameters of Theorem 9.1 and Lemma 10.1, in particular  $T$  factors of  $P = V/h^A$  pins each,  $e = TP$ ,  $E = kpT$ ,  $H = h^K$  and  $U_0 = 2^{\lfloor .05 \log h \rfloor}$  intervals of  $Q = H/U_0$  bits per bundle. Choose  $0 < \epsilon < a/10$  and an integer  $c$  dominating the basic overhead exponents below, then  $K > 100c$  large enough for both results, then  $A > 10c$  large. All basic powers of  $h$  below have exponents independent of  $K, A$  and the fixed precision and capacity ratios.

Use a universal signed RAM computation as elementary factor, with  $h^2$  program bits among its pins,  $128h$ -bit words and step cap  $L_{\text{fac}} = \lfloor V/h^{c_0} \rfloor$  for a sufficiently large absolute  $c_0 < c$ . Its signed accepting count has trivalent size at most  $V$  by the memory-trace verification with bitonic sorting, with a basic factor per step including interpretation, initial data and checks. Use separate zero-initialized memories for subcomputations, indexed by tries if needed, and shared read-only tables. The bounds below use fewer than  $V^4$  words.

Fix the accelerator with gap  $d_* E$  between the value of the identity and the spectral bound.

Choose a fixed negative power of two  $\sigma$  small enough that

$$\lambda = \sigma e < E/100, \quad \Delta_k \lambda < d_* E/4, \quad p_w = 16\lambda/T, \quad 2kp + p_w < P.$$

The advice describes the network once. The auxiliary pins carry instructions to the individual factors, and the controller must have time to write them. Give the controller the following limits on advice, auxiliary output and steps, respectively,

$$D = eh^{-K+c}, \quad B = eh^{-K+10c}, \quad m = eh^{-K+20c}.$$

All required divisibilities by $H$ hold for large $h$.

The same network must perform two different operations. One choice of its pins will test equality along every rail. The other choices will evaluate the terms of $F(u)$. To state the

<!-- page 70 -->

estimates uniformly, first allow any controller program  $u$ , with advice  $Y$  of at most  $D$  bits fixed independently of  $u$  as specified below. For each binary selector  $d$  of length at most  $m$ , run the  $h^2$ -bit program  $u$  on  $(Y, u, d)$  including the selector length and public parameters. Reject guess instructions in this deterministic controller. Use only accepting runs within the step cap with legal outputs. Require the following data.

- • An integer  $|j_d| \leq 100E$  and  $B/T = o(P)$  auxiliary pin bits per factor including its program.
- • For each direction, an assignment of the  $pT$  rails to factors by intervals of  $Q$  consecutive rails,  $p/Q$  intervals per factor, both ends together and with the signs of the terminals preserved.
- • A multiple  $0 \leq \ell \leq \lambda$  of  $Q$  and an assignment of  $Tp_w$  bits in intervals of  $Q$ , with  $p_w/Q$  per factor.

Sum over  $w \in \{0, 1\}^\ell$ . The last array consists of two copies of  $w$ , each zero-padded to  $\lambda$ , then zeros. Supply the three fields at disjoint fixed pins, in the order given by the router below, setting remaining pins to zero. Multiply by  $2^{jd}$  and sum over  $d, w$  to obtain  $Z(u)$ . Make the same contraction using the accelerator to define  $\hat{Z}(u)$ . For every  $u$ ,

<span id="page-69-0"></span>
$$(15.1) \quad Z(u) - \hat{Z}(u) = C + G + L, \quad \mathcal{P}_k(C) \leq 2E - d_*E/2,$$

where  $\mathcal{P}_k$  takes the supremum over ordinary real  $k$ -flat spectral functionals evaluated at the frame terminals,  $C$  is dyadic of denominator at most  $2^{eh^{O(1)}}$ ,  $G$  is entrywise divisible by  $2^{100E}$ , and  $\|L\|_\infty \leq 2^{-100E}$ . For each fixed  $d, w$  the rail assignment only permutes indices at each terminal, so Theorem 9.1 applies directly. Summing over fewer than  $2^{m+1+\lambda}$  terms adds at most  $\Delta_k(m+1+\lambda)$  in value. Since  $m = o(E)$  and  $\Delta_k\lambda < d_*E/4$ , at least  $d_*E/2$  of the original gap remains. Multiplication by  $2^{jd}$  leaves the value unchanged and loses at most  $100E$  bits of precision in either direction. The theorem's  $1000E$  bits suffice for the sum. A negative  $j_d$  adds at most  $100E$  to the binary denominator exponent. On summing these dyadics we take the largest resulting denominator.

**15.2. Routing the pin intervals.** The accelerated contraction needs one fixed SIMD topology for all selectors. To reduce the work of planning its switches we move whole intervals. A *superconcentrator* connects any equally large sets of inputs and outputs by disjoint paths, with freedom to choose the matching. For superconcentrators in circuit complexity see Valiant [41]. We give a linear-size construction with linear planning time given advice. The freedom in the matching lets the router choose the order in which intervals arrive.

For a power of two  $n$ , we first connect equally large selected subsets of  $n$  inputs and  $n$  outputs with a bounded-degree switching graph of linear size and linear planning time given advice. At  $n = 1$  use a single switch. Otherwise fix a union of sufficiently many, say  $d_0$ , random perfect matchings with an edge between every pair of opposite sets of size  $\lceil n/8 \rceil$ . The failure probability is at most  $4^n(7/8)^{d_0n/8} < 1$ . Greedy matching leaves fewer than  $\lceil n/8 \rceil$  unmatched selections per side. Compact each into  $n/2$  ports by Lemma 10.2, recurse there and reverse the output compaction. Sum geometrically, fixing orders and all unused signals deterministically.

For  $n = pT$  pairs or  $p_wT$  singles, each bundle of  $H$  positions contains  $U_0$  intervals of  $Q$  positions. Split by successive destination factor bits. Fan out the inputs into two copies, one per destination half. In each copy rank the intervals selected for that half consecutively in bundle order, breaking ties by position. In every bundle move these intervals to positions given by their ranks modulo  $U_0$ , by the binary Beneš network above. The ranks in one bundle are consecutive and number at most  $U_0$ , so their residues are distinct. Fill vacant positions with the remaining intervals in order. At each position exactly half the bundles are now selected since each half receives whole bundles in total. Use the same superconcentrator topology across

<!-- page 71 -->

bundles at every position to send the selections into the desired half. The absolute order of the intervals at a factor is immaterial, provided the controller knows it. After  $\log T$  splits every interval is at its factor, in an order computable from interval labels alone.

One control pin per interval suffices per switch, with remaining positions zero. Broadcast within intervals by repeated doubling using XOR displacements and OR. Within bundles switch by XOR on interval numbers, using identical settings for both rail ends. Finally for each group of  $H$  factors transpose their  $H$  rows of  $H$  bits at each bundle position, giving one bundle per pin. Exchange one row and column address bit at a time by copying and selecting between XOR partners, in  $O(\log H)$  layers. The trivalent size is  $n$  polylog  $h$  with  $(n/Q)$  polylog  $h$  controls since the overhead per split is  $O((1 + \log U_0) \log H)$ . Planning and graph description require  $(n/H)h^{O(1)}$  work with basic exponent since planning reads only interval records.

**15.3. Compressing the accelerated contraction.** We separate the computation of  $\widehat{Z}(u)$  into a fixed network and a sum over settings. We shall compress the network with Lemma 10.1, treating the sum as an exterior linear map for each fixed scalar exponent. The choice of which sums to leave outside matters. The string  $w$  can have  $\lambda$  bits, more than the final load bound  $X_*$  below. Its two copies let us sum over it inside the graph by local equalities. For each exponent the remaining choices  $d, \theta$  have a short joint description.

Form one main graph from the routers and the accelerator. Give corresponding open rail ends a common base with four-leg tables  $\delta_{a,x}\delta_{b,y}$  coupling the two exterior bits  $a, b$  separately to their continuations  $x, y$ . Expose activity controls by interval on the first  $\lambda$  shared bits. Sum a free bit at active positions and pin others to zero. Copy to the next  $\lambda$  positions and zero-fill the rest. This sums over  $w$  internally. Expose auxiliary and setting pins and router controls, fixing unused pins to zero. Transpose masks depend only on replica address. Thus the graph meets the SIMD requirements with total and base sizes bounded by  $S = H\lceil eh^{2\epsilon}/H \rceil$  and  $s = S/H$  by the accelerator and router bounds.

A side computation checks the selector  $d$  and accelerator descriptor  $\theta$ , including controller acceptance, computes the prescribed nonrail pins  $b_{u,d,\theta}$  of the graph and checks  $j_d + j(\theta) = j_0$  at a given integer  $|j_0| \leq V^4$ . On the main graph tensor  $A_0$  at exterior rail bits  $r$  it gives

$$(\mathcal{L}_{u,j_0} A_0)(r) = \sum_{\substack{d,\theta \text{ valid} \\ j_d + j(\theta) = j_0}} A_0(r, b_{u,d,\theta}).$$

For fixed  $j_0$  we count valid pairs  $(d, \theta)$  even when several pairs give the same pins. The main tasks receive the pin values, and a separate trace records the pair. There are at most  $2^{m+1+V^{o(1)}}$  summands by canonical encoding. Summing in  $j_0$  with weights  $2^{j_0}$  gives  $\widehat{Z}(u)$ .

Choose  $Y$  to contain the main base graph, router advice, control locations, auxiliary and setting bundle orders, the descriptor checking and output circuits and the compressor dictionary and advice. This takes  $sh^{O(1)} + V^{o(1)} \leq D$  bits independently of  $u$ . The side computation on  $(Y, u, j_0)$  uses  $mh^{O(1)}$  steps with a fixed interpreter, including bucket count checks, setting computation and bundle ordering. In control bundles output just the designated bits.

Apply Lemma 10.1 to the main graph as one graph block, with these exterior linear maps and  $j_0$  as the external exponent. Choose

$$N = \lceil \log_2(256C_S S/\lambda) \rceil, \quad X_* = C_S S/2^N, \quad z = 20E.$$

The size conditions  $s \geq V^{.9}$ ,  $S \leq V^{1.2}$  follow from  $e = V^{1+o(1)}$ . Since  $\log_2(S/\lambda) = 2\epsilon \log_2 h + O_\sigma(1)$  and  $2\epsilon < a$ , we have  $1 \leq N \leq a \log h$ ,  $\lambda/512 < X_* \leq \lambda/256$ ,  $h \leq z = O_\sigma(X_*)$ , and the logarithm of the number of terms in each exterior sum is  $o(X_*)$ . Keep only terms of the compressed sum whose new exponents  $j'$  lie in  $[-30E, 20E)$ . Terms above this range contribute integer multiples of  $2^{20E}$ . The total absolute contribution below it is at most  $2^{-30E+X_*+o(X_*)} \leq$ 

<!-- page 72 -->

 $2^{-21E}$  by the unsigned path-count bound in the lemma. Thus the remaining expression  $F(u)$  satisfies entrywise

<span id="page-71-0"></span>
$$F(u) - \widehat{Z}(u) \in 2^{20E} \mathbb{Z} + [-2^{-19E}, 2^{-19E}]. \quad (15.2)$$

**Distributing the side computation.** The main tasks now have short plans. We also need small tasks verifying the side computation, with one trace per accepted  $(d, \theta)$ . Use a power-of-two length RAM trace of  $mh^{O(1)}$  rows on  $O(h)$ -bit words, one access per row. Prescribe separate intervals for initialization from  $Y, u, j_0$  and parameters, computation with canonical guesses of  $d, \theta$ , and trailing output reads one bit per row. Check successive states and sort accesses by address and time with bitonic sorting [5]. Check consecutive sorted records for read/write consistency, starting with zero on first access. Require acceptance, positive sign and unique padding of idle rows, inactive guesses and unused fields.

A single side trace can exceed one factor’s work limit. We split it so that the exchanges needed by the sorting network have prescribed endpoints.

Tile into aligned intervals of  $t = 2^{\lfloor .4h \rfloor}$  rows, padding as needed. Each tile task guesses its records and checks the transitions, using messages between adjacent tiles for boundary checks, including final sorted-list checks. A sort layer crossing tiles pairs whole tiles by XOR. Each sends its records in order, checks the outgoing fields and verifies its own outputs using both inputs. The  $O(h^2)$  layers therefore require  $th^{O(1)}$  work and incident bits per tile. The task uses  $O(h)$ -bit words, while main tasks use  $O(\log h)$ -bit words. Layer partners and limits are computable from the tile index with basic work. Initial constants and instructions for them total  $Dh^{O(1)}$  bits.

Deliver each trailing read once to the main tasks and check it at the sender. Send individual control bits with other positions locally forced to zero. Send dense outputs in bundle order by intervals split at tile boundaries. A cut between successive pieces is either a tile boundary or an interval boundary, so the number of pieces is at most the sum of the two original counts. Rail intervals remain open, both ends going to the same task by Lemma 10.1.

The following bounds on the resulting task plan will be used in assigning it to the elementary factors. They hold upon passing the public validity checks, whether or not any task returns a nonzero value.

1. (1) A public string of at most  $D$  bits specifies one term, including its exponent  $j'$ . Checking and generating the whole plan, including ports, lengths, headers and rail assignments, takes  $Dh^{O(1)}$  steps and bits. Main plans require  $sh^{O(1)} + V^{o(1)}$ . There are at most  $V^{.7}$  tiles, at most  $4S/Q$  dense index intervals and at most  $(e/Q) \text{ polylog } h$  controls.
2. (2) Total length of internal messages, counting each once, is at most  $\lambda/64$ . Main messages have length at most  $X_* + Sh^{-.01} < \lambda/128$ . Tile messages and connections to the main tasks add  $mh^{O(1)} = o(\lambda)$ .
3. (3) Total work caps are at most  $Sh^{O(1)}$  and each individual cap is at most  $V^{.5}$ . Each main task requires at most  $Hh^{O(1)}$  work and each tile task at most  $th^{O(1)}$ . These caps include work on all incident bits, headers and data gathering. The common  $V^{o(1)}$ -bit dictionary is accessed by address with basic work. All powers in these three bounds are basic.

**15.4. Executing a plan on the original factors.** A branch bit of the controller selector separates the identity from the compressed sum. In the first branch accept one selector, with  $j_d = \ell = 0$ , any fixed legal assignments and a program at each factor checking equality of the ends of its rails. In the second accept one selector per valid compressed setting including  $j_0$ , with exponent  $j'$ . We must assign its tasks to the factors, balancing work while fitting the prescribed rail counts exactly.

<!-- page 73 -->

**Balancing the work and the rail counts.** Adapt the allocation of [32, Section 16.3]. Give each task coordinates counting its work cap, rails by direction, incident bits of messages (count both ends), and auxiliary description length. The latter includes the header, at least one unit per task and  $O(h)$  bits per message or rail-interval port for addresses and lengths, totaling  $Dh^{O(1)}$ . For fixed small rational  $\rho > 0$ , group each coordinate by zero or multiplicative intervals of ratio  $1 + \rho$ . Allocate each joint group cyclically among factors with fixed tie breaking. Each coordinate load at a factor is within  $\rho\bar{z} + V^{.7}$  of its average  $\bar{z}$ . Indeed within a group the counts at two factors differ by at most one. The loads from their paired tasks differ by at most a fraction  $\rho$  of the smaller load, while the unpaired task contributes  $O(V^{.6})$ . Average over the second factor and sum over the  $h^{O(1)}$  groups. Rational endpoints and assignments require basic work per record.

Move whole rail intervals from factors with too many rails to those with too few, obtaining exactly  $p$  rails per direction. Leave tasks in place. For moved intervals send both ends back by messages checked against the new factor's pins. This gives each factor at most  $2k(\rho p + V^{\cdot 7}) \leq \lambda/(16T)$  additional incident bits, choosing  $\rho$  small since  $\lambda/(pT)$  is constant. The old mean incident load is at most  $\lambda/(32T)$ , so all new loads are at most  $\lambda/T$ .

Concatenate messages in fixed order for each ordered factor pair including self-pairs, padding with checked zeros to multiples of  $Q$ . The total length  $\ell$  is at most  $\lambda/2 + T^2Q \leq \lambda$ . Incident lengths are at most  $\lambda/T + 2TQ \leq 2\lambda/T < p_w$ . Assign the two copies of each slice of  $w$  to sender and receiver. Fill each bucket with forced zero intervals to  $p_w/Q$ . Summing over  $w$  now counts each message assignment once.

**Fitting the instructions.** Use the router's computed interval order to write the auxiliary instructions at each factor. Beyond the balanced headers and per-port data, the description length of offsets and interval assignments is  $(P/Q)h^{O(1)}$  bits per factor. Splitting packed strings at both message and interval boundaries adds their boundary counts. Extra rail messages need  $O(P/Q)$  ports. Common code and dictionary take  $V^{o(1)}$  bits. Thus auxiliary length fits since  $(D/T)h^{O(1)} + V^{.8} + (P/Q)h^{O(1)} = o(B/T)$ .

Each factor gathers the actual bits, checks padding and rail transfers, executes its tasks, rejects on failure and emits the product of signs. Including all reads, copies and interpretation its work is bounded by

$$(S/T)h^{O(1)} + V \cdot 8 + Ph^{O(1)} = o(L_{\text{fac}})$$
since  $S/T = O(Ph^{2\epsilon})$  and  $P = V/h^A$ .

The controller checks and generates plans, allocates tasks and intervals, computes orders and writes auxiliary bits in  $Dh^{O(1)} + Bh^{O(1)} = o(m)$  steps. Indeed  $T^2 = o(D)$ ,  $e/Q \leq D$ , and scans, sorts, arithmetic and the  $\log T$  levels of routing take only basic overhead per record. The selector fits the branch bit and a canonical public setting. Reject other encodings. All products of basic overheads here are covered by choosing  $c$  first, leaving factors  $h^{9c}$  and  $h^{10c}$  between capacities, then  $K > 100c$  and finally  $A$  large for the worker time.

**Choosing the program and counting its witnesses.** There is one apparent circularity. The side trace checks its own initialization, which contains the program  $u$  of the controller. The idea is self-application, as in Kleene's recursion theorem [23, p. 153]. We use the explicit construction of [32, Section 16.3]. The controller has its own padded  $h^2$ -bit program as a read-only input. Use a fixed program that copies those bits into the checks for the initialization rows. It need not run the computation whose trace the rows describe. Copying takes  $O(h^2)$  steps, within the preceding step bound. We can thus finish writing the program before we fix the bits of its read-only input to be that very program. Neither the advice nor the time bounds depend on those bits. The two comparisons therefore apply to this particular  $u$ .

<!-- page 74 -->

In the second branch the public selector specifies just one compressed term, including  $j_0$ . The old selector  $d$  and the accelerator descriptor  $\theta$  are guessed in the side trace. In particular  $d$  need not equal the selector that requested this term. Each admissible pair has one passing trace. Each assignment of the messages has one encoding in the two copies of  $w$ , since the two ends must agree and all padding is fixed. Write  $v = (j_0, \xi, \tau_1)$  for the compressed setting,  $N'_v$  for its unweighted main task network and  $j'_v$  for its exponent. At rail bits  $r$  this selector contributes

$$2^{j'_v} \sum_{\substack{d, \theta \text{ valid} \\ j_d + j(\theta) = j_0}} N'_v(r, b_{u,d, \theta}) = 2^{j'_v} (\mathcal{L}_{u,j_0} N'_v)(r).$$

Pairs prescribing the same pins still occur separately. Summing over v and adding the identity branch gives the exact identity

$$Z(u) = I + F(u).$$

**Contradiction on the original frame.** Write  $I = (Z(u) - \hat{Z}(u)) + (\hat{Z}(u) - F(u))$ . Equations (15.1) and (15.2) give

$$I - C \in 2^{20E} \mathbb{Z} + [-2^{-18E}, 2^{-18E}] \quad \text{entrywise.}$$

Along the sequence  $h \rightarrow \infty$ ,  $E = \Theta(e) \rightarrow \infty$ . The binary denominator exponent of  $C$  is at most  $Eh^{O(1)}$ . Thus for this exponent  $B$  we have  $\log_2(1 + B/E) = O(\log h)$  and  $\log_2(B + 1) = o(E)$ , since  $E = 2^{h+o(h)}$ . Both error precisions exceed  $4E$ , so Corollary 8.5 in the existing dimension  $k$  gives  $\mathcal{P}_k(C) \geq 2E - O(\log h)$ . This contradicts  $\mathcal{P}_k(C) \leq 2E - d_*E/2$ . Hence a modular  $(k + 1)$ -flat exists, completing the induction in Theorem 5.8.

The planar bound. We can now specialize the two-error estimate of Section 8 to the plane, removing its assumption that a modular spectral plane exists.

Proof of Theorem 1.1. Theorem 5.8 gives a modular spectral plane. As at the start of Section 6, extend its ordinary rational evaluations to complex tensors by Proposition 3.1. One extension on a common finite superset meets any finite list of compatibility requirements. Compactness gives a system on the whole plane, and Theorem 4.2 fixes its normalization.

Every such system takes the value  $w(Y)$  on  $Y$ . Apply (8.1) with  $k = 2$  and  $F = \mathbf{C}$ . This estimate uses the supremum on the whole plane and allows singleton labels by the pinning argument in Theorem 8.1. Enlarging  $S$  by trivial points preserves the values and can only increase the diameter and width in the upper bound.  $\square$ 

<!-- page 75 -->

<span id="page-74-1"></span><span id="page-74-0"></span>

## Part IV. Tensor approximation over number fields

## 16. Spectral bounds and approximation across places

We now apply the two-error bound to a question in arithmetic tensor geometry. How does approximation at one place of a number field constrain approximation at other places? At one complex embedding an algebraic tensor T approximates a product X of diagonal tensors. Theorem 16.4 limits the accuracy of approximations at a collection of other archimedean places when their certificates have bounds below the value of the geometric functional on X. At the distinguished embedding it also allows approximation to an integral tensor congruent to X modulo a power of two. Theorem 16.7 treats approximations at finite places by polynomial families. We impose the smaller spectral bound on approximations to complex specializations of those families.

Both proofs take a field trace of a scalar multiple of a tensor power. The multiplier preserves the contribution from the distinguished place and suppresses the other contributions except at places where we have the smaller bound. At such archimedean places the trace already contains the conjugate tensors we approximate. At the selected finite places we first expand the approximants in a fixed monomial basis. We lift the scalars multiplying the coefficient tensors to the number field and subtract the resulting corrections to make the corrected trace divisible by the required power of two. Complex interpolation expresses the coefficient tensors in terms of the specializations that admit approximations with the smaller bound.

Taking powers magnifies the gap between the value of the geometric functional and the spectral bound, but representing the sum accurately can introduce large denominators. We first show how to preserve a gap while reducing the denominators. Then we choose the multiplier that makes the comparison possible.

<span id="page-74-2"></span>**16.1. Polynomial certificates and dyadic approximation.** In Part IV logarithms are to base two unless another base is indicated, and  $\log^+ x = \log \max(1, x)$  for  $x \geq 0$ . Let  $J$  tend to infinity. Write  $\text{poly}$  for a quantity bounded by a polynomial in  $J$ , with constants and exponents allowed to depend on the fixed data. A superpolynomial quantity dominates every fixed power of  $J$ . We assume that the precision parameter  $P$  is superpolynomial and  $\log P \leq \text{poly}$ . The assertions apply along any unbounded sequence of the indicated parameters.

An approximation to  $b$  bits has error of norm at most  $2^{-b}$ . Over  $\mathbf{C}$  use the Frobenius norm unless we specify the Euclidean operator norm of a matrix. With log of the number of entries at most poly, changing between the norms loses at most poly bits. At a finite place we take the maximum of the absolute values of the entries.

**Combining tensors and moving indices.** Return to the whole-plane supremum  $\mathcal{P}$  over complex systems. Use  $\log 0 = -\infty$  and  $2^{-\infty} = 0$ . The zero tensor has value  $-\infty$ , and a nonzero tensor supported at one point has value zero. Multiplying by a nonzero scalar preserves the value since it is an invertible tensor restriction.

A shared index of size  $d$  on  $I$  is a direct sum of  $d$  simple tensors on those points. Its value is unchanged by adjoining trivial factors at other points. Additivity of  $H$  under tensor products then gives the value of a product of shared labels, including overlaps and repeated supports. At a fixed placement every flat spectral functional takes the same value on this product. This is also the value of the geometric tensor functional, since dilation scales every diagonal contribution linearly. Number the shared indices by  $j$ , with support  $R_j$  and size  $d_j$ . Then

<span id="page-74-3"></span>
$$\mathcal{P}\Big(\bigotimes_j D_{R_j}(d_j)\Big) = \sum_j \Delta(R_j) \log d_j. \quad (16.1)$$

<!-- page 76 -->

The supremum is subadditive under tensor product, with  $\mathcal{P}(V^{\otimes k}) = k\mathcal{P}(V)$  since each constituent flat spectral functional is additive. For tensors of the same format on  $S$ , with  $\Delta = \Delta(S) > 0$ , the sum rule is

<span id="page-75-1"></span>
$$(16.2) \quad \mathcal{P}\left(\sum_{j=1}^m V_j\right) \leq \Delta \log\left(\sum_{j=1}^m 2^{\mathcal{P}(V_j)/\Delta}\right) \leq \max_j \mathcal{P}(V_j) + \Delta \log m.$$

Identify the blocks at each point by a tensor restriction to pass from the direct sum to the ordinary sum. Additivity of  $\varphi_S$  on the direct sum gives the first inequality after taking the supremum. Bounding all summands by the largest gives the second.

To move an index of size  $d$  through a distance  $l$ , tensor with a wire and contract at the point of departure. The wire has value  $l \log d$ , so moving the index increases the spectral value by at most this amount.

**Passing to a coefficient of a Laurent family.** For bilinear maps, Strassen [39, Proposition 5.10] shows how to pass from degeneration to restriction of powers. If  $B$  degenerates to  $A$ , then  $A^{\otimes k}$  is a restriction of polynomially many copies of  $B^{\otimes k}$ . Vrana and Christandl [43, arXiv v2, p. 2, after Definition 2] state the implication for asymptotic conversion. They refer to work of Bini, Lotti and Romani, to Strassen’s work on degeneration, and to their own earlier paper [42, arXiv v2, Theorem 5, pp. 4–5]. We use interpolation after taking tensor powers, as in [30, Lemma 2.3], which credits Bini [8]. Suppose a Laurent polynomial tensor  $V(z)$  has a given value bound whenever  $z \neq 0$ . Write  $V_0$  for its lowest nonzero coefficient. If the exponents lie in an interval of length  $D$ , then  $V_0^{\otimes k}$  is the lowest coefficient of  $V(z)^{\otimes k}$ . Multiply by a power of  $z$  to make the lowest exponent zero. The resulting polynomial has degree at most  $kD$ , so at most  $kD + 1$  evaluations at nonzero points recover its constant term by interpolation. The excess in (16.2) per copy is at most  $\Delta \log(kD + 1)/k$ . It tends to zero for the fixed Laurent family as  $k$  grows, which gives the same value bound on  $V_0$ . This applies in particular to the limit at zero when it exists. For the general Zariski-closedness theorem see Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam [11, Corollary 2.4].

**Uniform value bounds.** Throughout the transfer arguments let  $X$  be a nonempty product of shared labels and  $S$  the union of their supports. Assume  $1 \leq \Delta(S) \leq 3$  and denote the value of the geometric functional on the product by  $w = \mathcal{P}(X)$ . Write  $D_Y$  for the number of entries of a tensor  $Y$ , including zeros. We require  $\log D_X \leq \text{poly}$ .

We seek a decomposition

with some a discrepance

$$X^{\otimes t} = Z + G + L$$
with  $G$  integral and divisible,  $L$  small in norm and  $Z$  a sum of products of low value. The sum from the trace may involve complex parameters. To put it on a dyadic grid we will change the parameters, sometimes by much more than a rounding error. The value bound must hold at every assignment.

<span id="page-75-0"></span>**Definition 16.1** (Polynomial certificate). A *polynomial certificate with bound  $u$*  for  $V$  consists of a polynomial tensor  $\Phi$  over  $\mathbf{Z}$  and an assignment  $z$  of its parameters such that  $V = \Phi(z)$  and  $\mathcal{P}(\Phi(z')) \leq u$  for every complex assignment  $z'$ .

The total degrees and the logarithms of one plus the coefficient  $\ell^1$  norms of the entries of  $\Phi$  are bounded by poly. Each parameter of the given assignment satisfies  $\log^+|z_i| \leq 2^{\text{poly}}$ . These size bounds are uniform over all certificates in one application. The bound on parameter sizes concerns the given assignment  $z$  alone.

For a network built from wires and tensor restrictions, use the entries of the linear maps at the assigned points as parameters. At every assignment the whole-plane supremum of the

<!-- page 77 -->

resulting tensor is bounded by the weighted wire length  $\sum_e \ell_e \log d_e$ , where wire  $e$  has length  $\ell_e$  and dimension  $d_e$ . For a certificate we also check the bounds on degrees, coefficient norms and assigned entries.

The format bound in (1.1) still allows a loss of $O(1)$ when the errors are negligible. If the certificate bound for one factor is below the value of the geometric functional on the target by g, adding the bounds for the tensor power gives a gap of tg. We will choose t large enough that this gap exceeds the additional terms for the sums used to recover $Z$.

<span id="page-76-1"></span>**Lemma 16.2** (Modular obstruction). *Suppose  $1/\text{poly} \leq g = o(1)$ . Put  $q = \lfloor P^{1/10} \rfloor$  and, for each positive integer  $B$ , put  $t = \lceil J^B \rceil$ . Consider decompositions of the following form, with the polynomial bounds and implied exponents uniform in  $B$ . They cannot exist for every fixed  $B$  and all sufficiently large  $J$  depending on  $B$ . We require*

<span id="page-76-0"></span>
$$X^{\otimes t} = Z + G + L, \quad G \in 2^q \mathbf{Z} \text{ entrywise,} \quad \|L\|_F = J^{-\omega(1)}. \quad (16.3)$$

Here $J^{-\omega(1)}$ denotes an upper bound smaller than every inverse power of J. The required form of $Z$ is

$$Z = \sum_{j=1}^m c_j \bigotimes_{i=1}^t V_{ji}, \quad \log m \leq tg/100 + \text{poly} + O(\log t).$$

*Each  $V_{ji}$  has the format of  $X$  and a certificate with bound  $u_{ji}$ , with  $\sum_i u_{ji} \leq t(w - g/2)$  for every  $j$ . The bounds on the positive logarithms of the moduli of the  $c_j$  and of the certificate parameters may be  $(1 + t)^{O(1)} 2^{\text{poly}}$ .*

*Proof.* We need dyadic entries in the sum with small spectral bound to apply (1.1) to  $Y = X^{\otimes t}$ . Fine rounding controls the Frobenius error but can introduce many fractional digits. First round the parameters and put their signed binary expansions in a common variable. Truncating the resulting Laurent polynomial controls the denominator. We then express that truncation by interpolation so the polynomial certificates still bound its value.

*Round the parameters and preserve real coefficients.* Take real parts in (16.3). This at most doubles the number of terms representing  $\operatorname{Re} Z$ , using the same integer polynomials with conjugate parameters and including the factor  $1/2$  in the scalars. Treat each halved scalar as a variable in its own right. This keeps the polynomials integral. The resulting entries have degree at most  $d$  and coefficient  $\ell^1$  norm at most  $2^h$ , with  $d, h$  polynomially bounded in  $J, t$ . This follows by adding the degrees and logarithmic norms of the  $t$  factors and allowing  $\log(2m)$  extra bits for the sum.

Let  $s = \lceil 2^{J^C} \rceil$  with  $C$  a sufficiently large fixed integer independent of  $B$ . Round real and imaginary parts to  $s$  binary places, preserving conjugate pairs. If the parameter moduli are at most  $2^M$  with  $M \geq 1$ , telescoping each monomial bounds the error per entry by  $2^{h+1-s} d 2^{d(M+1)}$ . We may take  $C$  so that  $s$  dominates  $d(M+1) + h$  by a superpolynomial factor for every fixed  $B$ . The Frobenius error is then  $J^{-\omega(1)}$ , since  $\log D_{X^{\otimes t}} \leq t \text{ poly}$ .

*Truncate the Laurent polynomial.* Replace the radix 2 in every rounded signed binary expansion by one common variable  $z$ , using conjugate digits for conjugate pairs. The resulting Laurent tensor  $W(z)$  gives the rounded approximation to  $\operatorname{Re} Z$  at  $z = 2$ . Its exponents lie in  $[-ds, ds]$  since  $M + 1 < s$  for large  $J$ . Its coefficient tensors are integral, as the digits are Gaussian integers and the sum is invariant under coefficientwise conjugation. Their Frobenius norms are at most  $D_{X^{\otimes t}}^{1/2} 2^h (O(s))^d$  by the digit  $\ell^1$  bounds. Thus their positive logarithms are polynomially bounded in  $J, t$ .

<!-- page 78 -->

Set  $b = \lceil P^{1/20} \rceil$ . Thus  $b/q \rightarrow 0$  even though  $b$  grows faster than every power of  $J$ . Discard exponents below  $-b$  and evaluate at 2 to obtain  $Z_0$ . The discarded tail has norm at most

$$2^{-b} \max_j \|[z^j]W(z)\|_F = J^{-\omega(1)},$$
since  $b$  dominates every polynomial in  $J, t$  for fixed  $B$ . Hence  $Z_0 \in 2^{-b}\mathbf{Z}$  entrywise and the new error  $L_0$  is still  $J^{-\omega(1)}$  in norm.

The difference  $L_0 = X^{\otimes t} - G - Z_0$  belongs to the same grid. We now have both the accuracy and the denominator we need. The shortened sum need no longer be a specialization of the original certificate, so we recover it from several specializations.

*Compare the upper and lower bounds.* Truncation followed by evaluation is a linear functional on the Laurent polynomials in the indicated range, so it is a linear combination of at most  $2ds + 1$  evaluations of the full family away from zero. Indeed  $z^{ds}W(z)$  has degree at most  $2ds$ . Every evaluation still uses the same polynomial families, with the radix changed in the parameters. Each evaluation is a sum of at most  $2m$  products of value at most  $t(w - g/2)$  each. By (16.2),

$$\mathcal{P}(Z_0) \leq t(w - g/2) + 3(\log m + \log(4ds + 2)).$$
For the lower bound, with  $Y = X^{\otimes t}$  both  $\alpha$  and  $\beta$  in (1.1) are  $J^{-\omega(1)}$ , whence  $\mathcal{P}(Z_0) \geq tw - O(1)$ . Here the error fractions multiply at most  $3t \log D_X$ , polynomial in  $J$  for fixed  $B$ . The upper bound is at most  $tw - 47tg/100 + \text{poly} + O(\log t)$ , with the polynomial independent of  $B$ . Choosing  $B$  large enough gives the contradiction.  $\square$ 

<span id="page-77-0"></span>**16.2. Choosing the trace multiplier.** Our number field  $K$  may vary with  $J$ . Write  $r = [K : \mathbf{Q}]$  and assume  $\log r, \log |\text{disc } K|^{1/r} \leq \text{poly}$ . For a place  $v$  over a place  $v_0$  of  $\mathbf{Q}$ , use the absolute value extending the standard one on  $\mathbf{Q}_{v_0}$  and put  $d_v = [K_v : \mathbf{Q}_{v_0}]/r$ . The weight of a set of places is the sum of their  $d_v$ . For a finite tuple  $A$  over  $K$ , such as all the entries of a tensor or all the coefficients of a family, put

<span id="page-77-1"></span>
$$(16.4) \quad h_v(A) = \log \max(1, \max_{a \in A} |a|_v), \quad \text{size}(A) = \max_{|v| \infty} h_v(A) + \sum_{a \in A} d_v h_v(A).$$

The finite term is the logarithm of the  $r$ -th root of the norm of the joint denominator ideal  $\{x \in \mathcal{O}_K : xA \subseteq \mathcal{O}_K\}$ . Over  $\mathbf{Q}$  this is the binary logarithm of the least common denominator of all the entries: a denominator common to several entries is counted only once. Each part of the size of a product is at most the sum of the corresponding bounds for the factors. In sums one may add the bounds and the logarithm of the term count. More generally, evaluating integer polynomials of degree at most  $D$  and coefficient  $\ell^1$  norm at most  $M \geq 1$  on the same tuple gives size at most  $D$  size( $A$ ) +  $\log M$ , jointly over the polynomials.

For K = Q, prescribing integral congruences first leaves an arithmetic progression. A real interval long enough to meet every translate of this progression permits a simultaneous choice. The following covering estimate plays the same role over K. The small balls at the distinguished and suppressed archimedean places contribute negative terms to the sum of log radii. Larger balls at places with certified approximations supply positive terms.

<span id="page-77-2"></span>Lemma 16.3 (Covering). At every place v prescribe a closed ball in Kv of radius 2 rv , with radius in the value group at the finite places and with ball OKv at almost all finite places. There exists an element of K belonging to all the balls if

$$\sum_v d_v r_v \geq \log(r | \text{disc } K |^{1/r}).$$

Proof. Encode the finite balls by an ideal. After clearing denominators, the Chinese remainder theorem combines the finite conditions. Undoing the scaling gives a coset of a fractional ideal

<!-- page 79 -->

**b.** Its absolute norm is  $2^{-r} \sum_{v \neq \infty} d_v r_v$ . Choose a representative of this coset and subtract its images from the archimedean centers. It remains to find a point of  $\mathbf{b}$  in the translated balls. *Scale the archimedean coordinates and bound the dual lattice.* In the canonical Minkowski space use the usual coordinate at real places and  $\sqrt{2}$  times the real and imaginary coordinates at complex places. Put  $D = \text{diag}(2^{r_v})$ , repeating the factor for a complex pair, and let  $L$  be the image of  $\mathbf{b}$  in this space scaled by  $D^{-1}$ . Complex conjugation in each complex coordinate turns the real Euclidean pairing in these coordinates into the field trace pairing. The dual lattice of the unscaled image of  $\mathbf{b}$  is therefore the conjugate image of  $\mathbf{b}^{-1} \mathfrak{D}_K^{-1}$ , where  $\mathfrak{D}_K$  is the different. Scaling the first lattice by  $D^{-1}$  scales its dual by  $D$ . Every nonzero  $x$  in that ideal has  $|N_{K/\mathbf{Q}}(x)| \geq (N \mathbf{b} \mid \text{disc } K|)^{-1}$ . Write  $\lambda_1(L^*)$  for the shortest length of a nonzero dual lattice vector. The arithmetic–geometric mean inequality on the squared, scaled absolute values at the  $r$  embeddings gives

$$\lambda_1(L^*) \geq \sqrt{r} \frac{\prod_v |_{\infty} (2^{r_v})^{d_v}}{(\text{N} \mathfrak{b} \mid \text{disc } K) |^{1/r}}.$$

Substitute the norm of  $\mathbf{b}$ . The right hand side becomes  $\sqrt{r} 2\sum_v d_v r_v / |\operatorname{disc} K|^{1/r}$ , at least  $r^{3/2}$  by hypothesis. We only need  $\lambda_1(L^*) \geq r$ .

*Cover the scaled space by lattice translates.* Banaszczyk's transference theorem [3, (2.2), p. 632], applied to  $L^*$ , bounds the covering radius of  $L$  by  $r/(2\lambda_1(L^*))$ . Hence the covering radius is at most one. Take a lattice point within distance one of the scaled, translated center. Undo the scaling and add back the coset representative. Each real coordinate then meets its prescribed bound, as does each complex pair since its coordinates were enlarged by  $\sqrt{2}$ .  $\square$ 

**16.3. Archimedean transfer.** At the distinguished embedding there are two possible targets. The first is  $X$  itself. The second is a congruent integral tensor  $Y$ , whose norm can far exceed  $\|X\|_F$ . Directly taking a tensor power could multiply a small error by  $\|Y\|_F^{t-1}$ . The proof uses a truncated correction in the congruence case so every discarded term contains many small factors. At each embedding with the smaller certificate bound, a second truncation keeps most factors within the sharper upper bound on the spectral value.

<span id="page-78-0"></span>**Theorem 16.4** (Archimedean transfer). *With  $X, w, P, K$  as in Sections 16.1 and 16.2, let  $1/\text{poly} \leq g = o(1)$  and  $P \leq H \leq 2^{\text{poly}}$ . There is no sequence of tensors  $T$  over  $K$  of size at most  $H$  in the format of  $X$  satisfying all the following conditions.*

- (i) For every embedding  $\sigma : K \rightarrow \mathbf{C}$ , the tensor  $\sigma(T)$  has a certificate with bound  $w + 1$ .
- (ii) At one embedding  $\iota$ , called the special embedding,  $\|\iota(T) - X\|_F \leq 2^{-P^{1/5}}$ .
- (iii) At archimedean places of total weight  $\rho > 0$  excluding the place of  $\iota$ ,  $T$  admits approximations to  $Q$  bits by tensors admitting certificates with bound  $w - g$ , where

(16.5)  $Q \leq 2^{\text{poly}}, \quad \rho Q \geq H/g^4$ .

*The same conclusion holds if condition (ii) is replaced by the following one. For some  $H_0$  with  $P \leq H_0 \leq H$  there is an integer tensor  $Y$  admitting a certificate with bound  $w + 1$  such that, for  $q = \lfloor P^{1/10} \rfloor$ ,*

$$Y \equiv X \pmod{2^q}, \quad \|Y\|_F \leq 2^{H_0}, \quad \|\iota(T) - Y\|_F \leq 2^{-H_0/g^4}.$$
*Proof.* Fix a positive integer  $B$ , and take  $t$  and  $q$  from Lemma 16.2. Put  $k = \lfloor g^2 t \rfloor$ . We allow at most  $k$  corrections in the tensor power at the special embedding and then at most  $k$  further corrections at each place in condition (iii). In each resulting product at least  $t - 2k$  factors then have a certificate bound that falls short of the value of the geometric functional on the target by  $g$ . The choice of  $k$  serves two purposes. The increase in the sum of the bounds for the

<!-- page 80 -->

exceptional factors is at most  $2k(1+g) = o(tg)$ , while each omitted term in either expansion contains more than  $g^2t$  small factors.

*Approximate the target by a tensor over  $K$ .* In the first case set  $Y = X$  and  $U = T^{\otimes t}$ . In the congruence case set

$$(16.6) \quad U = \sum_{j=0}^k [z^j](T + z(Y - T))^{\otimes t}.$$

Thus  $U$  is a tensor over  $K$  in both cases. We claim

$$\|\iota(U) - Y^{\otimes t}\|_F = J^{-\omega(1)}.$$

In the first case, telescoping gives the upper bound  $t(\|X\|_F + 1)^{t-1}2^{-P^{1/5}}$ , which suffices since  $\log \|X\|_F \leq \text{poly}$ . In the second case the full sum at  $z = 1$  gives  $Y^{\otimes t}$ . Every discarded term contains more than  $g^2t$  small differences. Their total norm is at most

$$2^{t+t(H_0+1)-g^2tH_0/g^4},$$

which proves the claim.

The trace will also require a size bound on this same tensor. At every archimedean embedding  $\sigma$  we have  $\|\sigma(U)\|_F \leq 2^{2tH}$  for large  $J$ , by the size bound on  $T$ , the format bound, and  $\|Y\|_F \leq 2^H$ . The finite term of (16.4) for  $U$  is at most  $tH$  by integrality of  $Y$ .

*Preserve the smaller bound at the selected embeddings.* At an embedding  $\sigma$  over a place in condition (iii) write  $\sigma(T) = V + E$ , where  $V$  has a certificate with bound  $w - g$  and  $\|E\|_F \leq 2^{-Q}$ . We call the places in (iii) and the embeddings over them *selected*. At a complex place the same integer-coefficient certificate, evaluated at the conjugate parameters, works at the other embedding. Keep each factor  $Y - \sigma(T)$  from the first truncation intact and expand only the  $\sigma(T)$  factors as  $V + E$ , retaining terms with at most  $k$  occurrences of  $E$ . The sum  $Z_\sigma$  retained satisfies

$$(16.7) \quad \|\sigma(U) - Z_\sigma\|_F \leq 2^{3tH-g^2tQ}.$$

Indeed, each omitted term has more than  $g^2t$  errors, the remaining factors have norm at most  $2^{2H}$ , and there are at most  $3^t$  terms. Expand each retained difference, including  $E = \sigma(T) - V$ , as two terms. In each resulting product at most  $2k$  factors require the value bound  $w + 1$ . The sum of certificate bounds is at most

<span id="page-79-0"></span>
$$t(w - g) + 2k(1+g) \leq t(w - g/2).$$

The number of signed products is at most  $2^{2k}(\sum_{j=0}^k \binom{t}{j})^2$ . Its logarithm is  $O(tg^2 \log(1/g)) = o(tg)$  by the binomial entropy bound, also when  $k = 0$ .

*Choose the multiplier and take the trace.* Write  $e_\iota = [K_\iota : \mathbf{R}] \in \{1, 2\}$  for the local degree at the special place. A complex place contributes both conjugates to the trace, hence twice the real part. Since  $Y$  is real we want the scalar at the special place to be close to  $1/e_\iota$ .

Apply Lemma 16.3 to choose  $\xi \in K$ . At finite places require  $\xi$  to belong to  $2^q$  times the joint denominator ideal of  $U$ . At each selected place allow  $|\xi|_v \leq 2^{g^2tQ/3}$ . At the other archimedean places use radius  $2^{-4tH}$  about zero, except at the special place, where we use the same radius about  $1/e_\iota$ . The weighted sum of log radii is at least

$$-q - tH - 4tH + \rho g^2tQ/3 \geq -q - 5tH + tH/(3g^2).$$

This exceeds the covering threshold for large  $J$ .

The finite conditions on  $\xi$  put the entrywise trace  $\text{Tr}_{K/\mathbf{Q}}(\xi U)$  in  $2^q\mathbf{Z}$ , giving the divisible part of (16.3).

<!-- page 81 -->

To estimate the trace at infinity, separate the distinguished place, the selected places and the remaining archimedean places. The special place contributes  $Y^{\otimes t}$  up to an error of norm  $J^{-\omega(1)}$ . Each embedding over a remaining place contributes at most  $2^{-2tH}$  in norm by the bound on  $\sigma(U)$ . At each selected embedding the error after multiplication in (16.7) is at most  $2^{3tH-2g^2tQ/3}$ . These last two bounds remain negligible after summation over at most  $r$  embeddings since  $\log r \leq \text{poly}$  and  $g^2Q \geq H/g^2$ . Thus

$$Y^{\otimes t} = \text{Tr}_{K/\mathbf{Q}}(\xi U) - \sum \sigma(\xi) Z_\sigma + L, \quad \|L\|_F = J^{-\omega(1)}.$$

Since  $Y \equiv X \pmod{2^q}$ , subtracting  $Y^{\otimes t} - X^{\otimes t}$  from the trace still gives an integral tensor divisible by  $2^q$ . Thus  $G$  in (16.3) is this adjusted trace, and  $Z$  is the negative of the sum over selected embeddings. The logarithm of the number of products in the sum is at most  $\log r + o(tg)$ , and its multipliers  $c$  satisfy  $\log^+ |c| \leq g^2 t Q/3$ . As  $B$  varies, this gives a family of decompositions forbidden by Lemma 16.2.  $\square$ 

<span id="page-80-0"></span>Theorem 16.5 (Archimedean transfer for one flattening). Fix a cut in each target tensor X. Use the size, precision, format and place hypotheses of Theorem 16.4, including either form of approximation at the distinguished embedding. Replace the whole-plane supremum P throughout its hypotheses by the base-two logarithm of rank across the chosen cut. In particular w is that logarithmic rank for X, and a certificate bounds the rank of every assignment by 2 u . Then the same exclusion follows without the flat theorem, using Theorem 2.1.

*Proof.* The proof uses only the sum and product inequalities, invariance under nonzero scalars and the lower estimate for the modular decomposition. Matrix ranks are subadditive under sums and multiplicative under Kronecker products. Thus logarithmic rank obeys the required inequalities with the coefficient 1 in the sum rule. Conjugation preserves the rank of a matrix. The construction of  $U, \xi, Z_\sigma$ , the trace integrality, and the rounding and truncation in Lemma 16.2 go through with these rank bounds. We obtain  $X^{\otimes t} = Z_0 + G + L_0$  with the same divisibility, dyadic denominator and error parameters. In the notation of that lemma the upper bound becomes

$$\log \text{rank}(Z_0) \leq tw - tg/2 + \log m + \log(4ds + 2).$$

For fixed  $B$ , the relative error  $\|L_0\|_F/\|X^{\otimes t}\|_F$  and the ratio  $b/q$  are smaller than every inverse power of  $J$ . Apply Theorem 2.1 to the same cut in  $X^{\otimes t}$ . It gives  $\text{rank}(Z_0) \geq (1 - o(1))2^{tw}$ , so  $\log \text{rank}(Z_0) \geq tw - o(1)$ . Let  $t = \lceil J^B \rceil$  and choose  $B$  as in the modular obstruction so that the gap  $tg$  exceeds the losses in the upper bound. This is a contradiction.  $\square$ 

**16.4. Transfer through a finite prime.** The multiplier again isolates the distinguished contribution at infinity. This time the large radii needed for the covering estimate come from places above  $p$ . They can introduce denominators at those places, so we use the local polynomial approximants to correct the trace before applying the two-error bound.

We will expand the powered family in monomials, keeping the coefficient tensors over  $K$  and lifting only the scalars multiplying them at a finite place. To approximate the correction with the required spectral bound, we will express the same coefficient tensors in terms of evaluations at complex points. We fix a chart for both operations. For example, if the equation of the chart is  $b^2 = a$  with  $a \neq 0$ , a polynomial reduces to  $U(a) + bV(a)$ . Its values at the two square roots of  $a$  recover  $U(a)$  by averaging and  $V(a)$  by taking the difference and dividing by  $2b$ . This explains why the complex estimate below is required on every sheet.

**Parameter space.** Fix a prime  $p$ , a number field  $K_0$  with a chosen  $p$ -adic embedding, and a geometrically integral affine variety over  $K_0$ . Use fixed affine coordinates, with a generic point  $\theta$  valued in a fixed finite extension of  $\mathbf{Q}_p$  over this embedding. Here generic means that

<!-- page 82 -->

evaluation at  $\theta$  is injective on the coordinate ring. After restriction to a dense open set we may use a chart

<span id="page-81-2"></span>
$$F(a, b) = 0, \quad d(a) \neq 0, \quad (16.8)$$

where  $a$  is a tuple of independent coordinates,  $d$  is a nonzero polynomial in them,  $b$  is algebraic over them,  $F$  is monic in  $b$ , and its discriminant in  $b$  is invertible on  $d \neq 0$ . Indeed, choose a transcendence basis  $a$  among the coordinates. A generic  $K_0$ -linear combination  $b_0$  of the coordinates is a primitive element of the remaining finite separable extension. If  $f$  is its monic minimal polynomial and  $D(a)$  clears the denominators of  $f$ , take  $b = D(a)b_0$  and  $F(a, T) = D(a)^{\deg f} f(T/D(a))$ . The discriminant fixes where interpolation in  $b$  can use distinct roots. Invert it and the denominators in the expressions of the original coordinates in the power basis of  $b$ . Thus the original coordinates are fixed polynomials in  $a, b, 1/d(a)$ . We may include any fixed finite list of regular functions among them.

For each complex embedding of  $K_0$  fix a closed polydisc in the  $a$ -space with positive radii on which  $d$  does not vanish. Use normalized Lebesgue measure on it. The sheets over  $a$  are the  $\deg_b F$  distinct roots  $b$  of  $F(a, b)$  in the conjugate chart. In dimension zero the base consists of one point of mass one.

The set of complex points where the smaller certificate bound holds may depend on the desired precision. We need an interpolation bound depending only on the measure of the available set.

<span id="page-81-3"></span>**Lemma 16.6** (Interpolation on a set of positive measure). *Let  $E$  be a measurable subset of relative measure  $\lambda > 0$  in a fixed closed polydisc in  $\mathbf{C}^n$  with positive radii. For each integer  $D_1 \geq 0$  one can choose at most  $(D_1 + 1)^n$  points of  $E$  so that every coefficient of a polynomial of degree at most  $D_1$  is a linear combination of its values at these points. The positive logarithms of the moduli of the multipliers are bounded by*

<span id="page-81-1"></span>
$$O((D_1 + 1) \log((D_1 + 2)/\lambda)). \quad (16.9)$$

*Proof.* In one variable choose  $D_1 + 1$  points separated by at least  $c\lambda/(D_1 + 1)$  for a small fixed  $c > 0$ . The discs removed at each choice together have area less than that of the subset. Lagrange interpolation gives (16.9) by bounding the products of the inverse separations and the coefficient norms of the numerator polynomials.

In higher dimension, a set of relative measure at least  $\lambda/2$  in the first  $n - 1$  coordinates has last-coordinate fibers of relative measure at least  $\lambda/2$ , by Fubini. Choose the base evaluations inductively in that set and then interpolate in each of their fibers. This proves the bound since  $n$  is fixed. The case  $n = 0$  is immediate.  $\square$ 

We keep the chart equation  $F$  fixed. The polynomial tensors  $F_v$  in the next theorem may vary with the place and with  $J$ . Their values at the local points give approximations, while interpolation at complex points lets us apply the spectral bounds to approximations of the correction terms.

<span id="page-81-0"></span>**Theorem 16.7** (Transfer through a finite prime). *Use the conventions of Sections 16.1 and 16.2 and the fixed parameter space above. Let  $K$  contain  $K_0$ , let  $1/\text{poly} \leq g = o(1)$ , and suppose*

$$P \leq H \leq P \text{ poly,} \quad Q/P \text{ superpolynomial,} \quad \log Q \leq \text{poly.}$$

There is no sequence of tensors T over K in the format of X with the following properties.

(i) The size of  $T$  is at most  $H$  and  $\|\iota(T) - X\|_F \leq 2^{-P^{1/5}}$  at a special embedding  $\iota$ .

<!-- page 83 -->

(ii) *There is a set  $\Sigma$  of places of  $K$  over the chosen  $p$ -adic place of  $K_0$  of total weight at least  $1/\mathrm{poly}$ . For each  $v \in \Sigma$  take a realization  $\theta_v$  of the fixed point in  $K_v$  by a compatible local embedding. We have  $h_v(T) \leq H$  and*

$$\|T - F_v(\theta_v)\|_v \leq 2^{-Q}$$

for a polynomial tensor  $F_v$  over  $K$  in the original coordinates, of degree at most  $P$  and joint coefficient size at most  $Q\,\mathrm{poly}$.

(iii) For arbitrarily large fixed  $C$  and all sufficiently large  $J$  depending on  $C$ , the following holds for each  $v \in \Sigma$  and each embedding  $\sigma : K \hookrightarrow \mathbf{C}$ . There is a measurable subset of at least half the base measure in the corresponding polydisc such that, on every sheet over this subset,  $\sigma(F_v)$  can be approximated to  $QJ^C$  bits by a tensor with certificate bound  $w - g$ . The subset may depend on  $C$ , while the polynomials  $F_v$ , the gap  $g$  and all certificate bounds are independent of  $C$ .

Proof. We first isolate the distinguished tensor in the trace. Next we restore divisibility by lifting the finite-place approximants. Finally we use complex evaluations to approximate the correction tensors by sums of products with the required certificate bounds.

*Choose a multiplier for the distinguished contribution.* The finite approximation permits a large multiplier at places of  $\Sigma$ . At every other finite place the multiplier preserves divisibility from the outset. Fix a positive integer  $B$  and put  $t = \lceil J^B\rceil$ ,  $q = \lfloor P^{1/10} \rfloor$ ,  $m = 2^q$ , and  $U = T^{\otimes t}$ . As in Theorem 16.4, let  $e_\iota = [K_\iota : \mathbf{R}]$ . We choose  $\xi \in K$  by Lemma 16.3. At all archimedean places use the radius  $2^{-4tH}$  and target zero, except that the special target is  $1/e_\iota$ . At finite places outside  $\Sigma$  require  $\xi$  to lie in  $m$  times the joint denominator ideal of  $U$ . At each  $v \in \Sigma$  allow  $|\xi|_v \leq 2^{Q/3}$ , rounding down to the value group at a loss of at most  $\log p$  bits. The allowed contribution from  $\Sigma$  dominates  $5tH + q$  and the covering threshold since  $Q/H$  is superpolynomial. As in the proof of Theorem 16.4, this gives

<span id="page-82-2"></span>
$$X^{\otimes t} = \text{Tr}_{K/\mathbf{Q}}(\xi U) + L, \quad \|L\|_F = J^{-\omega(1)}. \quad (16.10)$$

The rational trace may have a power of p in its denominator.

*Construct local corrections.* For each  $v \in \Sigma$  we will construct a tensor  $M_v$  over  $K$  congruent to  $\xi U$  modulo  $mO_{K_v}$  at  $v$  and congruent to zero modulo  $m$  at every other finite place. The local inequality

$$\|\xi U - \xi F_v(\theta_v)^{\otimes t}\|_v \leq 2^{Q/3-Q+(t-1)H} \leq 2^{-q} \leq |m|_v$$

follows by telescoping, since both unpowered tensors have norm at most $2^H$ there. The ultrametric inequality takes the maximum of the $t$ bounds, so there is no factor of $t$. In particular the argument includes $p = 2$.

To construct  $M_v$ , first write the powered family in a fixed monomial basis. For fixed  $v$ , clear denominators on (16.8) and reduce powers of  $b$  modulo  $F$ . With  $\mu$  ranging over the remaining monomials and  $c_\mu$  the corresponding coefficient tensors, the identity in the coordinate ring is

$$d(a)^D F_v^{\otimes t} = \sum_\mu c_\mu \, \mu(a, b). \quad (16.11)$$

<span id="page-82-1"></span>Here  $D = O(Pt)$  and the  $\mu$  are monomials of degree  $O(Pt)$  with  $b$ -degree below  $\deg_b F$ . Their number is  $(Pt)^{O(1)}$ . The coefficient tensors  $c_\mu$  over  $K$  have joint size at most

$$Q \cdot \mathrm{poly} \cdot (1 + t)^{O(1)}. \quad (16.12)$$

<span id="page-82-0"></span>Indeed, the product has coefficient size at most  $t$  times the input coefficient size plus  $O(t \log(P+1))$  bits for term counts in a fixed number of variables. Substituting the fixed expressions for the coordinates and clearing the denominator add  $O(Pt)$  more bits. Reduction uses powers through  $O(Pt)$  of the fixed polynomial matrix representing multiplication by  $b$  in the basis

<!-- page 84 -->

 $1, b, \dots, b^{\deg_b F-1}$ . These powers have degrees  $O(Pt)$  and joint size  $O(Pt)$  by the same product estimate.

*Lift scalar coefficients and correct the trace.* We will keep  $c_\mu$  unchanged and approximate only the scalars multiplying them in  $\xi F_v(\theta_v)^{\otimes t}$ . Let  $\mathfrak{a}_v$  be the joint denominator ideal of the  $c_\mu$ . For each  $\mu$  use Lemma 16.3 to choose  $u_\mu \in K$  with local targets

$$\xi(\mu/d^D)(\theta_v)$$
 at  $v$ , 0 at every other finite place,

allowing errors in the localizations of mav. The finite conditions determine a coset of mav.

Here the coset representative can have arbitrarily large denominators at  $v$ . The required archimedean radii depend only on the ideal. Indeed, the finite places subtract  $q + r^{-1} \log N \mathbf{a}_v$  from the sum in Lemma 16.3. By (16.12) we can take equal radii about zero at the archimedean places and bound  $\log^+ |u_\mu|_w$  there by (16.12). Translating the finite ball changes its center but leaves its radius, hence the covering estimate, unchanged.

At every finite place  $w$ , multiplication by  $c_\mu$  takes the allowed scalar errors into  $m\mathcal{O}_{K_w}$  entrywise. By (16.11),  $M_v = \sum_\mu u_\mu c_\mu$  is therefore congruent to  $\xi F_v(\theta_v)^{\otimes t}$  at  $v$  and to zero elsewhere. The norm estimate above shows that  $\xi F_v(\theta_v)^{\otimes t}$  is itself congruent to  $\xi U$  at  $v$ , all modulo  $m$ . Consequently

$$G = \text{Tr}_{K/\mathbb{Q}} \left( \xi U - \sum_{v \in \Sigma} M_v \right) \in m\mathbb{Z} \quad \text{entrywise.}$$

Recover the coefficient tensors using all sheets. We now have the divisible tensor G. It remains to express the correction terms in the trace in the form required by Lemma 16.2. This is where we use the smaller certificate bound on complex points in condition (iii).

Fix  $v$  and  $\sigma$ . We claim that each  $\sigma(c_\mu)$  is a linear combination of  $(Pt)^{O(1)}$  evaluations of  $\sigma(F_v)^{\otimes t}$  over the subset in condition (iii), with multipliers  $c$  satisfying  $\log^+ |c| = O(Pt \log(Pt))$ . Group the monomials in (16.11) by their powers of  $b$ . We first recover the coefficient of each power as a function of  $a$ , then its individual coefficients.

Fix a base point  $a$  in that subset. Multiply each evaluation by  $\sigma(d)(a)^D$  and interpolate in  $b$  using all the sheets. Their roots are uniformly bounded and uniformly separated on the compact polydisc, since the polynomial is monic with nonvanishing discriminant. The inverse Vandermonde matrices are therefore uniformly bounded. This recovers the values of the coefficient polynomials in  $a$ , with the positive logarithms of the moduli of the multipliers bounded by  $O(Pt)$ .

Apply Lemma 16.6 to these polynomials in  $a$  with  $\lambda \geq 1/2$  and  $D_1 = O(Pt)$ . This recovers the individual  $\sigma(c_\mu)$  with the asserted bounds.

Bound the correction sum. Substituting the definition of G into (16.10) gives

$$X^{\otimes t} = G + \sum_{v \in \Sigma} \text{Tr}_{K/\mathbf{Q}}(M_v) + L.$$

For each embedding  $\sigma$  in each trace expand  $\sigma(M_v) = \sum_{\mu} \sigma(u_{\mu}) \sigma(c_{\mu})$  and replace the coefficient tensors by the linear combinations just obtained. The logarithm of the total number of terms is  $\text{poly} + O(\log t)$  since  $|\Sigma| \leq r$ ,  $\log r \leq \text{poly}$ , and  $\log P \leq \text{poly}$ . For each complex multiplier  $c$  in the expansion,  $\log^{+} |c|$  is bounded by (16.12).

On the fixed compact sets we have  $\log^+ \|\sigma(F_v)(a, b)\|_F \leq Q \text{ poly}$  by the format, size and degree bounds. Replace each unpowered evaluation by its certified approximation. Telescoping the  $t$  factors and including the multipliers and the term count gives a total error at most

$$2^{-QJ^C} + Q \cdot \text{poly} \cdot (1+t)^{O(1)}.$$

<!-- page 85 -->

For each fixed  $B$  choose  $C$  large enough to make this  $J^{-\omega(1)}$ . Each remaining product has sum of certificate bounds at most  $t(w - g)$ . The bounds independent of  $C$  include those on degrees coefficient norms and sizes of the given parameters in Definition 16.1. Thus the certificate bounds in Lemma 16.2 are independent of  $B$ . That lemma now gives the contradiction.  $\square$ 

**Corollary 16.8** (Finite-place transfer for one flattening). *Fix a cut in every tensor format of Theorem 16.7. Keep its arithmetic, geometric and approximation hypotheses for the parameter family, but use the base-two logarithm of the rank across this cut in place of the whole-plane supremum throughout, including in the polynomial certificates. Then the same exclusion follows without the flat theorem, using Theorem 2.1.*

Proof. The coefficient recovery and trace computation of Theorem 16.7 give a decomposition of the form used in Lemma 16.2, with certificate bounds for ranks across the fixed cut. The rounding proof of that lemma preserves these bounds because every radix evaluation is a sum of products with the same rank certificates. Use the lower estimate of Theorem 2.1 and the upper estimate for the logarithmic rank of a sum, exactly as in the proof of Theorem 16.5. These estimates give the same contradiction as t is taken to be a sufficiently large fixed power of J.

**Corollary 16.9** (Arithmetic transfer on a line). *Place all points of the target on a Euclidean line and use the supremum of the compatible ordinary complex values on that line in the polynomial certificates. With this interpretation, the transfer statements at archimedean and finite places in Theorems 16.4 and 16.7 hold using only a modular spectral line. The same normalization  $1 \leq \Delta(S) \leq 3$  and size, precision and place hypotheses apply.*

*Proof.* There is a modular spectral line by Proposition 5.7. As in the proof of Theorem 1.1 its compatible ordinary values extend to complex tensors, and the modular bound follows from Theorem 8.1 with  $k = 1$ . Every use of geometry in the proofs of Theorems 16.4 and 16.7 is a product or sum rule, a width normalization, or that modular bound. They therefore apply with the line values and certificates throughout.  $\square$ 

## 17. Spectral bounds for matrix products

<span id="page-84-0"></span>To apply the transfer theorems to a proposed approximant, we need a certificate bound below the value of the geometric functional on the target product of shared indices. We give a criterion for this strict inequality when the approximant comes from a matrix product. At selected steps copy a basis index to an output point, leaving the original index available for later steps. The resulting tensor remembers all the copies as well as both endpoints of the product. If some steps ignore part of the index we can sometimes send bits directly between the endpoints. We quantify the resulting gap for the transfer theorems, even when the steps have low-rank errors.

**17.1. A polynomial certificate from a circuit.** The matrices act on a complex space called the memory, with a product basis. Its tensor factors are called coordinate factors. Each size in bits is the base-two logarithm of a dimension. For output  $j$  let  $P_j(y)$  project onto value  $y$  of its designated factor, which has at least two values. Fixing all  $r$  outputs to a string  $\mathbf{y} = (y_1, \dots, y_r)$  leaves a matrix between the two endpoints, the slice

$$V_{\mathbf{y}} = L_{\text{out}} P_r(y_r) M_r \cdots P_1(y_1) M_1 L_{\text{in}}.$$

Here  $L_{\text{in}}, L_{\text{out}}$  are arbitrary rectangular endpoint maps and  $M_j$  combines all steps between outputs  $j - 1$  and  $j$ , starting after  $L_{\text{in}}$  for  $j = 1$ .

We compare the circuit tensor with a tensor  $X$  that copies preassigned output values. Index each endpoint by  $(h, \mathbf{x})$ , where  $h$  is an index shared only between the endpoints and  $\mathbf{x}$  is a

<!-- page 86 -->

string of possible output values. Use a wire for h and, for each output, a label shared by its point and the two endpoints. The slices of their product $X$ are

$$X_{\mathbf{y}} e_{h,\mathbf{x}} = \mathbf{1}_{\mathbf{x}=\mathbf{y}} e_{h,\mathbf{x}}. \quad (17.1)$$

The endpoint label $h$ may have just one value.

Let  $N \geq 1$  be the size in bits of the whole memory, including all auxiliary coordinate factors. Set  $s = J^\varepsilon$  for a fixed  $\varepsilon > 0$ . The size in bits of each endpoint index is in  $[N - s^{-60}, N]$ . There are at most  $s^5$  outputs. They occur in two successive phases A and B, either of which may be empty. Write  $b_A, b_B$  for the sums of the output sizes in bits in the respective phases. Thus the size of an endpoint is  $b_A + b_B$  plus the logarithm of the number of choices of  $h$ . In particular  $b_A + b_B \leq N$ .

Place the endpoints at  $O = (0, 0)$  and  $T = (1, 0)$ . Place the outputs in time order, with increasing abscissas, on the line

<span id="page-85-0"></span>
$$y = \eta(1 - x), \quad \eta^2 = s^{-50}/N. \quad (17.2)$$

The abscissas in each phase lie in an interval of length  $s^{-3}$  starting at  $a = 1/3$  for A and  $b = 2/3$  for B. Within each interval leave gaps of at least  $s^{-9}$  between outputs and at the ends. There is room since  $(s^5 + 1)s^{-9} < s^{-3}$  for large  $J$ . The point width lies between 1 and 3 by the endpoint distance and the length of the path visiting the outputs. Write  $w = \mathcal{P}(X)$  for the value of the geometric functional on the target.

The number of steps and the logarithms of the dimensions are bounded by fixed polynomials in the parameter  $J$  of Section 16.1. For the certificates, require  $\log^+ \|\cdot\| \leq 2^{\text{poly}}$  on the endpoint matrices and on each combined step  $M_j$  in the bases giving the indicated slices. If the step is expressed as a sum, impose the bound on each summand in those bases as well.

Sending the whole memory through the output points gives weighted wire length at most  $N(1+O(\eta^2))$ , whereas  $w \geq N-s^{-60}$ . Using all matrix entries as independent variables therefore gives a certificate with bound  $w + 1$ . Indeed, each entry has degree at most  $r + 2$  and at most  $2^{(r+1)N}$  paths of memory indices. To obtain a bound below  $w$ , assign  $M_j$  to the phase of output  $j$ . The restrictions below concern one presentation giving all slices. We impose rank bounds on the combined steps because errors from separate factors can add in the product.

The sharper bound comes from a restriction on which coordinates a step can distinguish. We describe it using the following coordinate factors in the memory.

• Two controllers C, D have arbitrary finite label sets.  
• Two followers E, F each consist of a list of scalar labels in finite cyclic groups. The controllers determine translations of these labels during phase A.  
• The auxiliary factor contains the coordinate factors used for outputs and may contain a slot coordinate factor k disjoint from all copied coordinate factors. Its value selects the translations in phase A. An absent slot has just one possible value.

Write  $n_C, n_D, n_E, n_F, n_{\text{aux}}$  for the sizes in bits and  $m$  for the total number of follower scalars.

A *read* preserves the four label values in  $C, D, E, F$ . For each tuple of these labels it acts by a matrix on the auxiliary factor, subject to the following rules.

- • In A the read preserves  $k$ . On the block at  $k$  the matrix may depend only on

$$k, \qquad E + \mu(k, C), \qquad F + \nu(k, C, D).$$

The masks  $\mu, \nu$  are arbitrary functions into the respective products of cyclic groups, fixed throughout  $A$ .

• In B the matrix may depend only on C, E. It may mix the slots.

These matrices may vary from step to step. A correction to a read can act on the full memory. Its relative rank is its rank divided by $2^N$, before projection.

<!-- page 87 -->

<span id="page-86-2"></span>**Lemma 17.1** (Spectral bound for a two-phase circuit). *Use the whole-plane supremum  $\mathcal{P}$  of Theorem 1.1. Fix  $M \geq 1$ . There is a constant  $c > 0$  depending only on  $M$  with the following property. In the circuit format above suppose that*

<span id="page-86-1"></span><span id="page-86-0"></span>
$$\begin{aligned} n_{\text{aux}} \leq N/s^2, \quad n_D \geq N/s, \quad n_F \leq Mn_D, \quad (1+m) \log J = o(n_D), \quad & (17.3) \\ b_A \geq n_E + n_F - cn_D, \quad b_A + b_B \geq N - cn_D. \quad & (17.4) \end{aligned}$$

Suppose all prime divisors of the two controller cardinalities and of the follower group orders are polynomially bounded in  $J$ . Suppose in one such presentation each  $M_j$  in the slice formula is the sum of a read and a correction of relative rank at most  $s^{-3000}$ , with the norm bounds above in that presentation. Then the circuit tensor has a certificate with bound

$$w - g, \quad g = s^{-52}$$

for all sufficiently large $J$. In the case of phase B alone with no followers, the reads depend only on $C$, and any fixed $0 < c < 1$ is admissible.

The output in A can fall short of the size of the followers by at most  $cn_D$  bits. By (17.4) the same bound applies to the shortfall of all the outputs together from  $N$ . Yet the reads in B cannot distinguish  $D$  or  $F$ . We first compute how much this limited access saves in the excess over the unit chord when half of each label travels directly between the endpoints. A read might need the whole label, including the missing half. To supply it we encode the missing digits in differences between successive values of the digits visiting the read.

<span id="page-86-3"></span>**17.2. Weighted wire length for prescribed routes.** We call the points of each phase a cluster. A route connects the points at which a coordinate factor is used. Each segment carries a wire of dimension equal to that of the routed factor. Place each read on the line (17.2) just before its output in the same cluster. Keep all points, including the cluster starts, at horizontal separation at least  $s^{-10}$ . Write  $P_A, P_B$  for the points on the line at  $a, b$ . A route visiting a cluster passes through its start and all its points in order. Include the start even for an empty cluster. We will change basis between phases. For the change that removes the translate of  $F$ , choose a point between the two clusters. Fix a small constant  $\delta > 0$  and put

$$R = (b - \delta, \eta(b - \delta)/2).$$

The point  $R$  lies on  $OP_B$  and its abscissa is between the two clusters. Insert identity steps at  $R$  and at  $P_B$ . In the changed basis these steps remove the translations of  $F$  and  $E$ , respectively. We call them resets.

For each of the four labels, allocate two factors. Send one along the chord  $OT$  and the other along a path through the points at which it is needed. Each factor carries half the bits of its label, allowing a total absolute discrepancy of  $o(n_D)$  bits from these halves. Send the entire auxiliary factor along its detour. With the endpoints omitted, the detours in Figure 5 are

$$\begin{array}{llll} E & \longrightarrow \text{A, then B} & \qquad F & \longrightarrow \text{A, then } R \\ C & \longrightarrow R\text{, then B} & \qquad D & \longrightarrow R \\ \text{Auxiliary factor} & \longrightarrow \text{A, then } R\text{, then B.} & & \end{array}$$

At  $R$ , removing  $\nu$  from  $F + \nu(k, C, D)$  uses both controller values and the slot. At  $P_B$ , removing  $\mu$  from  $E + \mu(k, C)$  uses  $C$  and the slot. The detouring part of  $D$  is last used at  $R$  and goes directly from there to  $T$ .

<!-- page 88 -->

*[Diagram: Figure 5. Points O (left) and T (right) joined by a dashed horizontal chord labelled "chord". P_A lies high above the left part of the chord and P_B slightly above it to the right; R lies on segment O-P_B. Solid segments: O to P_A (bold) labelled E,F; P_A to P_B (thin) labelled E; P_A to R (bold) labelled F; R to P_B (bold) labelled C; P_B to T (bold) labelled C,E; O to R (thin) labelled C,D; R to T (thin) labelled D,F.]*

<span id="page-87-0"></span>FIGURE 5. Routes from  $O$  to  $T$ . The bold route carries the auxiliary coordinate factor. A label on a solid segment indicates which detour bits use that segment. The other bits follow the dashed chord. The clusters are represented by their first points  $P_A, P_B$ . Vertical distances and the horizontal separation from  $R$  to  $P_B$  are exaggerated.

**The excess over the chord.** Let  $L = \sum_e \ell_e \log d_e$  be the weighted wire length on these routes, where wire  $e$  has length  $\ell_e$  and dimension  $d_e$ . To compare  $L$  with  $w$ , we use the length of the path through  $(x, \eta(1-x))$  from  $O$  to  $T$ . This length is

$$\sqrt{x^2 + \eta^2(1-x)^2} + (1-x)\sqrt{1 + \eta^2} = 1 + 2\eta^2 h(x) + O(\eta^4), \quad h(x) = \frac{1-x}{4x},$$

uniformly for  $x$  in the clusters. Put  $h_A = h(a) = 1/2$  and  $h_B = h(b) = 1/8$ . A bit shared by the endpoints and the point at abscissa  $x$  contributes half the sum of this path length and the unit chord to  $w$ . Its excess over one is therefore  $\eta^2 h(x) + O(\eta^4)$ , just as if half the bits took the detour and half took the chord. By the shared-label value formula (16.1),

<span id="page-87-1"></span>
$$w = N + \eta^2(h_A b_A + h_B b_B) + o(\eta^2 n_D). \quad (17.5)$$

Indeed the errors from the endpoint dimension, cluster widths and Taylor expansion total  $O(s^{-60} + \eta^2 N s^{-3} + N \eta^4)$ , which is  $o(\eta^2 n_D)$  by (17.3).

For an exact half split, the detour of  $E$  therefore adds  $\eta^2 h_A + O(\eta^4)$  above the chord per bit of  $E$ . The detour of  $C$  adds  $\eta^2 h_B + O(\eta^4)$  per bit of  $C$ , since  $R$  is on  $OP_B$ .

For  $F$ , inserting  $R$  between the last point of A and  $T$  displaces a point on that segment vertically by  $-3\eta\delta/2$ . As a function of this displacement, the sum of the two lengths has derivative zero at zero and uniformly bounded second derivative, since both horizontal spans are bounded below. This adds  $O(\eta^2\delta^2)$  to the length per bit. For  $D$ , with  $x = b - \delta$ , the half excess is

$$\begin{aligned}\frac{\sqrt{x^2 + (\eta x/2)^2} + \sqrt{(1-x)^2 + (\eta x/2)^2} - 1}{2} &= \eta^2 \frac{x}{16(1-x)} + O(\eta^4) \\ &= \eta^2 \left( h_B - \frac{9\delta}{16} + O(\delta^2) \right) + O(\eta^4).\end{aligned}$$

Thus the reduction in length for  $D$  is linear in  $\delta$ , while the increase for  $F$  is quadratic. The auxiliary route has excess  $O_\delta(\eta^2)$  per bit. The discrepancy in the splits of the labels contributes  $o(\eta^2 n_D)$  since it affects only the excess.

Subtracting the weighted wire length L from (17.5) gives

$$\begin{aligned}\frac{w-L}{\eta^2} \geq{} & (h_A - h_B)(b_A - n_E - n_F) + h_B(b_A + b_B - N) \\ & + \frac{9\delta}{16}n_D - O\big(\delta^2(n_D + n_F)\big) - O_\delta(n_{\text{aux}}) + o(n_D).\end{aligned}$$

<!-- page 89 -->

Here we used  $N = n_C + n_D + n_E + n_F + n_{\text{aux}}$  to collect the terms with coefficient  $h_B$ . The first line is at least  $-h_A c n_D$  by (17.4). Reduce  $\delta$  in terms of  $M$  so that the linear decrease for  $D$  dominates the quadratic excess, using  $n_F \leq M n_D$ . Then take  $c$  small in terms of  $\delta$  so that the possible loss  $h_A c n_D$  is smaller than the remaining saving. The remaining auxiliary error is negligible since  $n_{\text{aux}} = o(n_D)$ . These choices give

<span id="page-88-0"></span>
$$(17.6) \quad w - L \gg \eta^2 n_D \geq s^{-51}.$$

**Phase B alone.** With no followers and only B, send all of  $D$  on the chord, split  $C$  as before and take the auxiliary factor through B. The resets are unnecessary, and

$$\frac{w-L}{\eta^2} = h_B(b_B - n_C - 2n_{\text{aux}}) + o(n_D) \geq h_B((1-c)n_D - n_{\text{aux}}) + o(n_D).$$

This proves (17.6) for any fixed $0 < c < 1$ in this case.

**Local sum before contraction.** Suppose each read and reset acts just on factors visiting its point, plus a correction of relative rank at most  $s^{-2000}$  on the whole memory. Adding corrections after contracting the circuit would apply the sum rule on a set containing  $O$  and  $T$ , of width at least one. We can make that width small by adding each correction close to its step, keeping the output projections exact.

Cut all routes at both boundaries of a vertical slab of horizontal thickness  $\tau = s^{-11}$  centered on the step. These slabs are disjoint and contain no output points. Keep the cut indices free. The term acting only on the factors present at the step has value at most the contribution of that slab to  $L$ . Every route projects horizontally onto the whole slab, so the contribution is at least  $N\tau$ . For a nonzero correction bring all the incoming wires to a point at height zero a third of the way across the slab. Bring the outgoing wires to height zero two thirds of the way across. Factor the correction between the two points through a wire of log dimension at most  $N - 2000 \log s$ . The incoming and outgoing wires contribute at most  $\tau/3 + O(\eta^2/\tau)$  per bit on each side. The total weighted wire length for the correction is at most

$$N\tau - \frac{2000}{3}\tau \log s + O(N\eta^2/\tau) \leq N\tau - 600\tau \log s,$$

since  $N\eta^2/\tau = s^{-39}$ . All cut points lie on two vertical segments of length  $O(\eta)$ , one on each boundary. A path through these points has length  $\tau + O(\eta) \leq 2\tau$ . Hence the width  $\Delta$  of the points of the sum is at most  $2\tau$ . Apply (16.2) to the two terms of the step. The increase above the weighted wire length allocated to this slab is at most

$$\Delta \log(1 + 2^{-600\tau \log(s)/\Delta}) = O(\tau s^{-300}).$$

With  $O(s^5)$  slabs the increase is  $O(s^{-306})$ . The intervening wires use the remainder of  $L$ , and all contractions and endpoint operations are local. By (17.6) these circuits have value at most  $w - s^{-52}$ .

## 17.3. Selecting the correct transitions by degeneration.

***Proof of Lemma 17.1.*** Encode the followers first, so that the controllers may still be consulted in full at the resets and in B. We will then encode the controllers using a second parameter.

**One unshifted label.** Write its two digits as  $u, v$ , ignoring range endpoints for the moment. Let  $\ell$  count the reads already made. Carry  $v$  on the chord, and carry  $z = u + \ell v$  on the detour. The next read must change  $z$  to  $u + (\ell + 1)v$ . Their difference reveals the missing digit. We sum over possible outgoing digits, weighting the transitions as follows. For a nonzero parameter  $t$ , a transition  $z \rightarrow w'$  suggests digits  $j = w' - z$  and  $i = z - \ell j$ . Use the block for  $(i, j)$  with weight

<!-- page 90 -->

 $t^{j^2}$ . Write  $A_t$  for the resulting matrix. At the two ends of the step use the encodings  $S_\ell$  and  $S_{\ell+1}$ , where

$$S_\ell e_{u,v} = t^{-\gamma_\ell(z,v)} e_{z,v}, \quad z = u + \ell v, \quad \gamma_\ell(z, v) = -2vz + \ell v^2.$$

Encoding subtracts the incoming  $\gamma_\ell$  from the exponent and decoding adds the outgoing  $\gamma_{\ell+1}$ .

Thus in  $S_{\ell+1}^{-1} A_t S_\ell$  the exponent is

$$j^2 + \gamma_{\ell+1}(w', v) - \gamma_{\ell}(z, v) = j^2 - 2v(w' - z) + v^2 = (j - v)^2.$$

Only j = v survives at zero. Thus the transition recovers the digit v that travelled on the chord, even though the read used only the old and new detour digits. For earlier uses of a square split into exponents at individual points to isolate an integer equation, see Strassen [39, proof of Theorem 6.6] and [30, Proposition 3.1].

**Repairing exceptional columns.** In finite ranges the encoding matrices  $S$  on either side of a step will be permutation matrices with their nonzero entries replaced by Laurent monomials. For the desired read or reset  $A$ , let the routed matrix  $A_t$  decode to  $D_t = S_{\text{out}}^{-1} A_t S_{\text{in}}$  tending to  $A$  except on input columns selected by a coordinate projection  $\Pi$ . If the original correction is  $K$  (zero for a reset), add

 $S_{\text{out}}(K + (A - D_t)\Pi)S_{\text{in}}^{-1}$   
to  $A_t$ . The added matrix has rank at most rank  $K + \text{rank } \Pi$ . The decoded step is now  $D_t(1 - \Pi) + A\Pi + K$ , with limit  $A + K$  even if  $D_t\Pi$  has poles. Adjacent encoding changes cancel in each slice as long as they commute with the intervening output projections. The endpoints absorb initial encoding and final decoding.

Digit sizes. We need most columns to lie far from a carry boundary. At a reset the point must also test whether the digit carried on the chord crosses a threshold. We make the first digit large compared with the second and send a few high bits of the second on the detour.

For a follower scalar of order  $d$  factor  $d = UV$  and use the representative  $u + Uv$ ,  $0 \leq u < U$ ,  $0 \leq v < V$ . For any large fixed power  $\Lambda = J^q$  choose

<span id="page-89-2"></span>
$$(17.7) \quad U/V \geq \Lambda, \quad H \mid V, \quad H \geq \Lambda, \quad \log(U/V) + \log H = O(\log J)$$
unless  $d$  has only  $O(\log J)$  bits. Indeed, if all prime factors are at most  $J^p$  and  $d \geq J^{2p}\Lambda^3$ , multiply them until  $U$  first reaches  $\sqrt{d\Lambda}$ . It overshoots by a factor at most  $J^p$ , leaving  $V \geq \Lambda$ . Take factors of  $V$  up to the first product  $H \geq \Lambda$ . Smaller scalars travel entirely by detour, translated until reset and then restored by inverse translation, with exponent zero.

Alongside the encoded digit  $z$  of range  $U$ , send the high digit  $\lfloor v/(V/H) \rfloor$  by detour to help identify carries. Send the remaining digit modulo  $V/H$  by chord. The detour carries  $\frac{1}{2} \log d + \frac{1}{2} \log(U/V) + \log H$  bits. Including the small scalars and the later controller splits, the total discrepancy from halves is  $O((m + 2) \log J) = o(n_D)$ .

Encoding the translated scalar. Use the original digits u, v as decoded labels throughout.

Before reset write  $u' + Uv'$  for the translated scalar. After reset take translation zero. For a mask  $a_0 + Ua_1$  with digits in the same ranges, set

<span id="page-89-1"></span>
$$(17.8) \quad \begin{aligned} c_0 &= \lfloor (u + a_0)/U \rfloor, \quad r_0 = u' - u = a_0 - Uc_0, \\ d_1 &= v' - v = a_1 + c_0 - V\mathbf{1}_{v+a_1+c_0 \geq V}. \end{aligned}$$

At fixed  $v$  the map  $u \mapsto u'$  is a permutation, and  $r_0, d_1$  are constant on each carry interval  $[0, a_0)$  and  $[a_0, U)$  in the  $u'$  coordinate.

<span id="page-89-0"></span>Let  $\ell$  increase by one at each read using the scalar, with value zero on both sides of its reset. Count all A reads and, for  $E$ , all B reads. Thus  $\ell$  starts at minus the number of A reads. Take (17.9) 
$$z = u' + \ell v', \quad \gamma = -2v'z + \ell(v')^2 + 2vr_0,$$

<!-- page 91 -->

reducing the first displacement modulo the length of the carry interval containing  $u'$  and taking  $z$  in that same interval. Use this representative in the second formula. At fixed controls and  $v$  this is a permutation since  $v'$  is constant on each interval. Add the exponents over scalars. Each unused scalar keeps the same encoding across a step. Reads in A and both resets preserve the slot. In B the masks have disappeared, so slots may mix. The encoding leaves all copied factors untouched and is independent of them, hence commutes with every output projection.

**Reads.** Leave the high digit of  $v$  fixed on the detour. Its remaining digit travels on the chord and is untouched. For a transition  $z \rightarrow w'$  require  $j = w' - z \in [0, V)$  and  $i = z - \ell j \in [0, U)$ . Use the block for the proposed translated scalar  $i + Uj$  with weight  $t^{j^2}$ , using the joint proposal and multiplying weights for several scalars. Only the detouring digits and auxiliary data are needed.

Exclude columns within  $10(1+|\ell|)V$  of the carry interval ends in the  $u'$  coordinate. On every other column, computing  $z$ , moving to any permitted  $w'$  and undoing the next shift stay inside that interval without wrap, since these moves have lengths at most  $|\ell|V, V, (1+|\ell|)V$ . Thus  $v', r_0$  stay fixed even for a wrong proposal. The decoded exponent is  $j^2 - 2v'(w' - z) + (v')^2 = (j - v')^2$ . Its unique zero has  $j = v', i = u'$  and restores the original decoded label. This transition is allowed by the same margin. All proposals must be correct for the sum of squares to vanish.

**Resets.** Here  $\ell = 0$ , so  $z = u'$  must become  $u$ . Using the slot and controllers at the reset gives  $u = (z - a_0) \bmod U$  and  $c_0$ . The term  $2vr_0$  in (17.9) cancels the part of the change in exponent that would require the full digit  $v$ . Indeed, since  $z = u + r_0$ , the change is

$$-2vu - (-2(v + d_1)z + 2vr_0) = 2d_1z.$$
Weight this transition by  $t^{-2d_1z}$  to decode to the identity. The remaining dependence of  $d_1$  on  $v$  in (17.8) is the threshold test  $v \geq V - a_1 - c_0$ . The high digit decides it except on at most one bin per carry. Use either outcome there and exclude those columns. The fraction excluded per scalar is at most  $2/H$  at reset and  $O((1 + s^5)V/U)$  at a read. These bounds are uniform in the controls. Summing over the polynomially many scalars and choosing  $q$  large gives total exceptional fraction at most  $s^{-3000}$  per step by (17.7). Apply the column repair above.

Splitting the controllers. Fix the first parameter at a nonzero value. The routed parts of the reads and resets preserve both controllers. They consult neither in phase A, both at the reset of F, and only C at the reset of E and in phase B. Each controller is thus needed only on its detour. Number its labels consecutively and repeat the construction with a second parameter and zero mask. Its counter starts at zero and advances at every point using it, including follower resets. The other routed factors can act according to the proposed labels. Even on ambiguous bins we specified a reset for every proposal. The square of the difference selects the correct one. Re-encode each first-stage correction as a single matrix between the two new bases. Its rank is unchanged however many controller values can be proposed. For phase B alone without followers, split only C and send all of D along the chord.

For nonzero parameters the routed terms now have the prescribed access. The original, follower and controller corrections together have relative rank at most  $3s^{-3000} \leq s^{-2000}$ , giving value at most  $w - s^{-52}$  by Section 17.2. Take the second parameter to zero with the first fixed and nonzero. This restores the circuit with its followers still encoded. Letting the first parameter tend to zero now restores the original slices. At each stage the Laurent limit rule of Section 16.1 applies at fixed circuit size without a uniform bound on exponents.

**The polynomial certificate.** For Definition 16.1, vary the original endpoint entries and read blocks, tying the variables of repeated blocks within each read. For a correction of rank  $r_j$  vary two factors of inner dimension  $r_j$ . At the given assignment choose the first to be an isometry

<!-- page 92 -->

onto the image of the correction, so both meet the norm bound. Tying the variables preserves the equalities between read blocks, and the inner dimensions cap the correction ranks. Hence the spectral value is at most  $w - s^{-52}$  at every assignment. The entries are integer polynomials of degree at most  $2r + 2$ . Each entry sums over at most  $2^{N(r+1)}$  choices of intervening memory indices. The sums and rank factorizations add a factor of at most  $(1 + 2^N)^r$ , so the logarithm of one plus the coefficient  $\ell^1$ -norm is  $O((r + 1)(N + 1))$ . Neither Laurent parameter enters this family.  $\square$ 

## Appendix A. The Gaussian cut formula for abelian codes

<span id="page-91-0"></span>In Section 2 the integral of logarithmic cut ranks gave the value of the geometric functional on a product of shared indices, although it failed to satisfy the sum bound for general tensors. We now show that the same integral gives the common spectral value for a larger class of tensors. Give the alphabet of a shared index a cyclic group structure. The equalities defining the shared index then describe a diagonal subgroup, and independent indices give products of such subgroups. The formula below allows an arbitrary subgroup of a product of finite abelian groups. It computes the value from the ranks of the matrices obtained by cutting the points with hyperplanes.

For a finite nonempty set  $J$ , finite abelian groups  $A_j$  and a subgroup (a *code*)  $C \leq \prod_{j \in J} A_j$ , put

$$T_C = \sum_{c \in C} \bigotimes_{j \in J} e_{c_j}$$

in standard bases over a field  $F$ . Write  $\pi_S$  for projection onto coordinates in  $S \subseteq J$  and  $r_T(S)$  for the rank of  $T$  across  $S \mid J \setminus S$ , one on trivial cuts if  $T \neq 0$ .

Fix any ordinary spectral system  $H$  on a whole Euclidean flat  $\mathbf{R}^d$  over  $F$ . Thus factors at the same point are grouped, and a common binary index on points  $P$  has value equal to their normalized mean width  $\delta(P) = W(P)$ . These systems exist over any field by [32, Theorems 1.1 and 5.3]. We write  $H(T; x)$  for the value with coordinate  $j$  at  $x_j$  and  $H_C(x) = H(T_C; x)$ . Here  $\log = \log_2$ .

<span id="page-91-2"></span><span id="page-91-1"></span>**Theorem A.1** (Gaussian cut formula). *For  $T = T_C$ , every such system gives*

$$(A.1) \quad H(T; x) = \frac{\sqrt{2\pi}}{2} \mathbb{E}_g \int_{\mathbb{R}} \log r_T(\{j : g \cdot x_j > t\}) dt, \quad g \sim N(0, I_d).$$

The rank in the integrand is the size of the state space at the cut. See Forney and Trott [19, display preceding Theorems 5.1–5.2] for the quotient at an arbitrary cut and [18] for the trellis construction. Explicitly, rTC (S) = |πSC| |πJ\SC| |C| .

Both formulas hold on translating C to an affine coset.

In particular the answer is independent of the spectral system. Dilating the placement scales the threshold intervals by the same factor, so the common value is the value of the geometric functional on the code tensor. For two points at distance  $s$  the expected length of the separating interval is  $s\sqrt{2/\pi}$ , giving  $H(T; x) = s\log_2 r_T$ . To measure the value with natural logarithms, set  $P_x(T) = (\ln 2)H(T; x)$  and use  $\ln r_T$  in (A.1), with the same prefactor.

Two earlier calculations over algebraically closed fields illustrate the formula. In characteristic p, the change of basis in [34, §8.1, Lemma 8.1] gives a prescribed sum modulo a power of p. Translating one coordinate makes the sum zero. For a finite abelian group G of order invertible

<!-- page 93 -->

in the field, a Fourier change of basis identifies the character-table tensor on a rectangle in [35, Theorem 2.2 and proof of Lemma 2.3] with the code tensor for  $\{(x, y, x, x + y) : x, y \in G\}$ .

First we compute the increase in  $H$  when each symbol is copied to translates of its point by the vertices of a polytope built as a sum of segments. The directions exposing a given vertex will have a fixed order of the projections  $g \cdot x_j$ . The bounds for gathering and distributing the symbols in these orders then give matching bounds for  $H_C(x)$ .

A.1. Copying a code along a segment. Recall that H is invariant under common translation.

By joint convexity (Lemma 3.2), writing  $x + y$  as a convex combination of  $mx/(m - 1)$  and  $my$  with weights  $1 - 1/m, 1/m$ , and using continuity gives

<span id="page-92-0"></span>
$$(A.2) \quad H(T; x+y) \leq H(T; x) + \limsup_{m \rightarrow \infty} H(T; my)/m.$$
For any polytope  $K$  write  $h_K(g) = \max_{x \in K} \langle g, x \rangle$ . The width  $\delta(K) = \sqrt{2\pi} \mathbb{E} h_K(g)$  is additive under Minkowski sums, since support functions add. By [32, Proposition 5.2] or Corollary 4.1, if a  $q$ -valued label is readable at every point of  $P \neq \emptyset$ , copying it to  $V$  increases  $H$  by at most

$$(A.3) \quad [\delta(P \cup V) - \delta(P)] \log q.$$
Let  $T_C^V(x)$  denote the tensor with  $c_j$  copied in the standard basis at all  $x_j + u$ ,  $u \in V$ , for finite nonempty  $V$ .

<span id="page-92-2"></span><span id="page-92-1"></span>**Lemma A.2** (Segment extrusion). *For every finite abelian subgroup code  $C$ , placement  $x$ , and displacement  $v$ ,*

$$H(T_C^{\{0,v\}}(x)) = H_C(x) + \|v\| \log |C|.$$
*Proof.* Write  $E$  for the left side and  $m = |C|$ . Split the placement into the list with both copies at  $x_j$  and the displacements  $0, v$ . The first has value  $H_C(x)$  by local duplication. At displacements  $0, qv$  the two points share a whole codeword, so the value is  $q\|v\| \log m$ . The upper bound follows by (A.2). Assume  $v \neq 0$  for the converse.

*Finding a long wire.* We will recover a wire carrying a whole codeword over distance  $n\|v\|$  and  $n - 1$  copies of the original code, with an increase in  $H$  bounded independently of  $n$ . Chain  $n$  tensors of value  $E$  translated by  $iv$ ,  $0 \leq i < n$ , with independent codewords  $c_i$ . At each interior layer  $x_j + iv$  map the two basis symbols locally to their difference, coordinate  $j$  of  $d_i = c_i - c_{i-1}$ . Gather the end words at  $0, nv$  along wires of weighted length at most  $2 \sum_j \|x_j\| \log |A_j|$ , using separate registers wherever points coincide. Project the ends onto the span of the word basis indexed by  $C$ , reversible by inclusion on this tensor. The change of variables  $(c_0, \dots, c_{n-1}) \mapsto (c_0, d_1, \dots, d_{n-1})$  is a bijection of  $C^n$ . The differences therefore vary independently, but the last word is  $c_0 + \sum_{i=1}^{n-1} d_i$ . With the  $d_i \in C$  fixed, the initial word is free and the end matrix is  $P_{\sum_i d_i}$ , where

$$P_a = \sum_{c \in C} e_{c+a} e_c^{\mathsf{T}}.$$

We need a common diagonal label at the two ends. In positive characteristic the translation matrices need not be diagonalizable. Simultaneous triangularization suffices. Extend to an algebraic closure preserving the spectral values on the finite point set by Proposition 3.1. The  $P_a$  commute and are invertible, hence are simultaneously upper triangular in a suitable basis. In that basis conjugate by  $\text{diag}(t^{m-1}, \dots, 1)$ . These are linear maps at the ends, multiplying entry  $(i, j)$  by  $t^{j-i}$ . At  $t = 0$  we retain just the diagonal with no increase in  $H$ . Indeed the interpolation argument of Section 16.1 applies over this infinite field to the chosen functional, with overhead  $\delta(S) \log(bk + 1)/k$  per copy for a polynomial of degree  $b$  on points  $S$  at power  $k$ . Since  $P_a P_b = P_{a+b}$ , each diagonal entry is a character  $\chi_\ell(a)$ , that is, a homomorphism from  $C$  into the multiplicative group. There are  $m$  indices even when some characters coincide.

<!-- page 94 -->

*Removing the character factors.* In addition to sharing  $\ell$  the ends contribute  $\prod_i \chi_\ell(d_i)$ . Copy  $\ell$  to every interior point. The enlarged hull lies in  $[0, nv] + K$ , where  $K = \text{conv}(\{0\} \cup \{x_j : j \in J\})$  so (A.3) bounds the increase in  $H$  by  $\delta(K) \log m$ . Each character extends to the product group. To extend  $\chi$  across a generator  $a$  of order  $h$  modulo the current subgroup, choose  $\chi(a)$  to be any  $h$ th root of  $\chi(ha)$ . The extension factors into coordinate characters. Multiply locally by their inverses using  $\ell$ , then erase the temporary copies of  $\ell$ . This leaves a size- $m$  wire between the ends and  $n - 1$  independent copies of  $T_C$  on their translated layers. These tensors are defined over  $F$ , so

$$n\|v\| \log m + (n - 1)H_C(x) \leq nE + O(1).$$
Divide by n and let n grow.

A zonotope is a Minkowski sum of finitely many segments.

<span id="page-93-1"></span>Corollary A.3 (Zonotope extrusion). If V is the vertex set of a zonotope Z, then

$$H(T_C^V(x)) = H_C(x) + \delta(Z) \log |C|.$$

*Proof.* By translation invariance we may take  $Z = \sum_i [0, v_i]$ . The code obtained by duplicating specified coordinates is still a subgroup code with  $|C|$  words. Successive applications of Lemma A.2 yield copies at every endpoint sum, increasing  $H$  by  $\sum_i \|v_i\| \log |C| = \delta(Z) \log |C|$ . Their convex hull is  $Z$ . Redundant copies at the same point are local. For each  $j$ , any remaining copies away from the vertices can be erased locally and restored from  $x_j + V$  without increasing  $H$ , by inequality (A.3).  $\square$ 

**A.2. Reading a code in projection order.** Set  $f(S) = \log |\pi_S C|$ , including  $f(\emptyset) = 0$ . Reading the coordinates in sequence splits  $f(J)$  into increments. The next lemma realizes each increment by a digit that can be read at one point, even though its decoding rule depends on the preceding symbols.

<span id="page-93-0"></span>**Lemma A.4** (Successive digits). *Fix an order on  $J$  and let  $S_j$  be the set of predecessors of  $j$ . There is a function of the single symbol  $c_j$  with  $m_j = |\pi_{S_j \cup \{j\}}C|/|\pi_{S_j}C|$  possible values, called its digit. The digits independently parametrize  $C$ . The digits through position  $j$  determine all the symbols through that position.*

*Proof.* The symbols allowed at  $j$  after specifying a feasible prefix form one coset of the group  $K_j = \pi_j \ker(\pi_{S_j|C})$ . Each coset has  $|K_j| = m_j$  elements. Choose a bijection from each such coset to  $\{1, \dots, m_j\}$ , and give a symbol its label in the bijection for its own coset. The label is readable from the symbol alone. When decoding, the prefix identifies the coset and its label selects exactly one continuation at this step. Induction gives a bijection onto the Cartesian product of the digit alphabets.  $\square$ 

For example, consider the code  $\{(c \bmod 2, c) : c \in \mathbb{Z}/4\}$  in  $\mathbb{Z}/2 \times \mathbb{Z}/4$ . Reading the parity first leaves two possibilities for the second symbol. With  $c \in \{0, 1, 2, 3\}$ , the digits can be taken as  $c \bmod 2$  and  $\lfloor c/2 \rfloor$ , of alphabet sizes (2, 2). In reverse order, reading  $c$  already determines its parity and the successive alphabet sizes are (4, 1).

For a standard Gaussian vector  $g$  in the placement space, put  $u_j = \langle g, x_j \rangle$ . Order the coordinates by decreasing  $u_j$ , breaking ties by a fixed order on  $J$ , and let  $a_j(g) = f(S_j \cup \{j\}) - f(S_j) = \log m_j$  in this order. These are greedy increments in the sense of [15]. Indeed,  $f$  is submodular because enlarging the prefix can only shrink the subgroup  $K_j$  in the proof of Lemma A.4.

<span id="page-93-3"></span><span id="page-93-2"></span>Proposition A.5 (Projection-order formula). For the tensor TC and every placement,

<!-- page 95 -->

support increment

![Scientific illustration: Vector diagram showing points tZ, p + tv, and (t + 1)v + Q.]()tZ  
p + tv  
(t + 1)v + Q

A vector diagram with a solid line from the bottom-left vertex to point tZ, a solid line to point p + tv, and a dotted line to point (t + 1)v + Q.

<span id="page-94-0"></span>Figure 6. Schematic view of a support increase. The filled points carry the label and the open points receive it. Projection onto the horizontal unit vector g extends the support by the indicated length. In the opposite direction the support is unchanged. The bound per bit is the increase in normalized mean width.

*Proof.* Both sides vanish in dimension zero. Otherwise form the hyperplanes  $\langle g, x_i - x_j \rangle = 0$  for  $x_i \neq x_j$ , adding coordinate hyperplanes so the normals span. Each open chamber has one order, including our fixed rule for ties. Choose one normal  $n$  per hyperplane and sum the segments  $[-n, n]$  to get a zonotope  $Z$  with vertex set  $V$ . Each chamber  $\Gamma_v$  exposes one vertex  $v$ , obtained by adding maximizing endpoints. In an interior direction of one chamber, the endpoints chosen in a different chamber are strictly suboptimal on at least one segment. Their sum has strictly smaller projection and hence gives a different vertex. Dilate until  $h_Z(g) > \max_j |u_j|$  for every  $g \neq 0$ , possible since 0 is interior.

*Directions contributing to a copy.* Different orders can give different digit lengths. We want the copies near  $v$  to contribute only in the directions whose order is the one at  $v$ . To arrange this we compare copies on  $tZ$  and  $(t + 1)Z$  as  $t$  tends to infinity. Suppose copies of a label are present at  $p + tV$  and we send it to  $(t + 1)v + Q$ , where  $Q$  is a fixed nonempty finite set. By inequality (A.3) the increase in  $H$  per bit is at most the width increase

$$D_{v,t}(p, Q) = \delta((p + tV) \cup ((t + 1)v + Q)) - \delta(p + tV).$$

Writing  $h_Q(g) = \max_{q \in Q} \langle g, q \rangle$  and  $[s]_+ = \max(s, 0)$ , the integrand in this width difference is

$$[t(\langle g, v \rangle - h_Z(g)) + \langle g, v - p \rangle + h_Q(g)]_+.$$
On  $\Gamma_v$  the first term vanishes. On any other open chamber it tends to  $-\infty$ . Figure 6 depicts this difference of support functions. The positive part is bounded by  $\|g\| \max_{q\in Q} \|v - p + q\|$ , independently of  $t$ . The chamber walls have Gaussian measure zero, so dominated convergence gives

$$(A.5) \quad \lim_{t \rightarrow \infty} D_{v,t}(p, Q) = \sqrt{2\pi} \mathbb{E} \mathbf{1}_{\Gamma_v}(g) [h_Z(g) - \langle g, p \rangle + h_Q(g)]_+.$$

A copy to  $v$  therefore contributes only on  $\Gamma_v$  in the limit. For a digit with  $m$  possible values we multiply this width increase by  $\log m$ .  $\square$ 

*Gathering the digits.* Start from  $T_C^{tV}(x)$ , of value  $H_C(x) + t\delta(Z)f(J)$  by Corollary A.3. For each  $v$ , produce the digits of its order locally from the symbols at  $x_j + tV$ . Send these digits to  $(t + 1)v$ . Write  $a_j^v$  for their lengths, the constant values of  $a_j(g)$  on  $\Gamma_v$ . Each vertex recovers the whole codeword, so erasing the temporary registers gives a diagonal indexed by  $C$ . Hence

$$(t + 1)\delta(Z)f(J) \leq H_C(x) + t\delta(Z)f(J) + \sum a_j^v D_{v,t}(x_j, \{0\}).$$
$$(t+1)\delta(Z)f(J) \leq H_C(x) + t\delta(Z)f(J) + \sum_{x,j} a_j^v D_{v,t}(x_j, \{0\}).$$

<!-- page 96 -->

In  $\Gamma_v$  the increment has limiting integrand  $h_Z(g) - u_j$ . Since  $\sum_j a_j^v = f(J)$ , the width terms cancel in the limit to give  $H_C(x) \geq \sqrt{2\pi} \mathbb{E} \sum_j a_j(g) u_j$ .

*Distributing the digits.* Conversely start from a diagonal indexed by  $C$  on  $tV$ . For each  $v, j$  send its digit to  $(t+1)v + Q_{v,j}$ , where  $Q_{v,j}$  consists of the positions of  $j$  and all later coordinates in that order. Every  $(t+1)v + x_i$  receives the prefix through  $i$ , so decodes  $c_i$ . Erasing the old registers yields the copied code, once per word. Thus

$$H_C(x) + (t+1)\delta(Z)f(J) \leq t\delta(Z)f(J) + \sum a_j^v D_{v,t}(0, Q_{v,j}).$$

Now  $h_{Q_{v,j}}(g) = u_j$  on  $\Gamma_v$ , giving  $h_Z(g) + u_j$  in the limit. The same cancellation proves the other direction.  $\square$ 

Proof of Theorem A.1. Translation of a code permutes the bases locally.

Write  $u_j = g \cdot x_j$  and put  $S_t = \{j : u_j > t\}$ . For fixed  $g$ , summation in its projection order gives

X aj (g)uj = f(J) min j uj + Z maxj uj minj uj f(St) dt.

These are two expressions for the Lovász extension of  $f$  at  $u$  [2, Definition 3.1, (3.1)–(3.3)]. Indeed the sum of the digit lengths above any threshold is  $f(S_t)$ . Apply this identity also to  $-g$ , changing the threshold from  $t$  to  $-t$ . The new cut is  $J \setminus S_t$  except when  $t$  equals a projected coordinate. The two minimum terms sum to  $-f(J)(\max_j u_j - \min_j u_j)$ . Add the identities and use Gaussian symmetry. By Proposition A.5, Equation (A.4) becomes

<span id="page-95-1"></span>
$$(A.6) \quad H_C(x) = \frac{\sqrt{2\pi}}{2} \mathbb{E}_g \int_{\mathbb{R}} [f(S_t) + f(J \setminus S_t) - f(J)] dt.$$

Tied projections cause no ambiguity since their entire group crosses the threshold at a single value of t.

Forney and Trott describe the states across a cut of a group code by cosets. For the quotient and its two one-sided descriptions see [19, Theorems 5.1–5.2 and preceding display]. Here we count the cosets directly. For each cut  $S \mid S^c$ , the nonzero rows of the flattening of  $T_C$  are indexed by  $\pi_S C$ . The possible columns for any such row form one coset of  $\pi_{S^c} \ker(\pi_S |_C)$ , of size  $|C|/|\pi_S C|$ . The supports of two rows are therefore identical or disjoint, and together the supports cover  $\pi_{S^c} C$ . After permuting rows and columns, the nonzero part of the matrix consists of disjoint all-ones blocks. Its rank over every field is the number of blocks, namely

$$(A.7) \quad r_{T_C}(S) = \frac{|\pi_S C| |\pi_{S^c} C|}{|C|}.$$
<span id="page-95-0"></span>The logarithm of (A.7) is the integrand of (A.6), giving (A.1).

Relation to entanglement entropy. Over C the equal-size blocks also give equal nonzero Schmidt coefficients for the normalized code tensor. In the group-orbit description, a nonidentity translation on either side of the cut takes the basis vector indexed by zero to an orthogonal vector. This verifies the sufficient condition (14) for equality in the entropy bound of [21, Corollary 2]. For codes over a prime field, Osthus [36, (4.9)–(4.10)] expresses the entropy in terms of the two projected ranks. Song and Cao [38, Supplement S3, §1.4, Lemma 1.5, p. 23] give the projection formula for subgroups of (Z/d) m.

<!-- page 97 -->

## Appendix B. Spectral values of scored exterior powers

<span id="page-96-0"></span>In each of n copies of a spanning list of columns, choose a basis. For each column record how often it was chosen. The determinant tensor below collects all choices with the prescribed multiplicities and retains their signs. Give each occurrence of a column a real score. We seek the largest sum of spectral value and score as the multiplicities vary. In the limit a single random linear functional on the points converts this problem into that of finding a maximum-weight basis of the original list of columns.

We measure spectral values in natural-log units and take the scores in the same units. For an ordinary spectral system on a whole Euclidean flat  $\mathbf{R}^d$  over a field  $K$ , with  $H$  still defined using binary logarithms, put

$$P_x(T) = (\ln 2)H(T; x), \quad \Delta_x = W(\{x_1, \dots, x_s\}).$$

In particular a matrix of rank  $m$  at two points a distance  $a$  apart has spectral value  $a \ln m$ . An ordinary sum of  $l$  tensors at points  $x$  has value at most the largest summand value plus  $\Delta_x \ln l$ . This follows by taking a direct sum on those points and then adding locally.

Let  $v_1, \dots, v_s$  span  $V = K^r$ , with  $s \geq 1$ . Call the copies indexed by  $[n] = \{1, \dots, n\}$ ,  $n \geq 1$  *colors*. At input  $i$  take the exterior algebra  $\wedge K^n$  with its standard basis indexed by subsets  $S_i \subseteq [n]$ . The tensor coefficient at  $(S_1, \dots, S_s)$  is the determinant in  $V \otimes K^n$  of the columns

$$v_i \otimes e_j, \quad 1 \leq i \leq s, \quad j \in S_i,$$
in lexicographic order  $(i, j)$ , with value zero unless  $\sum_i |S_i| = rn$ . Fix any ordered basis of  $V \otimes K^n$  for the determinant. Changing it only rescales the tensor.

Let  $T_n(\mathbf{k})$  be the restriction to  $|S_i| = k_i$  at every input. We call this tensor a *degree sector*. Grouping the columns by color shows that the determinant is nonzero precisely when  $(v_i)_{i:j \in S_i}$  is an indexed basis of  $V$  for every  $j$ . Thus the possible degrees  $\mathbf{k}$  are sums of  $n$  basis-incidence vectors. The tensor retains the sign of the permutation that groups the columns. Place input  $i$  at  $x_i$  and give each unit of its degree a score  $t_i \in \mathbf{R}$ . Define

$$M_n = \max_{\mathbf{k}: T_n(\mathbf{k}) \neq 0} \left( P_x(T_n(\mathbf{k})) + \sum_i t_i k_i \right).$$

This is the construction of [31, (8.1)] with one-dimensional inputs. That work studies homogeneous spectral functionals on a Hadamard cone over an algebraically closed field. In rank one its threshold ranks and logistic law give expected maxima for pairs of points [31, Sections 9.1, 9.3 and 10.1–10.2]. On a whole Euclidean flat we obtain one random linear functional for all the points. We compute the limiting maximum over every field and bound the error at each length.

<span id="page-96-3"></span>**Theorem B.1** (Scored exterior powers). *Let  $Z$  be the rotationally invariant random vector in  $\mathbf{R}^d$  whose projection onto every unit vector has tail  $\Pr(Z \cdot v > u) = (1 + e^u)^{-1}$ . In dimension zero set  $Z = 0$ . On every whole Euclidean spectral flat over  $K$ ,*

<span id="page-96-1"></span>
$$(B.1) \quad F = \lim_{n \rightarrow \infty} \frac{M_n}{n} = \mathbb{E} \max_{B \text{ a column basis}} \sum_{i \in B} (t_i + x_i \cdot Z).$$

For every $n \geq 1$ ,

<span id="page-96-2"></span>
$$(B.2) \quad 0 \leq nF - M_n \leq s\Delta_x \ln(n + 1).$$

Even the maximizing sector at finite length can fall short of  $nF$ . Take two copies of one nonzero column at unit distance, with scores zero. At length one each nonzero sector is simple, so  $M_1 = 0$ . The expectation in (B.1) is  $\int_0^\infty (1 + e^u)^{-1} du = \ln 2$ .

<!-- page 98 -->

For a rank-two example, take  $e_1, e_2, e_1, e_1 + e_2$  in  $K^2$ . Every pair except  $\{1, 3\}$  is a basis. In (B.1) discard the smaller of the weights at 1, 3, breaking ties arbitrarily. Sum the two largest remaining weights. The expectation of the result is  $F$ . The same random vector is used for all four inputs.

**Minors of a shear.** This list gives a bound for the tensor of minors of the shear  $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \otimes I_n$ . In the basis ordered first by coordinate and then by color, our determinant takes columns of  $[I_{2n} \mid A]$ . Write  $U \subseteq [2n]$  for the indices chosen from the identity and  $S \subseteq [2n]$  for those chosen from  $A$ . Expansion along the identity columns gives

$$\det[(I_{2n})_U \mid A_S] = (-1)^{\sum_{j \in U} j - \binom{|U|+1}{2}} \det A_{U^c, S} \quad (|U| + |S| = 2n).$$

With the degrees fixed,  $|U|$  is constant and the sum in the exponent splits between the two identity inputs. Complementing each of their subsets and absorbing the sign are invertible tensor restrictions. Write  $R = U^c$  for the row set of the minor. Denote the parts of  $R, S$  in the first and last blocks of  $n$  indices by subscripts 1 and 2. Put

$$\mathbf{k} = (n - |R_1|, n - |R_2|, |S_1|, |S_2|).$$

The spectral value of the tensor of minors with these four counts is at most  $M_n - \sum_i t_i k_i$ , hence at most  $nF - \sum_i t_i k_i$  for any scores.

For spectral values  $H$  and scores  $a_i$  in base-two units take  $t_i = (\ln 2)a_i$  and divide (B.1) and (B.2) by  $\ln 2$ . The random part of each weight then becomes  $x_i \cdot Z / \ln 2$ .

**B.1. Splitting the colors into blocks.** We use the splitting into blocks, merging of equal labels and two-copy shear of [31, Section 8.1]. We compare the sheared determinants directly at fixed degrees.

The proof separates the finite error from the identification of the limit. Fixing the degrees in each block makes the determinant factor up to a constant sign. Summing over the possible degrees accounts for the finite error. To identify the limit we will first treat rank one, then recover the ranks of sets of columns above each weight threshold.

<span id="page-97-0"></span>**Lemma B.2** (The error at finite length). *The limit of  $M_n/n$  exists, equals  $\sup_n M_n/n$  and satisfies (B.2).*

*Proof.* Order the target basis by color and then by a fixed basis of  $V$ . In a sector on  $n+m$  colors, prescribe degrees  $k_i, l_i$  on the first  $n$  and last  $m$  colors separately. These conditions are local projections. To group the columns by block, each second-block column from input  $j$  crosses the first-block columns from inputs  $i > j$ , giving the sign  $(-1)^{\sum_{i > j} k_i l_j}$ . Thus the restriction is, up to that sign, the product of the two sectors. Their scores add, so  $M_{n+m} \geq M_n + M_m$ . In a sector on  $n$  colors, input  $i$  has dimension  $\binom{n}{k_i} \leq 2^n$ . Moving the inputs separately to  $x_1$  and using  $\sum_i k_i = rn$ , we obtain

$$M_n \leq n \left( (\ln 2) \sum_i \|x_i - x_1\| + r \max_i t_i \right).$$

Superadditivity gives the asserted limit.

Conversely, divide  $jn$  colors into  $j$  blocks of  $n$ . Each sector is a sum over at most  $(n+1)^{sj}$  tables of degrees, one degree for each input in each block. A nonzero summand is, up to a sign and local inclusions, a product of  $j$  sectors on  $n$  colors. Its score is the sum of theirs and is the same for every table, since the total degree at each input is fixed. The ordinary-sum bound yields

$$M_{jn} \leq jM_n + sj\Delta_x \ln(n+1).$$

Divide by  $j$  and let  $j \rightarrow \infty$ . □

<!-- page 99 -->

It remains to identify the limit with the expected maximum in (B.1). It suffices to treat spectral systems homogeneous in the placement. Indeed  $P_{\lambda x}(T)/\lambda$  for  $T \neq 0$  increases weakly with  $\lambda > 0$  by convexity from zero, and is bounded by transport. Its limits at zero and infinity give homogeneous systems bounding the given spectral values sector by sector, as in [32, Lemma 5.1 and proof of Theorem 5.3]. On positive-width lists exponentiating the ratio divided by  $\Delta_x$  gives the normalized spectral point, so compatibility and the spectral axioms pass to both limits. On zero-width lists the values vanish for nonzero tensors.

**B.2. Spans and submodularity for lists of columns.** Fix a homogeneous system and write  $\Phi(L) = \lim_n M_n/n$  for a list  $L = ((v_i, x_i, t_i))_{i=1}^s$  spanning  $V$ . Write  $b_i = (x_i, t_i)$ . Drop zero columns, whose degrees must vanish. In rank zero both sides of (B.1) vanish.

The function  $\Phi$  is convex and positively homogeneous in the pairs  $b_i$  by Lemma 3.2 and the supremum description. Common translation by  $(y, h)$  adds  $rh$ , since the spectral value is translation invariant and total degree is  $rn$ . Increasing scores or adjoining columns cannot decrease  $\Phi$  (use degree zero for new columns). Changes of basis, nonzero column rescalings and permutations preserve it since the factors and signs are constant in a sector. For lists spanning independent summands, nonzero determinants factor up to signs fixed by the degrees, so the maxima add.

Lemma B.3 (Spans and common inputs). At a fixed pair b, one may add any column in the span of the columns there without changing Φ. For two lists A, B in V whose common inputs span V ,

<span id="page-98-0"></span>
$$(B.3) \quad \Phi(A \cup B) + \Phi(A \cap B) \leq \Phi(A) + \Phi(B).$$

Inputs are individually labeled when taking unions and intersections.

*Proof.* Group the columns at  $b$  consecutively and put the new column  $\sum_i a_i v_i$  last in this group. Send its generator  $e_j$  to  $\sum_i a_i e_{i,j}$  in the direct sum of the old generator spaces, where  $e_{i,j}$  denotes color  $j$  at input  $i$ . Wedge the old inputs in order, followed by the image of the new input under the induced exterior map. Precompose the determinant form with this substitution. On coefficient tensors in the subset bases this applies the transpose, a local restriction at  $b$  that includes the signs. Resolving by degrees in the old spaces expresses the new sector as a sum of tensor restrictions of old sectors with the same score, since the total degree at  $b$  stays fixed. There are polynomially many degree choices in  $n$ , so the sum adds at most  $O(\ln(n+1))$  to the bound. After division by  $n$  this proves the span rule by monotonicity.

Place  $A, B$  in the respective summands of  $V \oplus V$ , then shear by  $(a, b) \mapsto (a + b, b)$ . At shared inputs restore  $(v, 0), (0, v)$  from  $(v, 0), (v, v)$  by the span rule. The value remains  $\Phi(A) + \Phi(B)$ . Replacing  $(v, v)$  by  $(v, 0)$  at inputs exclusive to  $B$  would give  $A \cup B$  in the first summand and  $A \cap B$  in the second. In any nonzero sector of this last list, the shared inputs  $(0, v)$  already fill the second summand with  $rn$  factors. Thus retaining  $(v, v)$  at those exclusive inputs gives identical determinants with identical scores. Indeed every term using even one further column from the second summand vanishes. This proves (B.3).  $\square$ 

**B.3. Adding a common segment.** We adapt the argument of [32, proof of Theorem 5.3]. Supply column  $v_i$  at all vertices of a polytope  $K_i$  in the space of pairs. It can then be added anywhere in  $K_i$  without changing the value, by convexity in the added pair and the span rule at vertices. Denote the value by  $\Phi(\mathbf{K})$  and the value of one rank-one column on  $K$  by  $\Phi_1(K)$ .

This value is monotone and subadditive for simultaneous Minkowski addition. Indeed, for column  $i$  use all pairs of vertices of  $K_i, L_i$  as indices. The two placements have redundant duplicates, and their sum generates  $K_i + L_i$ , so convexity and homogeneity give subadditivity. Hence changing the bodies by Hausdorff distance  $\epsilon$  changes the value by at most  $\epsilon$  times its

<!-- page 100 -->

value with all columns on the unit cube $[-1, 1]^{d+1}$. This extends the value continuously to nonempty compact convex sets.

<span id="page-99-0"></span>**Lemma B.4** (Adding the same segment to every column). *Let  $S \subset \mathbf{R}^{d+1}$  be a segment. Then*

$$\Phi(K_1 + S, \dots, K_s + S) = \Phi(\mathbf{K}) + r\Phi_1(S).$$

*The identity holds also for a zonotope or a Euclidean ball in place of $S$.*

*Proof.* By translation take  $S = [0, w]$ , first for polytopes  $K_i$ . Supplying all columns on  $S$  reduces to supplying a basis there, with value  $r\Phi_1(S)$ . This gives the upper bound by subadditivity. Insert the translates  $\mathbf{K} + jw$  for  $j = 0, \dots, m$  in succession. By (B.3), adding  $\mathbf{K} + jw$  to all preceding translates increases the value by at most the increase from adding it to  $\mathbf{K} + (j - 1)w$  alone, which spans. Label copies separately, with the preceding translate as common inputs. Translation cancels in the difference. Taking hulls gives

$$\Phi(\mathbf{K} + S) - \Phi(\mathbf{K}) \geq \frac{\Phi(\mathbf{K} + mS) - \Phi(\mathbf{K})}{m} \longrightarrow r\Phi_1(S)$$

by homogeneity and continuity. Approximation extends the identity to compact convex sets and iteration gives zonotopes, including in rank one. A ball is a limit of translated zonotopes since  $\|u\|$  is proportional to the spherical average over  $v$  of  $|u \cdot v|$ , the support of  $[-v, v]$ . Finite positive sums approximate this average uniformly on the sphere.  $\square$ 

B.4. **The logistic law in rank one.** In rank one all nonzero columns are equivalent by rescaling. We first determine the value for two allowed pairs, then recover it for an arbitrary convex hull by a supporting measure.

<span id="page-99-1"></span>**Lemma B.5** (The scalar formula). *For every nonempty compact convex  $K_0 \subset \mathbf{R}^{d+1}$ , with support function  $h_{K_0}$ ,*

$$\Phi_1(K_0) = \mathbb{E} h_{K_0}(Z, 1),$$

*where $Z$ has the law in Theorem B.1.*

*Proof.* For  $d = 0$  the value is the largest score. Otherwise take a unit vector  $v \in \mathbf{R}^d$  and  $z \in \mathbf{R}$ . On  $S = [(0, 0), (v, -z)]$  the sector in which the second input has degree  $a$  pairs complementary subsets by a signed permutation, of rank  $\binom{n}{a}$  in every characteristic (cf. [31, Section 10.2]). Maximizing  $\ln \binom{n}{a} - az$  differs by at most  $\ln(n + 1)$  from the logarithm of the sum of  $\binom{n}{a} e^{-az}$  over  $a$ , giving

$$(B.4) \quad \Phi_1(S) = \ln(1 + e^{-z}).$$

*Finding a measure.* An arbitrary convex body need not be a limit of sums of segments. To use the two-point calculation for  $K_0$ , we seek a measure representing its value and exact on every segment. For sublinear semidiversities Bryant and Tupper [10, Theorems 5 and 7] obtain a supporting measure exact on a prescribed finite set. Here a singleton  $(x, t)$  has value  $t$ , and we work on the upper hemisphere. We first arrange exactness on  $K_0$  and on the unit ball, whose support is proportional to a spherical average of segment supports. Write  $D$  for the unit ball and  $\mathbb{S}_+$  for the closed upper unit hemisphere in  $\mathbf{R}^{d+1}$ . If  $h_K \leq h_L$  there,  $K$  lies in  $L$  plus the downward vertical ray, since any separating normal must have nonnegative last coordinate. Thus  $\Phi_1(K) \leq \Phi_1(L)$  by lifting vertices vertically into  $L$  for polytopes inside  $K$ , then approximating  $K$  from within. On  $C(\mathbb{S}_+)$  set

$$J(f) = \inf_{h_L \geq f} \Phi_1(L)$$

over nonempty compact convex sets. This is sublinear by Minkowski subadditivity and homogeneity, and agrees with  $\Phi_1$  on supports. Its absolute value is bounded by  $\|f\|_\infty \Phi_1(D)$ . Indeed

<!-- page 101 -->

 $\|f\|_\infty D$  gives the upper bound. For any majorant  $h_L$  the support of  $L + \|f\|_\infty D$  is nonnegative on the hemisphere, so  $0 \leq \Phi_1(L + \|f\|_\infty D) \leq \Phi_1(L) + \|f\|_\infty \Phi_1(D)$ .

By Hahn–Banach take a linear functional dominated by  $J$  and exact at  $h_{K_0} + h_D$ . It is positive since  $J(-f) \leq 0$  for  $f \geq 0$ . Hence it is integration against a finite positive measure  $\mu$  by the Riesz representation theorem. Lemma B.4 gives additivity with  $D$ , so the two nonnegative deficits on  $h_{K_0}$  and  $h_D$  sum to zero. Thus the measure is exact on both supports.

*Exactness on segments.* The deficit  $\Phi_1([-w, w]) - \int |w \cdot u| d\mu(u)$  is continuous and nonnegative for unit  $w$ . Its spherical average vanishes, since the averaged support is a multiple of  $h_D$  and the same finite-sum approximation as in Lemma B.4 gives the corresponding multiple of  $\Phi_1(D)$  for the averaged value. Thus equality holds in every direction. It holds on points by applying domination to opposite points, since  $\Phi_1(\{(x, t)\}) = t$ . Translation and scaling give every segment.

*Recovering the distribution.* Write  $u = (\xi, \tau) \in \mathbb{S}_+$ . Exactness gives

$$\int \tau d\mu = 1, \quad \int (v \cdot \xi - z\tau)_+ d\mu = \ln(1 + e^{-z}).$$

Let  $z \rightarrow +\infty$  and use both signs of each coordinate direction to see that the equator is null. Indeed on the equator the integrand is  $(v \cdot \xi)_+$  for every  $z$ , and its integral there must vanish for both signs of  $v$ . The image of  $\tau d\mu$  by  $\xi/\tau$  is a probability law with first absolute moment at most  $\int \|\xi\| d\mu$ . For  $Z$  with this law,  $\mathbb{E}(v \cdot Z - z)_+ = \ln(1 + e^{-z})$ . The right difference quotients of the positive part are bounded by one and converge to  $-\mathbf{1}_{v \cdot Z > z}$ . Taking right derivatives gives  $\Pr(v \cdot Z > z) = (1 + e^z)^{-1}$ . These projections determine the characteristic function everywhere, so the law is unique, rotationally invariant and independent of  $K_0$ . Homogeneity now gives  $\Phi_1(K_0) = \int h_{K_0} d\mu = \mathbb{E} h_{K_0}(Z, 1)$ .  $\square$ 

One explicit realization, useful for taking the expectation in (B.1), is

$$Z = \left( 2 \sum_{j\geq 1} \frac{\xi_j}{j^2} \right)^{1/2} G,$$

where  $G \sim N(0, I_d)$  and the  $\xi_j$  are independent mean-one exponential variables, independent of  $G$ . For the normal scale mixture in each unit direction, see Barndorff-Nielsen, Kent and Sørensen [4, pp. 151–153, (3.4) and Theorem 3.1], who credit Andrews and Mallows for the logistic case. The sum is finite almost surely by its finite expectation. For any unit vector  $v$ , conditioning on the sum gives

$$\mathbb{E}e^{iuv\cdot Z} = \prod_{i>1} (1 + u^2/j^2)^{-1} = \frac{\pi u}{\sinh(\pi u)}$$

by Euler's product, with the ratio taken to be one at zero. This is the characteristic function of the logistic density  $e^y/(1 + e^y)^2$ . Substituting  $a = e^y$  in its Fourier integral gives the beta integral  $\int_0^\infty a^{iu}(1 + a)^{-2} da = \Gamma(1 + iu)\Gamma(1 - iu)$ , with the same value.

B.5. Recovering the maximum over bases. At higher rank the largest weights may occur on dependent columns. All members of a subset clear a threshold precisely when their least weight does. This minimum of linear functions is generally not convex. We may, however, add a common support function to all weights, since every basis contains exactly r columns. A common zonotope will make these minima support functions themselves. We will use the matroid greedy algorithm [16, (17)–(22)] in the following form. At each threshold the number of columns of a maximum-weight basis at or above the threshold equals the rank of all columns at or above it. Our task is to show that the increments of Φ count precisely these ranks.

<!-- page 102 -->

<span id="page-101-0"></span>Proposition B.6 (Lifting the scalar formula). For a homogeneous system and a spanning list,

$$\Phi(L) = \mathbb{E} \max_{B \text{ a column basis}} \sum_{i \in B} b_i \cdot (Z, 1).$$

Proof. Realizing the thresholds by polytopes. Write $J = \{1, \ldots, s\}$. Use the common zonotope

$$Q = \sum_{i < j} [b_i, b_j], \quad h_i = h_Q + \langle b_i, \cdot \rangle,$$

with  $Q = \{0\}$  for  $s = 1$ . Thus  $h_i$  is the support of  $Q + b_i$ . For every nonempty  $S \subseteq J$   $\ell_S = \min_{i \in S} h_i$  is the support function of a polytope  $D_S$ . Indeed, for a given normal  $u$  sort the values of  $b_i \cdot u$ ,  $i \in S$ , as  $y_1 \leq \cdots \leq y_l$ . If  $l \geq 2$ , the sum of the pairwise maxima in  $S$ , plus  $y_1$ , is their weighted sum with nondecreasing weights

$$1,\ 1,\ 2,\ \ldots,\ l-1.$$

By rearrangement this is the maximum over permutations of finitely many linear functions of  $u$ . The other pairs already contribute support functions. For  $l = 1$  there is just  $h_i$ . In particular  $D_T \subseteq D_S$  whenever  $T \supseteq S$ .

*The increment from one span.* Let  $L_S = \text{span}\{v_i : i \in S\}$ . By the span rule, supplying a space on a polytope means supplying any basis of it at the vertices. Start with  $V$  on  $D_J$ , whose support is  $h_* = \min_i h_i$ . Process the nonempty proper subsets  $S$  in reverse inclusion order, supplying  $L_S$  on  $D_S$ . When finished, the singleton steps give each  $v_i$  on  $Q + b_i$ . Conversely the columns on the translates  $Q + b_i$  give all the inserted spaces by convex containment and the span rule. Thus the final value is  $\Phi(L) + r\Phi_1(Q)$ .

For a step  $S$ , we compare the increment in  $\Phi$  with the increments for the same addition under two other choices of the previously supplied inputs. In both, keep  $V$  on  $D_J$ . For the first, keep only  $L_S$  on the polytopes of the strict supersets of  $S$ . For the second, supply all of  $V$  on every earlier polytope. After adjoining redundant inputs, the first list is contained in the actual list and the second contains it. By (B.3) the first increment is an upper bound and the second a lower bound. Indeed, for nested spanning lists, adjoining the same fresh inputs gives a smaller or equal increment on the larger list.

In each comparison extend a basis of  $L_S$  to a basis of  $V$ . Only the first dim  $L_S$  basis columns change. Each of these was available on a hull with support  $g$ , the maximum of the supports of the polytopes on which it was supplied. By additivity over the independent basis lines and Lemma B.5, using the same random vector  $Z$  for all the scores, the increment is

$$\dim L_S \mathbb{E} (\ell_S - g)_+(Z, 1).$$

Write  $g_1 = \max_{T \supsetneq S} \ell_T$  for the first choice and let  $g_2$  also include earlier incomparable subsets  $T$  in the maximum. Fix a normal with  $\ell_S > g_1$ . Then  $\min(\ell_S, \ell_T) = \ell_{S \cup T} \leq g_1$ , since  $S \cup T$  is a strict superset of  $S$ . Hence  $\ell_T \leq g_1$  and  $g_2 = g_1$  at this normal. Where  $\ell_S \leq g_1$  both positive parts vanish. Thus the two comparisons give the same increment pointwise, determining the actual one.

*Summing the increments.* At each normal  $u$ , the positive part just computed is the length of the set of levels  $z > h_*(u)$  with  $\{i : h_i(u) \geq z\} = S$ . Indeed  $z$  must be at most  $\ell_S(u)$  and exceed every  $\ell_T(u)$  for  $T \supsetneq S$ . Including the starting value on  $D_J$ , the integrand of the final value is

$$r h_*(u) + \int_{h_*(u)}^{\max_i h_i(u)} \dim \text{span} \{v_i : h_i(u) \geq z\} dz.$$

By the matroid greedy rule [16, (17)–(22)], this is the largest basis sum of the  $h_i(u)$ . Indeed, sort the columns by decreasing weight and keep a column whenever it increases the rank. At every threshold the selected columns at or above it span all columns at or above it. No basis

<!-- page 103 -->

<span id="page-102-23"></span><span id="page-102-20"></span><span id="page-102-16"></span><span id="page-102-8"></span>can have more entries at or above any threshold. This also handles ties. Every basis sum contains  $rh_Q(u)$ , whose expectation at  $u = (Z, 1)$  is  $r\Phi_1(Q)$ . Subtracting that value gives the proposition.  $\square$ 

*Completion of the proof of Theorem B.1.* Apply Proposition B.6 to the two homogeneous systems obtained by dilation. On each nonzero sector, their values, converted to natural-log units as in the definition of  $P_x$ , bound the original value at the fixed placement from below and above. Add the same score on each sector, maximize and pass to the limit. Both bounds then equal the expectation in (B.1). Lemma B.2 already gives the finite error for the original system.  $\square$ 

<span id="page-102-24"></span><span id="page-102-22"></span><span id="page-102-21"></span><span id="page-102-19"></span><span id="page-102-18"></span><span id="page-102-17"></span><span id="page-102-15"></span><span id="page-102-14"></span><span id="page-102-13"></span><span id="page-102-12"></span><span id="page-102-11"></span><span id="page-102-10"></span><span id="page-102-9"></span><span id="page-102-7"></span><span id="page-102-6"></span><span id="page-102-5"></span><span id="page-102-4"></span><span id="page-102-3"></span><span id="page-102-2"></span><span id="page-102-1"></span><span id="page-102-0"></span>

## References

[1] S. Alexander, V. Kapovitch and A. Petrunin, Alexandrov meets Kirszbraun, 2010, revised 2025, arXiv:1012.5636v3. [2] F. Bach, Learning with submodular functions: A convex optimization perspective, arXiv:1111.6453v2, 2013. [3] W. Banaszczyk, New bounds in some transference theorems in the geometry of numbers, Math. Ann. 296 (1993), 625–635. [4] O. Barndorff-Nielsen, J. Kent and M. Sørensen, Normal variance-mean mixtures and z distributions, Internat. Statist. Rev. 50 (1982), 145–159. [5] K. E. Batcher, Sorting networks and their applications, AFIPS Spring Joint Computer Conference 32 (1968), 307–314. [6] F. A. Behrend, On sets of integers which contain no three terms in arithmetical progression, Proc. Natl. Acad. Sci. USA 32 (1946), 331–332. doi:10.1073/pnas.32.12.331. [7] V. E. Beneš, Optimal rearrangeable multistage connecting networks, Bell System Tech. J. 43 (1964), 1641–1656. [8] D. Bini, Relations between exact and approximate bilinear algorithms. Applications, Calcolo 17 (1980), 87–97. [9] D. Bryant and P. F. Tupper, Diversities and the geometry of hypergraphs, Discrete Math. Theor. Comput. Sci. 16 (2014), no. 2, 1–20. [10] D. Bryant and P. Tupper, Linear and sublinear diversities, arXiv:2412.07092v3, revised March 3, 2026. [11] M. Christandl, K. Hoeberechts, H. Nieuwboer, P. Vrana and J. Zuiddam, Asymptotic tensor rank is characterized by polynomials, STOC 2025, 750–755. Numbering follows the full version arXiv:2411.15789v2. [12] M. Christandl, P. Vrana and J. Zuiddam, Asymptotic tensor rank of graph tensors: beyond matrix multiplication, Comput. Complexity 28 (2019), 57–111. [13] Claude (Anthropic), A 2 o(n) time algorithm for 3-SAT, Hexagon 2610.00577v1, dated October 26, 2026. [14] D. Coppersmith and S. Winograd, Matrix multiplication via arithmetic progressions, J. Symbolic Comput. 9 (1990), 251–280. [15] J. Edmonds, Submodular functions, matroids, and certain polyhedra, in Combinatorial Structures and Their Applications (Calgary, 1969), Gordon and Breach, New York, 1970, 69–87. [16] J. Edmonds, Matroids and the greedy algorithm, Math. Programming 1 (1971), 127–136. [17] G. D. Forney, Jr., Codes on graphs: Normal realizations, IEEE Trans. Inform. Theory 47 (2001), 520–548. [18] G. D. Forney, Jr. and M. D. Trott, The dynamics of group codes: State spaces, trellis diagrams, and canonical encoders, IEEE Trans. Inform. Theory 39 (1993), 1491–1513. [19] G. D. Forney, Jr. and M. D. Trott, The dynamics of group codes: Dual abelian group codes and systems, IEEE Trans. Inform. Theory 50 (2004), 2935–2965. Numbering follows arXiv:cs/0408038v1. [20] Y. Gurevich and S. Shelah, Nearly linear time, in Logic at Botik ’89, Lecture Notes in Comput. Sci. 363, Springer, 1989, 108–118. [21] A. Hamma, R. Ionicioiu and P. Zanardi, Quantum entanglement in states generated by bilocal group algebras, Phys. Rev. A 72 (2005), 012324. arXiv:quant-ph/0504049v2. [22] K. Khoruzhii, Crossing decomposition for subquadratic noncommutative circuits, Lemmata, November 2, 2026, last updated November 27, 2026. [23] S. C. Kleene, On notation for ordinal numbers, J. Symbolic Logic 3 (1938), 150–155. [24] U. Lang and V. Schroeder, Kirszbraun’s theorem and metric spaces of bounded curvature, Geom. Funct. Anal. 7 (1997), 535–560.

<!-- page 104 -->

[25] T. Leighton, Tight bounds on the complexity of parallel sorting, IEEE Trans. Comput. C-34 (1985), 344–354. MIT/LCS/TM-272, April 1985. [26] H. Lü, Polynomial separation of a shared tensor leg and matrix multiplication in arbitrary characteristic, arXiv:2610.18914v1, 2026. [27] M. Mendel and A. Naor, Spectral calculus and Lipschitz extension for barycentric metric spaces, Anal. Geom. Metr. Spaces 1 (2013), 163–199. [28] M. Mendel and A. Naor, Nonlinear spectral calculus and super-expanders, Publ. Math. Inst. Hautes Études Sci. 119 (2014), 1–95. [29] OpenAI, Complex Matrix Multiplication Below 2.258 and Rectangular Bounds, OpenAI Math Release preprint OAI:Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026, 2026. [30] OpenAI, An Upper Bound of 9/4 for the Matrix Multiplication Exponent, OpenAI Math Release preprint OAI:Matrix-Multiplication-Nine-Fourths-October-2-2026, 2026. [31] OpenAI, Circuit lower bounds for Hamiltonian cycle and the permanent, OpenAI Math Release preprint OAI:Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026, 2026. [32] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, OpenAI Math Release preprint OAI:Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026, 2026. [33] OpenAI, The matrix multiplication exponent is nine fourths, OpenAI Math Release preprint OAI:The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026, 2026. [34] OpenAI, An exponential bound for sunflowers, OpenAI Math Release preprint OAI:An-exponential-bound-for-sunflowers-November-24-2026, 2026. [35] OpenAI, The logarithmic exponent of finite Fourier transforms, OpenAI Math Release preprint OAI:The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026, 2026. [36] N. Osthus, Stabilizer States and the Holographic Entropy Cone, M.S. thesis, University of Minnesota, July 2024. [37] O. Reingold, S. Vadhan and A. Wigderson, Entropy waves, the zig-zag graph product, and new constant-degree expanders, Ann. of Math. (2) 155 (2002), 157–187. [38] X. Song and R. Cao, Arithmetic of qudit dimensions governs erasure correction on the Fano plane and stabilizer-state entanglement, preprint, arXiv:2610.18905v2, 2026. [39] V. Strassen, Relative bilinear complexity and matrix multiplication, J. Reine Angew. Math. 375/376 (1987), 406–443. [40] V. Strassen, The asymptotic spectrum of tensors, J. Reine Angew. Math. 384 (1988), 102–152. [41] L. G. Valiant, On non-linear lower bounds in computational complexity, in Proc. 7th ACM Sympos. Theory Comput., 1975, 45–53. [42] P. Vrana and M. Christandl, Asymptotic entanglement transformation between W and GHZ states, J. Math. Phys. 56 (2015), 022204. Numbering follows arXiv:1310.3244v2. [43] P. Vrana and M. Christandl, Entanglement distillation from Greenberger–Horne–Zeilinger shares, Commun. Math. Phys. 352 (2017), 621–627. arXiv:1603.03964v2. [44] A. Wigderson and J. Zuiddam, Asymptotic spectra: theory, applications, and extensions, Bull. Amer. Math. Soc. 63 (2026), 199–331. doi:10.1090/bull/1880. Numbering follows the authors’ 2025 version. [45] H. Zhou, Asymptotic spectral geometry and the complexity of tensors, preprint, 2026.

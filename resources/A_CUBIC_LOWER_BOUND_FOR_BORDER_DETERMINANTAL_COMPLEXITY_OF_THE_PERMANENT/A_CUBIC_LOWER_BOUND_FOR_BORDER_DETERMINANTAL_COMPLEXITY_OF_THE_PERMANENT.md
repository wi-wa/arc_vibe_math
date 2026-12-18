<!-- Converted from A_CUBIC_LOWER_BOUND_FOR_BORDER_DETERMINANTAL_COMPLEXITY_OF_THE_PERMANENT.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## A cubic lower bound for border determinantal complexity of the permanent

## OpenAI

September 24, 2026

## Abstract

We prove that the complex border determinantal complexity of the m × m permanent is Ω(m3 ), allowing arbitrary affine-linear determinant representations and coefficientwise limits. It also gives cubic lower bounds for exact determinantal complexity and for the numbers of vertices and edges in affine-linear algebraic branching programs, including coefficientwise limits with a fixed vertex or edge budget.

## Contents

1 Introduction 2 1.1 Earlier bounds and geometric methods . . . . . . . . . . . . . . . . . . . . . . . . . . 3 1.2 The coefficient construction and the proof . . . . . . . . . . . . . . . . . . . . . . . . 4 2 Border models and smooth homogeneous forms 6 3 Selecting a coefficient by a permanent projection 8 11 4 The adjugate scheme in characteristic two 5 The conductor and the normalization defect 15 6 From curve defects to matrix codimension 18 6.1 Curves with large normalization defect . . . . . . . . . . . . . . . . . . . . . . . . . . 18 6.2 A row subscheme determines a matrix . . . . . . . . . . . . . . . . . . . . . . . . . . 19 6.3 Finite subschemes of a plane curve . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21 6.4 The matrix fibers and the gradient locus . . . . . . . . . . . . . . . . . . . . . . . . . 21 7 Characteristic transfer and smooth linear sections 22 7.1 Transferring the gradient bound . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22 7.2 A smooth section of the required dimension . . . . . . . . . . . . . . . . . . . . . . . 24 7.3 A smooth form obtained from the permanent . . . . . . . . . . . . . . . . . . . . . . 25 8 Counting polars of a smooth hypersurface 26 8.1 Simple polar intersections . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26 8.2 A count that permits excess components . . . . . . . . . . . . . . . . . . . . . . . . . 27 8.3 Ambient polars of affine determinant limits . . . . . . . . . . . . . . . . . . . . . . . 28 8.4 The smooth-hypersurface lower bound . . . . . . . . . . . . . . . . . . . . . . . . . . 31

<!-- page 2 -->

| <b>9</b>          | <b>The permanent lower bound and its consequences</b>     | <b>32</b> |
|-------------------|-----------------------------------------------------------|-----------|
| 9.1               | Determinantal complexity and branching programs . . . . . | 32        |
| 9.2               | Smooth initial forms . . . . .                            | 33        |
| <b>References</b> |                                                           | <b>34</b> |

<span id="page-1-0"></span>

## 1 Introduction

For a matrix  $X = (x_{ij})$  of independent variables, the permanent is

$$\text{per}_m(X) = \sum_{\sigma \in S_m} \prod_{i=1}^m x_{i, \sigma(i)}.$$

The permanent–determinant problem asks how large a determinant of affine-linear forms is needed to express  $\text{per}_m$ . Valiant connected determinant projections to arithmetic formulas: his construction represents a polynomial computed by a formula with  $s$  addition or multiplication operations as a determinant of order  $s + 2$  [24, Theorem 1]. His algebraic completeness theorem shows that, in characteristic different from two, polynomial families defined by summing polynomial-size formulas over Boolean strings of polynomial length are projections of polynomial-size permanents [24, Theorem 2]. Valiant’s projections substitute individual variables or field constants. The exact model below allows every matrix entry to be an arbitrary affine-linear form.

For  $f \in \mathbb{C}[x_1, \dots, x_N]$ , its *determinantal complexity*  $\text{dc}(f)$  is the least positive integer  $n$  for which

$$f = \det \left( A_0 + \sum_{j=1}^N x_j A_j \right), \quad A_0, \dots, A_N \in \text{Mat}_n(\mathbb{C}).$$

Its *border determinantal complexity*  $\overline{\text{dc}}(f)$  is the least positive integer  $n$  such that  $f$  lies in the coefficientwise closure of

$$\left\{ \det \left( A_0 + \sum_{j=1}^N x_j A_j \right) : A_0, \dots, A_N \in \text{Mat}_n(\mathbb{C}) \right\}. \quad (1.1)$$

The closure is taken in the finite-dimensional space of polynomials of degree at most  $n$ ; a polynomial of larger degree cannot belong to it. We allow  $f$  to be constant or zero. Coefficientwise closure agrees with Zariski closure here, as explained in Section 2. The size  $n$  stays fixed along an approximating sequence, while the complex coefficients of its matrix entries are unrestricted.

<span id="page-1-1"></span>**Theorem 1.1.** *There exist absolute constants  $c > 0$  and  $m_0$  such that, for every integer  $m \geq m_0$ ,*

$$\overline{\text{dc}}(\text{per}_m) \geq cm^3.$$

*One may take  $c = 1/(5 529 600e)$  and  $m_0 = 1408$ .*

The constants are not optimized. Proposition 2.2 identifies this coefficientwise model with the projective determinant-orbit closure formulation, including equal permanent and determinant orders.

The same numerical lower bound holds for exact determinantal complexity. There is also a consequence for algebraic branching programs. An affine-linear algebraic branching program is a finite directed acyclic graph with a source and a sink and an affine-linear form on each edge; it computes the sum of products of edge labels along all source-to-sink paths. Over  $\mathbb{C}$ , computing  $\text{per}_m$  requires  $\Omega(m^3)$  vertices and  $\Omega(m^3)$  edges. The same bounds hold for coefficientwise limits when the relevant vertex or edge budget remains fixed along the approximation, even if the graph varies. Section 9 gives the precise statements and determinant reductions.

<!-- page 3 -->

<span id="page-2-0"></span>

## 1.1 Earlier bounds and geometric methods

The early matrix-order lower bounds were linear in the permanent order  $m$ . For the variable-or-constant projection model, von zur Gathen published a bound due to Babai and Seress with leading term  $\sqrt{2}m$  and a loss of  $6\sqrt{m}$  [26, Theorem 4.4]. For arbitrary affine representations over  $\mathbb{C}$ , Meshulam's final theorem [15, pp. 270–271] and Cai's dimension argument [4, Theorem 1.5 and Section 2.2] give the scale  $\sqrt{2}m - O(1)$ . Their arguments compare the dimension of the affine matrix image with the minimum rank that an exact permanent representation must have.

Mignon and Ressayre raised the exact lower bound to  $\text{dc}(\text{per}_m) \geq m^2/2$  in characteristic zero [16]. Their proof compares Hessians at a zero: affine pullback cannot increase Hessian rank, the Hessian of an order- $n$  determinant has rank at most  $2n$  at a noninvertible matrix, and, for  $m \geq 2$ , the permanent has a zero where its Hessian has full rank  $m^2$ . Cai, Chen and Li extended the quadratic scale to positive characteristic different from two by constructing sparse zeros that avoid the large factorial factors in the earlier Hessian calculation [5, Theorem 2.3].

On the upper side, Grenet’s construction realizes perm as a determinant of order 2 m − 1, using a branching program indexed by the subsets of {1, . . . , m} [10, unnumbered Theorem, p. 3]. Its determinant entries are individual variables and constants, so it is also an upper bound in the unrestricted exact model.

Mulmuley and Sohoni's geometric complexity theory program studies permanent-determinant separation through orbit closures of determinants and padded permanents, seeking equations or representation-theoretic obstructions to containment [17, 18]. Landsberg, Manivel and Ressayre proved the unrestricted complex border bound  $\overline{\text{dc}}(\text{per}_m) \geq m^2/2$  by studying hypersurfaces with degenerate duals and the effect of padding [13, Theorem 1.1.1]. Theorem 1.1 raises the lower-bound exponent from two to three in that same model. It remains a fixed polynomial bound. Whether the permanent has superpolynomial determinantal complexity, or superpolynomial border determinantal complexity, remains open.

Landsberg and Ressayre later proved exponential optima for exact representations with symmetry requirements. Each specified projective symmetry of the input must lift to a projective symmetry of the determinant that fixes the pencil's constant matrix, preserves the image of its linear part, and induces the given input action there. Over  $\mathbb{C}$ , for  $m \geq 3$ , requiring this for left multiplication by invertible diagonal and permutation matrices gives minimum order  $2^m - 1$ . Lifting the full projective symmetry group of the permanent gives minimum order  $\binom{2^m}{m} - 1$  in the same range [14, Theorems 2.1 and 2.8; Propositions 2.9 and 2.10]. These hypotheses specify exact representation classes; the border model of Theorem 1.1 allows arbitrary affine determinant approximations of fixed order.

Singularities also give geometric lower bounds for exact representations. For a homogeneous polynomial of degree greater than two whose affine singular locus has codimension greater than four, Alper, Bogart and Velasco prove  $\text{dc}(f) \geq \text{codim Sing}(f) + 1$  [2, Theorem 1.2]. For the permanent, matrices with two zero columns show that this codimension is at most  $2m$ , so this obstruction alone has only a linear scale [2, Remark 1.5]. Our construction instead obtains a coefficient polynomial from a permanent and finds a linear subspace on which its zero hypersurface is smooth. Its degree is linear and the subspace dimension is quadratic in an auxiliary matrix size.

For a smooth complex form of degree  $r \geq 2$  in  $d \geq 2$  variables, the classical top polar degree is  $r(r - 1)^{d-2}$  [19, Corollary 3.7]. The left and right kernel equations for the determinant matrix and the Schur-complement reduction used below also appear in Sheshadri's June 2026 preprint [21, Theorem 3 and Section 3.1], as part of its proposed conormal approach to border bounds for diagonal power sums. Kumar and Volk's September 2026 preprint uses such kernel equations and a multihomogeneous count to obtain a quadratic *exact* lower bound for  $\sum_{i=1}^n x_i^n$  [12, Theorem 1.1.

<!-- page 4 -->

and Section 3]. Theorem 2.3 proves the version needed here, including persistence of finitely many simple polar intersections in one sufficiently close determinant under an arbitrary coefficientwise approximation. Its lower bound is proportional to the product (r − 1)(d − 1).

<span id="page-3-0"></span>

## 1.2 The coefficient construction and the proof

To use this product at cubic scale, we seek an affine restriction of a permanent of size proportional to  $k$  that has degree proportional to  $k$  in quadratically many variables and has a smooth projective zero set. Let  $k \geq 1$  and  $0 \leq q \leq \lfloor k/2 \rfloor$  be integers. With indeterminates  $\theta_1, \dots, \theta_k$ , put  $D = \text{diag}(\theta_1, \dots, \theta_k)$  and define

$$G_D(X) = [s^q t^q] \text{per}_k(X + sI + tD) \in \mathbb{Z}[\theta_1, \dots, \theta_k][X_{ij}].$$

This polynomial is homogeneous of degree  $r = k - 2q$  in the  $k^2$  entries of  $X$ . We use the same notation after specializing the parameters in a field. For the main construction we assume  $k \geq 128$  and take  $q = \lfloor (k - 1)/3 \rfloor$ ; then  $r$  is linear in  $k$  and  $T = \binom{q+2}{2}$  is quadratic in  $k$ .

The integral formula has two uses. Over C, two count gates and a cancellation gadget realize GD, up to a fixed nonzero scalar, as an affine restriction of a permanent of size 11k −2q (Proposition 3.1). This holds for every complex choice of the parameters. The scalar vanishes in characteristic two, so the geometric argument specializes the integral coefficient formula itself. We will use the complex projection at the complex parameter choice that geometry eventually supplies.

Let  $K = \overline{\mathbb{F}}_2$ , choose pairwise distinct  $\bar{\theta}_1, \dots, \bar{\theta}_k \in K$ , and write  $\bar{D} = \text{diag}(\bar{\theta}_1, \dots, \bar{\theta}_k)$ . Since permanent and determinant agree over  $K$ , every matrix  $X$  defines a plane curve

$$C_X = V(\det(sI + t\bar{D} + uX)) \subset \mathbb{P}_K^2.$$

Its fiber on  $u = 0$  consists of the distinct points  $[-\theta_i : 1 : 0]$ . This fixed fiber makes the curve reduced and its projection to  $[t : u]$  finite and generically separable, and it controls the adjugate of  $sI + t\bar{D} + uX$  on the curve. The full adjugate defines a finite subscheme  $Z \subset C_X$ . If all entrywise derivatives of  $G_{\bar{D}}$  vanish at  $X$ , the coefficient  $[s^q t^q u^{r-1}]$  of every adjugate entry vanishes. We prove that these entries span all degree- $(k - 1)$  forms vanishing on  $Z$ , so the same coefficient vanishes on every such form. For a degree- $q$  monomial  $s^i t^j u^\ell$ , multiplication by  $s^{q-i} t^{q-j} u^{r-1-\ell}$  lets this functional recover its coefficient in any degree- $q$  form. These exponents are nonnegative because  $r - 1 \geq q$ . Thus restriction of degree- $q$  forms to  $Z$  is injective, giving the length bound in Proposition 4.3:

$$K[s, t, u]_q \hookrightarrow H^0(Z, \mathcal{O}_Z(q)), \quad \text{length } Z \geq \dim_K K[s, t, u]_q = T.$$

The length of  $Z$  is bounded above by the *normalization defect*  $\delta(C_X)$ , the length of the quotient between the normalization’s structure sheaf and the curve’s structure sheaf. The comparison follows the evaluation-ideal argument of Fantechi, Göttsche and van Straten over  $\mathbb{C}$  [8, Proposition C.2 and Corollary C.3]; Section 5 proves the needed conductor inclusion and colength identity for our generically separable pencils in arbitrary characteristic. Thus every critical matrix lies over a curve with  $\delta(C_X) \geq T$ .

Applying the arbitrary-characteristic Severi dimension theorem of Christ, He and Tyomkin [6, Lemma 2.6, Proposition 2.7, and Remark 2.8] to the integral components bounds the locus of curves with this defect. Their result builds on Tyomkin's dimension bound for toric pairs [23, Theorem 1.2(1)]. The sum  $R_X = (1, \dots, 1) \text{adj}(s I + t \bar{D} + u X)$  of the adjugate rows controls the matrices over one fixed curve: its zero subscheme has length  $k(k - 1)/2$ , and the common boundary frame makes that subscheme determine the matrix uniquely. A Hilbert-scheme estimate and an

<!-- page 5 -->

## One integral coefficient polynomial

$$G_D(X) = [s^q t^q] \text{per}_k(X + sI + tD) \in \mathbb{Z}[\theta_1, \dots, \theta_k][X_{ij}]$$
$$D = \text{diag}(\theta_1, \dots, \theta_k), \quad r = k - 2q, \quad T = \begin{pmatrix} q+2 \\ 2 \end{pmatrix}$$

$$\begin{aligned} \text{per}_m(A_m(X)) &= a_0 G_D(X) \\ m &\geq 11k - 2q, \quad a_0 \neq 0 \end{aligned}$$

<span id="page-4-0"></span>↙ over C, every parameter choice Permanent projection ↘ apply at the complex parameters supplied by geometry ↙

| <ul><li><math>\searrow</math> over <math>K = \overline{\mathbb{F}}_2</math>, choose distinct parameters</li></ul> |
|-------------------------------------------------------------------------------------------------------------------|
| <b>Plane-curve geometry</b>                                                                                       |
| $\nabla G_{\bar{D}}(X) = 0 \implies \delta(C_X) \geq T$                                                           |
| $\text{codim } V(\nabla G_{\bar{D}}) \geq T - k$                                                                  |
| <p>proper specialization and a transverse linear section</p>                                                      |

A smooth affine restriction over C

A nonzero homogeneous form  $G$  of degree  $r$  in  $d$  variables has a smooth projective zero set and satisfies  $G = \text{per}_m \circ \Phi_m$  for a fixed affine map  $\Phi_m$ .

$$r - 1 \geq \frac{k}{4}, \quad d - 1 \geq \frac{k^2}{200}$$

$$\downarrow \text{ the polar count for smooth homogeneous forms}$$
$$\overline{\text{dc}}(\text{per}_m) \geq \overline{\text{dc}}(G) \geq \frac{(r-1)(d-1)}{4e} \geq \frac{k^3}{3200e}$$

Figure 1: The two uses of the integral coefficient formula meet over  $\mathbb{C}$ . The graph projection applies to every complex parameter choice; the characteristic-two branch supplies a suitable complex choice through the proper parameter family. The displayed scale bounds use  $q = \lfloor (k - 1)/3 \rfloor$ ,  $k \geq 128$ , and  $m \geq 11k - 2q$ .

algebraic incidence then bound the dimension of each matrix fiber. Combining the curve and matrix bounds gives

$$\dim\{X : \nabla G_{\bar{D}}(X) = 0\} \leq k^2 + k - T, \quad \text{codim}\{X : \nabla G_{\bar{D}}(X) = 0\} \geq T - k.$$

The projective zero scheme of the raw partial derivatives forms a proper family over the integral parameter space. Specialization transfers the dimension bound to a nonempty open set of complex parameters. Over  $\mathbb{C}$ , Euler's identity identifies these gradient zeros with the hypersurface's singular scheme, and a general linear section avoids that scheme and meets the smooth locus transversely. Proposition 7.3 then supplies, for  $k \geq 128$  and the stated choice of  $q$ , a nonzero form  $G$  of degree  $r$  in  $d = \lfloor k^2/100 \rfloor$  variables whose projective zero set is smooth. For each  $m \geq 11k - 2q$ , it also supplies a fixed affine map  $\Phi_m$  satisfying  $G = \text{per}_m \circ \Phi_m$ .

Figure 1 shows how the two uses of the coefficient formula meet and how the polar bound converts their output into the cubic estimate.

Sections 3–7 establish this construction. Section 8 then proves the smooth-form bound stated in Section 2, using selected simple polar intersections and the left and right kernels of one nearby determinant. Section 9 combines the two results and gives the exact, branching-program, and smooth-initial-form consequences.

<!-- page 6 -->

<span id="page-5-0"></span>

## 2 Border models and smooth homogeneous forms

We first identify the two border models precisely. All closures in this section are over  $\mathbb{C}$ . In a finite-dimensional polynomial space, coefficientwise convergence means ordinary convergence of the coefficients of every monomial. The image of a polynomial map is constructible [22, Theorem 29.23.3, Tag 054K], and a complex constructible set has the same Euclidean and Zariski closures. For the latter fact, decompose the set into finitely many locally closed subsets: each contains a Zariski open dense subset of its closure, which is also Euclidean dense. These facts apply both to the polynomial map taking an affine matrix to its determinant and to the action map defining a linear-group orbit. Thus coefficientwise sequences can be used for either closure below.

<span id="page-5-2"></span>**Lemma 2.1** (Affine substitution). *Let  $f$  be a complex polynomial, let  $A$  be an affine map into its variable space, and let  $a \neq 0$  be a complex scalar. Then*

$$\overline{\mathrm{dc}}(af \circ A) \leq \overline{\mathrm{dc}}(f).$$

*Proof.* Fix a size  $n$  and determinants  $Q_j = \det M_j$  converging coefficientwise to  $f$ , with all entries of  $M_j$  affine-linear. The entries of  $M_j \circ A$  are still affine-linear. Substitution by the fixed map  $A$  is a continuous linear map on spaces of polynomials of degree at most  $n$ , so  $Q_j \circ A \rightarrow f \circ A$ . Multiplying one row of each substituted matrix by  $a$  gives the assertion. This argument imposes no bound on the matrix entries in the approximating sequence.  $\square$ 

For  $n \geq m$ , let  $W_n = \mathrm{Mat}_n(\mathbb{C})$  and regard  $\det_n$  as a degree- $n$  form on  $W_n$ . Choose  $m^2$  independent linear coordinates  $x_{ij}$  on  $W_n$ . If  $n > m$ , choose one more independent coordinate  $z$  and set

$$P_{n,m} = z^{n-m} \mathrm{per}_m(x).$$

If  $n = m$ , set  $P_{m,m} = \mathrm{per}_m(x)$ ; no padding coordinate is needed. Let  $\mathcal{D}_n$  be the projective Zariski closure of the orbit of  $[\det_n]$  under invertible linear substitutions on  $W_n$ .

<span id="page-5-1"></span>**Proposition 2.2** (Equivalence of the two border models). *For every  $n \geq m \geq 1$ ,*

$$\overline{\mathrm{dc}}(\mathrm{per}_m) \leq n \iff [P_{n,m}] \in \mathcal{D}_n.$$

*Proof.* Every linear map  $L : W_n \rightarrow W_n$  is a limit of invertible ones. Consequently  $\det_n \circ L$  belongs to the affine closure of the determinant orbit. This orbit is invariant under nonzero scalar multiplication: multiplying one row of a matrix variable by  $a \neq 0$  multiplies its determinant by  $a$  and is an invertible linear substitution. Its affine closure is therefore the cone over  $\mathcal{D}_n$ . In particular a nonzero form belongs to this affine closure exactly when its projective class belongs to  $\mathcal{D}_n$ .

Suppose first that  $\overline{\mathrm{dc}}(\mathrm{per}_m) \leq n$ . Identity blocks let us take every approximating matrix to have size exactly  $n$ . Write

$$Q_j(x) = \det \left( A_{j,0} + \sum_{a,b=1}^m x_{ab} A_{j,ab} \right) \longrightarrow \mathrm{per}_m(x).$$

For  $n > m$ , homogenize to degree  $n$  using the independent coordinate  $z$ :

$$Q_j^{\mathrm{hom}}(x, z) = \det \left( z A_{j,0} + \sum_{a,b=1}^m x_{ab} A_{j,ab} \right) \longrightarrow z^{n-m} \mathrm{per}_m(x).$$

<!-- page 7 -->

Homogenization here is a fixed linear map of coefficient spaces. Each displayed determinant is a linear substitution of  $\det_n$  on  $W_n$ , so its limit belongs to the same closed cone. The coordinates fit because  $m^2 + 1 \leq n^2$  when  $n > m$ .

For  $n = m$ , instead take the degree- $m$  homogeneous component of each  $Q_j$ . It is precisely

$$\det \left( \sum_{a,b=1}^m x_{ab} A_{j,ab} \right),$$

and these components converge to  $\text{per}_m$ . They again are linear substitutions of  $\det_m$ . This proves the forward implication without introducing an extra variable in the case  $n = m$ .

Conversely, the cone observation and equality of the two closures give determinant-orbit representatives converging coefficientwise to  $P_{n,m}$ . When  $n > m$ , set  $z = 1$  and all unused coordinates to zero; when  $n = m$ , just use the  $m^2$  coordinates  $x_{ab}$ . Each resulting polynomial is an affine determinant of size  $n$ , and the limit is  $\text{per}_m$ . This proves the converse. Finally, a determinant of size less than  $m$  has degree less than  $m$ , as does every polynomial in its coefficientwise closure. Thus  $\overline{\text{dc}}(\text{per}_m) \geq m$ , and the stated range  $n \geq m$  covers every size that can satisfy the affine condition.  $\square$ 

The quantitative obstruction used in the proof depends on the degree and the number of variables of a smooth homogeneous polynomial. Here smoothness means that the projective zero set has no point at which all first partial derivatives vanish.

<span id="page-6-0"></span>**Theorem 2.3** (Lower bound for smooth homogeneous forms). *Let  $G \in \mathbb{C}[x_1, \dots, x_d]$  be a nonzero homogeneous polynomial of degree  $r \geq 2$ , where  $d \geq 2$ . If its zero set in  $\mathbb{P}^{d-1}$  is smooth, then*

$$\overline{\text{dc}}(G) \geq \frac{(r-1)(d-1)}{4e}.$$

The complete proof is in Section 8. For a constant vector  $w \in \mathbb{C}^d$ , write

$$\partial_w G = \sum_{j=1}^d w_j \frac{\partial G}{\partial x_j}$$

for the first directional derivative, or *first polar*, of  $G$ . If  $G$  is a coefficientwise limit of affine determinants of size  $n$ , the proof chooses  $d - 2$  first polars whose common intersection with the hypersurface consists of  $r(r-1)^{d-2}$  simple points. It then shows that these selected points persist for one sufficiently close determinant and satisfy

$$r(r-1)^{d-2} \leq 2^{d-2} \binom{2n-1}{d-1} \leq \left( \frac{4en}{d-1} \right)^{d-1}. \quad (2.1)$$

The binomial coefficient is understood to be zero when  $d - 1 > 2n - 1$ ; in that case the positive left side already rules out the approximation. The first inequality comes from lifting the selected points to the right and left kernel lines of the determinant matrix and counting the resulting bilinear equations. Taking the  $(d - 1)^{\text{st}}$  root gives the theorem. The proof establishes persistence and simplicity of those selected lifts using only coefficientwise closeness of the determinant polynomials, so it allows unbounded coefficients in the approximating matrices.

This comparison specifies our construction's target. A nonzero homogeneous form of degree proportional to  $k$  in quadratically many variables, with a smooth projective zero set, forces cubic determinant size. We now produce such a form as a fixed affine restriction of a permanent whose size is linear in  $k$ .

<!-- page 8 -->

<span id="page-7-0"></span>

## 3 Selecting a coefficient by a permanent projection

We realize a coefficient of a diagonally shifted permanent as an affine projection of a larger permanent. The construction selects prescribed exponents in two auxiliary variables while keeping the larger permanent’s size linear in the order of the shifted permanent.

Fix integers  $k \geq 1$  and  $0 \leq q \leq \lfloor k/2 \rfloor$ , and put  $r = k - 2q$ . Let  $\theta_1, \dots, \theta_k$  be indeterminates and put  $D = \text{diag}(\theta_1, \dots, \theta_k)$ . Let  $X = (X_{ij})_{1 \leq i, j \leq k}$  be a matrix of independent variables. Define the integral coefficient polynomial  $G_D \in \mathbb{Z}[\theta_1, \dots, \theta_k][X_{ij} : 1 \leq i, j \leq k]$  by

<span id="page-7-5"></span>
$$G_D(X) = [s^q t^q] \operatorname{per}_k(X + sI + tD). \quad (3.1)$$

The brackets denote coefficient extraction in the auxiliary variables  $s, t$ . For a tuple of values  $\theta$  in any field, we use the same notation  $G_D$  for the specialized polynomial. Write  $[k] = \{1, \dots, k\}$ . Expanding the diagonal entries gives

<span id="page-7-2"></span>
$$G_D(X) = \sum_{\substack{S, T \subseteq [k], |S|=|T|=q \\ S \cap T = \emptyset}} \left( \prod_{i \in T} \theta_i \right) \text{per}(X_{C,C}), \quad C = [k] \setminus (S \cup T). \quad (3.2)$$

Indeed,  $S$  records the diagonal positions contributing  $s$ , and  $T$  those contributing  $t\theta_i$ . The two sets are disjoint because each row and column is used once in a permanent term. After these fixed diagonal positions are removed, the remaining permutation is an arbitrary permutation of  $C$ , and these data recover the original term uniquely. Thus no additional factorial occurs in (3.2). Every summand is homogeneous of degree  $r$  in  $X$ . We use the convention that the permanent of the empty matrix is 1.

We use the matching interpretation of a permanent. A matrix’s rows and columns form the two vertex classes of a bipartite graph, with each entry as the weight of the edge joining its row to its column. The permanent is the sum, over perfect matchings, of the products of their edge weights. Negative weights are allowed. Weighted matching gadgets and cancellation are classical tools of Valiant’s projection framework [24]. The practice of fixing external choices before summing internal completions also appears in his permanent reduction [25, Lemma 3.1 and its proof]. Signed gadgets enforcing equality of edge choices also appear in Dell, Husfeldt, Marx, Taslaman and Wahlén [7, Section 3 and Figure 2]. Here we give the weights and completion counts needed for a construction of linear size.

<span id="page-7-1"></span>**Proposition 3.1** (Coefficient projection). *Let  $k \geq 1$  and  $0 \leq q \leq \lfloor k/2 \rfloor$  be integers, put  $r = k - 2q$ , and let  $D = \text{diag}(\theta_1, \dots, \theta_k)$  with  $\theta_i \in \mathbb{C}$ . For every integer  $m \geq 11k - 2q$ , there is an  $m \times m$  matrix  $A(X)$  of complex affine-linear forms such that*

<span id="page-7-3"></span>
$$\text{per}_m(A(X)) = a_0 G_D(X), \quad a_0 = (-2)^{2k} ((k-q)!)^4 \neq 0. \quad (3.3)$$

Its entrywise homogenization $B(X, z)$ is a matrix of homogeneous linear forms whose permanent is the degree-$m$ homogenization of $a_0 G_D$:

<span id="page-7-4"></span>
$$\text{per}_m(B(X, z)) = a_0 z^{m-r} G_D(X). \quad (3.4)$$

The construction requires no distinctness or nonvanishing assumption on the entries of D.

*Proof.* Start with  $k$  main rows and columns carrying the edges  $X_{ij}$ . At each diagonal position add two labeled special edges, with weights

$$w_{i,1} = 1, \quad w_{i,2} = \theta_i.$$

<!-- page 9 -->

We call them the first and second color. At this intermediate stage they are parallel to the ordinary edge  $X_{ii}$ . The three labels record the choices  $X_{ii}$ ,  $s$ , and  $t\theta_i$  in the diagonal entry, with the factors  $s, t$  omitted from the two special weights. The coefficient of  $s^q t^q$  in the shifted permanent is therefore the weighted sum of main matchings using exactly  $q$  special edges of each color, as in (3.2). We will count each color in a separate gate and couple each special main edge to the corresponding distinguished edge of its gate.

*A gate imposing one prescribed count.* Put  $h = k - q$ . Take  $k$  original rows and columns, with distinguished diagonal edges of weight 1, and  $h$  additional rows and columns. Join every original row to every additional column and every additional row to every original column, all with weight 1. There are no other edges. Every additional row must occupy an original column, and every additional column must be occupied by an original row. Consequently exactly  $q$  distinguished edges occur in a perfect matching.

For each prescribed distinguished set  $S \subseteq [k]$  of size  $q$ , the remaining original rows match the additional columns in  $h!$  ways, and the additional rows match the remaining original columns in  $h!$  ways. These choices are independent. Hence the multiplicity for this exact set is

<span id="page-8-1"></span>
$$(h!)^2 = ((k - q)!)^2. \quad (3.5)$$

This also covers  $q = 0$ : all original rows and columns then match across the two groups.

*A gadget equating two edge choices.* Call the main and gate vertices *outer*. For one special main edge of weight  $w$  and its distinguished gate edge of weight 1, write the outer row endpoints as  $u_1, u_2$  and the outer column endpoints as  $v_1, v_2$ , respectively. These two edges have distinct endpoints. Delete them and add three fresh internal rows and three fresh internal columns, with weight matrix

$$H = \begin{pmatrix} -1 & -1 & 1 \\ -1 & -1 & 1 \\ 1 & 1 & 1 \end{pmatrix}. \quad (3.6)$$

For  $i = 1, 2$ , add an incoming edge from  $u_i$  to internal column  $i$  and an outgoing edge from internal row  $i$  to  $v_i$ . All four weights are 1, except that the first incoming edge has weight  $-2w$ .

Fix the subset  $I \subseteq \{1, 2\}$  of incoming edges used and the subset  $O \subseteq \{1, 2\}$  of outgoing edges used. Let  $\Phi_w(I, O)$  be the total weight of their internal completions, including the weights of those boundary edges. If  $|I| \neq |O|$ , the remaining internal row and column sets have different sizes, so there is no completion and  $\Phi_w(I, O) = 0$ . Otherwise

$$\Phi_w(I, O) = (-2w) \mathbf{1}^{\{1 \in I\}} \text{ per } H_{\{1,2,3\} \setminus O, \{1,2,3\} \setminus I}. \quad (3.7)$$

The complete table of  $\Phi_w$  is

<span id="page-8-0"></span>

| $I \setminus O$ | $\emptyset$ | $\{1\}$ | $\{2\}$ | $\{1, 2\}$ |  |
|-----------------|-------------|---------|---------|------------|--|
| $\emptyset$     | -2          | 0       | 0       | 0          |  |
| $\{1\}$         | 0           | 0       | 0       | 0          |  |
| $\{2\}$         | 0           | 0       | 0       | 0          |  |
| $\{1, 2\}$      | 0           | 0       | 0       | -2w.       |  |

To verify the six balanced cases, first per  $H = -2$ . Deleting any one row and any one column indexed in  $\{1, 2\}$  leaves  $\begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix}$ , whose permanent is  $-1 + 1 = 0$ . This includes the crossed choices  $I = \{1\}$ ,  $O = \{2\}$  and  $I = \{2\}$ ,  $O = \{1\}$ . Deleting both interface rows and columns leaves the entry  $H_{33} = 1$ ; the four external edge weights then have product  $-2w$ . The ten unbalanced cases have already been excluded.

<!-- page 10 -->

<span id="page-9-0"></span>![Network diagram: Bipartite graph with a central block and two color-coded nodes.]()

*[Diagram: Figure 2. Two boxes, "color 1: H, 3 rows + 3 columns" (top, ports c_2, c_1 on its left side and r_2, r_1 on its right side) and "color 2: H, 3 rows + 3 columns" (bottom, ports c_1, c_2 on its left and r_1, r_2 on its right). On the left, "gate 1 row i" connects to c_2 of the top box and "gate 2 row i" to c_2 of the bottom box; on the right, r_2 of the top box connects to "gate 1 column i" and r_2 of the bottom box to "gate 2 column i". The vertex "shared main row i" (left, middle) has an edge of weight -2 to c_1 of the top box, an edge of weight -2\theta_i to c_1 of the bottom box, and a horizontal edge labelled X_ii to the vertex "shared main column i" (right, middle); r_1 of each box connects to the shared main column i vertex.]*

Figure 2: Wiring after the two replacements at a fixed diagonal position  $i$ . Each box is a separate copy of  $H$  on three fresh rows and three fresh columns. Its incoming ports  $c_1, c_2$  are internal columns and its outgoing ports  $r_1, r_2$  are internal rows; their placement is schematic. The two copies share the main endpoints and have distinct gate and internal vertices. Unlabeled boundary edges have weight 1. The ordinary edge  $X_{ii}$  remains; other main and gate edges are omitted.

Thus  $\Phi_w(I, O)$  vanishes unless  $I = O = \emptyset$  or  $I = O = \{1, 2\}$ . In these two states the weights  $-2$  and  $-2w$  reproduce neither outer edge being used or both being used, with the common factor  $-2$ . The four balanced singleton states can have individual internal matchings; it is their sums that cancel.

*Combining the two counts.* Take two disjoint copies of the count gate, one for each color. For every  $i \in [k]$  and  $c \in \{1, 2\}$ , replace the special main edge of weight  $w_{i,c}$  and its distinguished gate edge by the equality gadget. Use fresh internal rows and columns for all  $2k$  gadgets. At a fixed index  $i$ , the two replacements share the main row and column, while their internal vertices and their gate endpoints remain distinct. Figure 2 shows these attachments.

Group the full matching sum by the set  $E$  of chosen edges outside the internal  $H$ -blocks. This set includes all chosen incoming and outgoing edges and must cover each outer vertex exactly once. Let  $w_{\text{out}}(E)$  be the product of the weights of the chosen edges whose two endpoints are outer. For the gadget indexed by  $(i, c)$ , write  $I_{i,c}, O_{i,c}$  for its boundary state. Since the internal vertex sets are disjoint, the total weight of all completions of  $E$  is

$$w_{\text{out}}(E) \prod_{i=1}^{k} \prod_{c=1}^{2} \Phi_{w_{i,c}}(I_{i,c}, O_{i,c}).$$

Each factor  $\Phi_{w_{i,c}}$  already includes its boundary edge weights;  $w_{\text{out}}(E)$  contains only the remaining chosen weights. By (3.8), this product vanishes unless every gadget has  $I_{i,c} = O_{i,c} = \emptyset$  or  $I_{i,c} = O_{i,c} = \{1, 2\}$ . Unbalanced states have no completion, and balanced singleton states cancel.

Now restrict to choices  $E$  for which every gadget has one of these two states. For each gadget with  $I_{i,c} = O_{i,c} = \{1, 2\}$ , replace its four boundary edges by the original special main edge and distinguished gate edge. For an empty state, insert neither original edge. Because  $E$  covers every outer vertex exactly once, this contraction gives a perfect matching in the graph before replacement, with each special main edge used if and only if its paired gate edge is used. Conversely, each such

<!-- page 11 -->

matching determines the set  $E$  and its boundary states uniquely. The table assigns  $-2w_{i,c}$  to a used pair of original weight  $w_{i,c}$ , and  $-2$  to an unused pair of weight 1. Hence its contribution is its original matching weight multiplied by exactly one factor  $-2$  for each of the  $2k$  gadgets. Shared main endpoints enter through the matching constraint enforced when  $E$  is fixed; the internal factorization uses disjoint vertices.

Each gate now forces exactly  $q$  special edges of its color. The two selected sets are disjoint by the main matching condition. For these sets, the two gates contribute  $((k - q)!)^4$  by (3.5), while the main matching sum is the corresponding summand of (3.2). The  $2k$  gadgets contribute  $(-2)^{2k}$ . This proves (3.3) for the unpadded construction.

Its number of rows, and separately its number of columns, is

$$k + 2(2k - q) + 3(2k) = 11k - 2q. \quad (3.9)$$

These terms count the main graph, the two count gates, and the fresh internal blocks. The final graph has no parallel special edges: their replacements lead to distinct internal columns. Its weight matrix therefore has entries that are variables or constants. Append an identity block to reach order  $m$ ; its unique matching has weight 1, so the permanent identity is preserved.

Finally, write this padded affine matrix as  $A(X) = A_0 + \sum_{i,j} X_{ij}A_{ij}$  and set  $B(X, z) = zA_0 + \sum_{i,j} X_{ij}A_{ij}$ . For  $z \neq 0$ , homogeneity gives

$$\text{per}_m B(X, z) = z^m \text{per}_m A(X/z) = a_0 z^m G_D(X/z) = a_0 z^{m-r} G_D(X).$$

Since  $m \geq k \geq r$ , both sides are polynomials. Their equality for  $z \neq 0$  proves their identity also at  $z = 0$ . The identity block is homogenized along with every other constant entry, so it contributes the additional power of  $z$  required in (3.4).  $\square$ 

The affine identity yields a comparison for every fixed affine substitution.

**Corollary 3.2.** *Under the hypotheses of Proposition 3.1, let  $d \geq 1$  be an integer and let  $\Lambda : \mathbb{C}^d \rightarrow \text{Mat}_k(\mathbb{C})$  be any fixed affine map. Then*

$$\overline{\text{dc}}(G_D \circ \Lambda) \leq \overline{\text{dc}}(\text{per}_m).$$

*In particular, this holds for every fixed linear restriction of  $G_D$ .*

*Proof.* Proposition 3.1 gives  $G_D \circ \Lambda = a_0^{-1} \text{per}_m \circ A \circ \Lambda$ . Apply Lemma 2.1 to the affine map  $A \circ \Lambda$  and the nonzero scalar  $a_0^{-1}$ . Both are fixed before any determinant approximation is chosen.  $\square$ 

*Remark 3.3.* The coefficient formula (3.1) and the subset formula (3.2) are integral and can be specialized over any field. The projection used for the complex border comparison requires the nonzero scalar  $a_0$ , whose factor  $(-2)^{2k}$  vanishes in characteristic two. The characteristic-two argument uses the integral coefficient expression specialized directly to  $\overline{\mathbb{F}}_2$ .

<span id="page-10-0"></span>

## 4 The adjugate scheme in characteristic two

We now study the coefficient formula (3.1) over

$$K = \overline{\mathbb{F}}_2.$$

In this characteristic the permanent equals the determinant. This lets us associate a plane curve and a finite adjugate scheme to every matrix  $X$ . Vanishing of the gradient will force this finite scheme to have large length.

<!-- page 12 -->

<span id="page-11-3"></span>Fix an integer  $k \geq 2$ , pairwise distinct elements  $\theta_1, \dots, \theta_k \in K$ , and  $D = \text{diag}(\theta_1, \dots, \theta_k)$ . Set

$$q = \left\lfloor \frac{k-1}{3} \right\rfloor, \quad r = k-2q, \quad c = r-1, \quad T = \binom{q+2}{2}. \quad (4.1)$$
Thus

Thus

$$2q + c = k - 1, \quad 0 \leq q \leq c. \quad (4.2)$$
For a polynomial, brackets denote extraction of the indicated monomial coefficient. We use the homogeneous degree- $r$  polynomial

$$G_D(X) = [s^q t^q] \text{per}_k(X + sI_k + tD) = [s^q t^q] \det(X + sI_k + tD). \quad (4.3)$$

Statements about its gradient below refer to the common zero locus of all its  $k^2$  entrywise partial derivatives; no equation  $G_D = 0$  is included in that definition.

For each fixed  $X \in \text{Mat}_k(K)$ , put

$$A = tD + uX, \quad M = sI_k + A, \quad F_X(s, t, u) = \det M, \quad C_X = V(F_X) \subset \mathbb{P}_K^2. \quad (4.4)$$
Here  $F_X$  has degree  $k$ , with coefficient 1 at  $s^k$ . We abbreviate  $C_X$  to  $C$  when  $X$  is fixed.

<span id="page-11-2"></span>**Lemma 4.1** (Projection of the auxiliary curve). *For every  $X \in \text{Mat}_k(K)$ , the curve  $C_X$  is reduced and the map*

$$\pi : C_X \longrightarrow \mathbb{P}_K^1, \quad [s : t : u] \longmapsto [t : u]$$

is finite flat of degree k and is étale over a nonempty open subset of the base. Every irreducible component of $C_X$ meets the line $u = 0$, and at each point of that intersection $M$ has rank $k - 1$.

Moreover,  $\pi^* \mathcal{O}_{\mathbb{P}^1}(1) = \mathcal{O}_C(1)$ , and

<span id="page-11-1"></span><span id="page-11-0"></span>

$$\pi_* \mathcal{O}_C = \bigoplus_{j=0}^{k-1} \mathcal{O}_{\mathbb{P}^1}(-j), \qquad \mathcal{E} := \pi_* \mathcal{O}_C(k-1) = \bigoplus_{j=0}^{k-1} \mathcal{O}_{\mathbb{P}^1}(k-1-j). \quad (4.5)$$

Proof. The restriction

$$F_X(s, t, 0) = \prod_{i=1}^k (s + t\theta_i) \quad (4.6)$$
is squarefree. If a positive-degree irreducible homogeneous factor  $H$  occurred at least twice in  $F_X$ , its restriction to  $u = 0$  could not vanish identically: otherwise  $u$  would divide  $F_X$ , contrary to (4.6). That restriction is a nonzero homogeneous polynomial of the same positive degree as  $H$ . Its square would divide (4.6), a contradiction. Thus  $C$  is reduced. The restriction of each irreducible factor is likewise a positive-degree binary form, so it has a projective zero over  $K$ . Hence every component meets  $u = 0$ .

The points on that line are

$$P_i = [-\theta_i : 1 : 0] \quad (1 \leq i \leq k).$$

At  $P_i$ , the matrix  $M$  is diagonal with exactly one zero entry. It has rank  $k - 1$ , and its  $i$ -th diagonal adjugate entry is  $\prod_{j \neq i} (\theta_j - \theta_i) \neq 0$ .

The only possible base point of the projection is  $[1 : 0 : 0]$ , which does not belong to  $C$  because  $F_X(1, 0, 0) = 1$ . On the base chart  $t \neq 0$ , use  $v = u/t$  and  $y = s/t$ . The inverse image has coordinate algebra

$$K[v, y] / \det(yI_k + D + vX).$$

<!-- page 13 -->

Its defining polynomial is monic of degree  $k$  in  $y$ ; consequently this algebra is free over  $K[v]$ , with basis  $1, y, \dots, y^{k-1}$ . The chart  $u \neq 0$  gives the same conclusion, so  $\pi$  is finite flat of degree  $k$ . At  $v = 0$  the monic polynomial has the distinct roots  $-\theta_1, \dots, -\theta_k$ . Its resultant with its  $y$ -derivative is nonzero there, and hence nonzero on an open subset of the base. Over that open subset the finite flat map is étale. In particular its generic algebra is a product of finite separable field extensions, also when  $k$  is even.

The sections  $t, u$  have no common zero on  $C$ , so they identify  $\pi^* \mathcal{O}_{\mathbb{P}^1}(1)$  with  $\mathcal{O}_C(1)$ . The two monic-polynomial bases satisfy

$$(s/u)^j = (t/u)^j (s/t)^j \quad (0 \leq j < k)$$

on their overlap. These are exactly the transition functions of  $\mathcal{O}_{\mathbb{P}^1}(-j)$ . This proves the first splitting in (4.5); tensoring by  $\mathcal{O}_{\mathbb{P}^1}(k-1)$  and using the projection formula proves the second.  $\square$ 

The fixed distinct-root fiber has established reducedness and a finite flat, generically separable projection. We next use the adjugate to turn a vanished coefficient into a lower bound on the length of a finite scheme.

Each entry of  $\text{adj } M$  is a homogeneous form of degree  $k - 1$ . Define its ideal on  $C$  intrinsically by

$$J = \text{im}(\mathcal{O}_C(1 - k)^{k^2} \xrightarrow{\text{entries of adj } M} \mathcal{O}_C), \quad Z = V_C(J). \quad (4.7)$$
Thus a local trivialization of  $\mathcal{O}_C(k-1)$  turns the adjugate entries into generators of  $J$ . Changing the trivialization multiplies all generators by a unit and leaves the ideal unchanged. By Lemma 4.1, each component of  $C$  contains a point at which an adjugate entry is nonzero. The support of  $\mathcal{O}_C/J$  therefore contains no component of  $C$ , so  $Z$  is a finite scheme. It may have nonreduced structure.

**Lemma 4.2** (Generation by adjugate entries). *Every homogeneous form of degree  $k-1$  that vanishes scheme-theoretically on  $Z$  is a constant  $K$ -linear combination of the entries of  $\text{adj } M$ .*

<span id="page-12-1"></span>Proof. All sheaves on the base in this proof are on P 1 K. The adjugate entries define a morphism

$$\psi : \text{Mat}_k(\mathcal{O}) \longrightarrow \mathcal{E}, \quad Y \longmapsto \text{tr}(Y \text{adj} M).$$

The trace pairs matrix entries in transposed order, so its image is the O-span of all adjugate entries. We first show that

<span id="page-12-0"></span>
$$\mathrm{im} \psi = \pi_*(J(k - 1)). \quad (4.8)$$

Work on either standard affine chart of the base and trivialize  $\mathcal{O}(1)$ . Write its coordinate ring as  $R$  the affine  $s$ -coordinate as  $y$ , and the corresponding matrix as  $A_0$ . The curve algebra is  $B = R[y]/(f)$ , where  $f = \det(yI_k + A_0)$ . Let  $Q$  be the  $R$ -span in  $B$  of the entries of  $\text{adj}(yI_k + A_0)$ . The adjugate identity gives, in  $B$ ,

$$y \operatorname{adj}(yI_k + A_0) = -A_0 \operatorname{adj}(yI_k + A_0).$$

Thus Q is stable under multiplication by y. Since B is generated by y over R, Q is already the B-ideal generated by these entries. Restoring the local trivialization proves (4.8) on both charts.

Put  $\mathcal{K} = \ker \psi$ . To lift every global section of  $\text{im } \psi$  to a constant matrix, it is enough to prove  $H^1(\mathcal{K}) = 0$ . We obtain this vanishing by comparing  $\mathcal{K}$  with the image of the commutator with  $A$ . The matrix  $A = tD + uX$  has entries in  $\mathcal{O}(1)$ , so the commutator defines the morphism

$$\chi : \text{Mat}_k(\mathcal{O}(-1)) \longrightarrow \text{Mat}_k(\mathcal{O}), \quad Y \mapsto AY - YA.$$

<!-- page 14 -->

At the base point  $[t : u] = [1 : 0]$ , the commutator is  $[D, -]$ . On the matrix unit  $E_{ij}$  it acts by multiplication by  $\theta_i - \theta_j$ . These multipliers are nonzero for  $i \neq j$ , including in characteristic two. Hence the commutator has rank  $k^2 - k$  at that point. At the same point, the images under  $\psi$  of the diagonal matrix units are the classes of

$$h_i(y) = \prod_{j \neq i} (y + \theta_j) \quad \text{in} \quad K[y]/ \prod_j (y + \theta_j).$$

Evaluation at the  $k$  distinct roots gives a diagonal matrix with nonzero diagonal, so these classes are independent and  $\psi$  has rank  $k$ , the rank of  $\mathcal{E}$ . Its generic rank is therefore  $k$ , and its generic kernel has dimension  $k^2 - k$ . The rank of  $\chi$  at  $[1 : 0]$  shows that its generic rank is at least  $k^2 - k$ , while  $\mathcal{I} \subset \mathcal{K}$  gives the opposite inequality. Thus  $\mathcal{I}$  and  $\mathcal{K}$  have equal generic rank. The quotient  $\mathcal{K}/\mathcal{I}$  is therefore a coherent torsion sheaf on  $\mathbb{P}^1$ .

We now use two exact sequences to compute  $H^1(\mathcal{K})$ . The first is

$$0 \longrightarrow \ker \chi \longrightarrow \mathcal{O}(-1)^{k^2} \longrightarrow \mathcal{I} \longrightarrow 0.$$

Since  $H^1(\mathbb{P}^1, \mathcal{O}(-1)) = 0$  and coherent  $H^2$  vanishes on  $\mathbb{P}^1$ , its cohomology sequence gives  $H^1(\mathcal{I}) = 0$ . These two facts follow, for example, from the usual computation with the two standard affine charts of  $\mathbb{P}^1$ . Next, a coherent torsion sheaf on  $\mathbb{P}^1$  has finite support and vanishing  $H^1$ . The sequence

$$0 \longrightarrow \mathcal{I} \longrightarrow \mathcal{K} \longrightarrow \mathcal{K}/\mathcal{I} \longrightarrow 0$$

therefore gives  $H^1(\mathcal{K}) = 0$ . Finally, the sequence

$$0 \longrightarrow \mathcal{K} \longrightarrow \mathcal{O}^{k^2} \longrightarrow \text{im } \psi \longrightarrow 0$$

shows that constant matrices surject onto

$$H^0(\mathbb{P}^1, \text{im } \psi) = H^0(C, J(k-1)),$$

where the equality uses (4.8) and finite pushforward.

Let  $P$  be a degree- $k-1$  homogeneous form vanishing on the scheme  $Z$ . Its restriction to  $C$  is a section of  $J(k-1)$ , so the preceding surjectivity expresses it on  $C$  as a constant linear combination of the adjugate entries. Their difference is a degree- $k-1$  form vanishing on  $C$ . Since the homogeneous ideal of this plane hypersurface is generated by  $F_X$ , of degree  $k$ , the difference is zero. Thus the equality holds as an equality of homogeneous forms.  $\square$ 

<span id="page-13-0"></span>**Proposition 4.3** (Length forced by the gradient). *With the parameters in (4.1), let  $X \in \text{Mat}_k(K)$  satisfy  $\nabla G_D(X) = 0$ . Then its adjugate zero scheme  $Z$  satisfies*

$$\text{length } Z \geq T = \binom{q+2}{2}.$$

*Proof.* Homogeneity and entrywise differentiation give

$$G_D(X) = [s^q t^q u^r] F_X, \quad \frac{\partial F_X}{\partial X_{ij}} = u(\text{adj } M)_{ji}.$$

Thus the gradient hypothesis is precisely the entrywise condition

$$[s^q t^q u^c] \text{adj } M = 0, \quad c = r-1. \tag{4.9}$$

<!-- page 15 -->

This calculation uses no division by the degree  $r$ . By Lemma 4.2, the functional  $\Lambda = [s^q t^q u^c]$  consequently vanishes on every degree- $k-1$  form that vanishes scheme-theoretically on  $Z$ .

The next comparison is the line-bundle case of Gałązka's catalecticant bound under this annihilation condition. It uses the multiplication map  $P \mapsto (Q \mapsto \Lambda(PQ))$ , where  $P$  and  $Q$  have degrees  $q$  and  $k-1-q$ , respectively [9, Theorem 4 and Propositions 6, 7, and 9 in arXiv:1605.08005v1]. The complementary monomials below compute this map directly over  $K$ .

Suppose that a degree- $q$  form

$$P = \sum_{i+j+\ell=q} a_{ij\ell} s^i t^j u^\ell$$

vanishes on  $Z$ . For each triple in this sum, the monomial

$$s^{q-i} t^{q-j} u^{c-\ell}$$

has nonnegative exponents because  $i, j, \ell \leq q \leq c$ . Its product with  $P$  still vanishes on  $Z$ , and has degree  $2q+c=k-1$ . Exactly one term contributes to its selected coefficient, giving

$$0 = \Lambda(s^{q-i} t^{q-j} u^{c-\ell} P) = a_{ij\ell}.$$

Hence  $P = 0$ . Restriction therefore induces an injection

$$H^0(\mathbb{P}^2, \mathcal{O}(q)) \hookrightarrow H^0(Z, \mathcal{O}_Z(q)).$$

The space on the left has dimension  $\binom{q+2}{2}$ . On a finite scheme over  $K$ , an invertible sheaf is free of rank one on each Artin local component, so its space of global sections has dimension equal to the scheme's length. The space on the right thus has dimension length  $Z$ , including all nonreduced multiplicities. The stated inequality follows.  $\square$ 

<span id="page-14-0"></span>

## 5 The conductor and the normalization defect

We next bound the length of the adjugate subscheme by the singularities of the plane curve. For a reduced projective curve  $C$ , let  $\nu : \tilde{C} \rightarrow C$  be its normalization and set

$$\delta(C) = \dim_K H^0(C, \nu_* \mathcal{O}_{\tilde{C}} / \mathcal{O}_C). \quad (5.1)$$

The normalization may be disconnected. The comparison below follows the evaluation-ideal argument of Fantechi–Göttsche–van Straten [8, Proposition C.2 and Corollary C.3]. Their setting is over  $\mathbb{C}$ ; we give the local proof needed here in arbitrary characteristic.

<span id="page-14-2"></span>**Lemma 5.1.** *Let  $k \geq 1$  be an integer, let  $K$  be an algebraically closed field, and let  $S$  be a discrete valuation ring containing  $K$ , with residue field  $K$  and fraction field  $Q$ . For  $A_0 \in \text{Mat}_k(S)$ , put*

$$M_0 = yI + A_0, \quad f = \det M_0, \quad B = S[y]/(f).$$

*Suppose that  $f$  is separable over  $Q$ . Let  $R$  be the normalization of  $B$  in  $B_Q = B \otimes_S Q$ , let*

$$\mathfrak{c} = \{a \in B : aR \subset B\},$$

*and let  $J_0 \subset B$  be the ideal generated by the entries of  $\text{adj } M_0$ . Then*

<span id="page-14-1"></span>
$$\mathfrak{c} \subset J_0, \quad \text{length}_S(B/J_0) \leq \text{length}_S(B/\mathfrak{c}) = \text{length}_S(R/B). \quad (5.2)$$

<!-- page 16 -->

*Proof.* Monicity makes  $B$  free over  $S$ , with basis  $1, y, \dots, y^{k-1}$ . In particular, it embeds into  $B_Q$ , a product of finite separable field extensions of  $Q$ , and is reduced. The integral closures of  $S$  and  $B$  in this algebra agree, since  $B$  is integral over  $S$ . They are finite over  $S$ . One way to see the finiteness directly is to use the sum of the field trace pairings on the factors of  $B_Q$ . This pairing is nondegenerate, so the lattice dual to  $B$  is finite free over  $S$ . If  $z \in B_Q$  is integral over  $S$ , then each  $zy^j$ , for  $0 \leq j < k$ , is integral because  $y$  is integral. Its trace lies in the integrally closed ring  $S$ , so  $z$  belongs to the dual lattice. The normalization is an  $S$ -submodule of that finite lattice and is therefore finite. The same finiteness conclusion follows by applying the normalization theorem [22, Tag 032L] to each field factor.

It follows that  $R$  is semilocal. Its localizations at maximal ideals are one-dimensional Noetherian normal local domains, hence discrete valuation rings [22, Tag 00PD]. All their residue fields are  $K$ . As a finite torsion-free  $S$ -module,  $R$  is free of rank  $k$ , and  $R/B$  has finite length.

*The adjugate ideal as an evaluation ideal.* Consider the  $B$ -module

$$L = \text{coker}(M_0 : B^k \longrightarrow B^k).$$

The same cokernel over  $S[y]$  is  $S^k$ , with  $y$  acting as  $-A_0$ : polynomial-vector division by the monic matrix  $yI + A_0$  reduces every class uniquely to a constant vector. The adjugate identity shows that  $f$  already kills this cokernel. Thus  $L$  is free of rank  $k$  over  $S$ .

Over a splitting field of  $f$ , the action of  $-A_0$  has  $k$  distinct eigenvalues, each with a one-dimensional eigenspace. Consequently  $L_Q$  is rank one over every field factor of  $B_Q$ , and  $L_Q \simeq B_Q$  as a  $B_Q$ -module. Fixing such an isomorphism embeds the  $S$ -free module  $L$  as a lattice in  $B_Q$ .

Define its evaluation ideal by

$$\tau_B(L) = \text{im} (\text{Hom}_B(L, B) \otimes_B L \longrightarrow B).$$

A homomorphism  $L \rightarrow B$  is a row annihilating  $M_0$  modulo  $f$ . Lift the row to  $b \in S[y]^{1 \times k}$ , so that  $bM_0 = fb'$  for another polynomial row  $b'$ . Multiplication by the adjugate gives

$$fb = fb' \text{adj} M_0.$$

We may cancel the nonzero  $f$  in the domain  $S[y]$ , obtaining  $b = b' \text{adj} M_0$ . Conversely, each adjugate row annihilates  $M_0$  modulo  $f$ . Evaluation on the standard generators of  $L$  therefore gives

$$\tau_B(L) = J_0. \tag{5.3}$$

*The conductor is contained in the evaluation ideal.* The fractional ideal  $I = RL \subset B_Q$  is free of rank one at every maximal localization of  $R$ . We claim that some  $h \in L$  generates it at all these localizations at once. Choose  $S$ -generators  $l_1, \dots, l_k$  of  $L$ . At a maximal ideal  $\mathfrak{m}$  of  $R$ , their images span the one-dimensional  $K$ -space  $I_{\mathfrak{m}}/\mathfrak{m}I_{\mathfrak{m}}$ . The coefficients  $(a_1, \dots, a_k) \in K^k$  for which  $\sum_i a_i l_i$  has zero image form a proper linear subspace. There are only finitely many such maximal ideals. Since  $K$  is infinite, we can avoid all these subspaces. The resulting  $h = \sum_i a_i l_i \in L$  generates every  $I_{\mathfrak{m}}$ , and hence  $I = hR$ .

In particular,  $h$  is nonzero in every field factor of  $B_Q$ . The rescaled module  $L' = h^{-1}L$  satisfies

$$B \subset L' \subset R :$$

it contains 1, and  $L \subset RL = hR$ . For  $a \in \mathfrak{c}$ , multiplication by  $a$  defines a homomorphism  $L' \rightarrow B$  whose value at 1 is  $a$ . Evaluation ideals are invariant under module isomorphism, so

$$\mathfrak{c} \subset \tau_B(L') = \tau_B(L) = J_0.$$

<!-- page 17 -->

We have identified the adjugate ideal with an evaluation ideal and shown that it contains the conductor. It remains to compute the conductor colength in terms of the normalization.

*The conductor colength.* Let  $\lambda : B \rightarrow S$  extract the coefficient of  $y^{k-1}$  in the monic remainder, and consider

<span id="page-16-0"></span>
$$\Phi : B \rightarrow B^\vee := \mathrm{Hom}_S(B, S), \quad \Phi(a)(b) = \lambda(ab). \quad (5.4)$$

This is  $B$ -linear for the action  $(a \cdot \ell)(b) = \ell(ab)$  on  $B^\vee$ . In the basis  $1, y, \dots, y^{k-1}$ , its matrix has entry  $\lambda(y^{i+j})$  in position  $(i, j)$ . That entry is zero when  $i + j < k - 1$ , and is one when  $i + j = k - 1$ . Reversing the columns therefore gives a triangular matrix with diagonal entries one. Thus  $\Phi$  is an isomorphism in every characteristic. The trace pairing above was used over  $Q$  to prove finiteness of  $R$ . This coefficient pairing supplies the self-duality over  $S$  used below.

The adjunction

$$\mathrm{Hom}_S(R, S) \simeq \mathrm{Hom}_B(R, \mathrm{Hom}_S(B, S))$$

sends  $\ell$  to the map  $x \mapsto [b \mapsto \ell(bx)]$ . Using  $\Phi$ , it identifies  $\mathrm{Hom}_S(R, S)$  with  $\mathrm{Hom}_B(R, B)$ . Every homomorphism in the latter module becomes a  $B_Q$ -linear endomorphism of  $B_Q$ , hence multiplication by some  $a \in B_Q$ . It takes  $R$  into  $B$  exactly when  $aR \subset B$ . Since  $1 \in R$ , this forces  $a \in B$ , and the possible multipliers are precisely  $\mathfrak{c}$ .

This identification respects restriction to  $B$ : for a multiplier  $a$ , the corresponding functional restricts to  $b \mapsto \lambda(ab) = \Phi(a)(b)$ . Hence restriction

<span id="page-16-1"></span>
$$R^\vee = \mathrm{Hom}_S(R, S) \rightarrow B^\vee \quad \text{has image } \Phi(\mathfrak{c}). \quad (5.5)$$

To compute its colength, choose bases for the two free  $S$ -lattices in which the inclusion  $B \subset R$  has elementary divisors  $\pi^{n_1}, \dots, \pi^{n_k}$ , where  $\pi$  is a uniformizer and the  $n_i$  are nonnegative. The quotient  $R/B$  has length  $\sum_i n_i$ , and the restriction on dual lattices has the same elementary divisors. By (5.4) and (5.5), its cokernel is isomorphic to  $B/\mathfrak{c}$ . This proves

$$\mathrm{length}_S(B/\mathfrak{c}) = \mathrm{length}_S(R/B).$$

The inclusion  $\mathfrak{c} \subset J_0$  now gives (5.2).  $\square$ 

<span id="page-16-2"></span>**Proposition 5.2.** *For each curve  $C = C_X$  and adjugate subscheme  $Z$  constructed in Section 4,*

$$\mathrm{length} Z \leq \delta(C). \quad (5.6)$$

*Proof.* By Lemma 4.1, the projection  $\pi : C \rightarrow \mathbb{P}_K^1$  is finite and flat, with a distinct-root fiber. It is therefore generically separable. At a closed point  $b$  of the base, take  $S = \mathcal{O}_{\mathbb{P}^1, b}$  and trivialize  $\mathcal{O}(1)$ . If  $y$  is the resulting  $s$ -coordinate and  $A_0$  represents  $tD + uX$ , the curve algebra is

$$B = S[y]/(\det(yI + A_0)).$$

The stalk of  $\pi_*(\mathcal{O}_C/J)$  is  $B/J_0$ , with  $J_0$  as in Lemma 5.1. Its normalization  $R$  gives the stalk  $R/B$  of  $\pi_*(\nu_* \mathcal{O}_{\widetilde{C}}/\mathcal{O}_C)$ . Indeed, normalization commutes with this localization. Changes of trivialization multiply the adjugate generators by units, so these are the intrinsic ideals and quotient sheaves.

Both quotient sheaves have finite support. At every closed point of the base, their finite-length  $S$ -modules have length equal to their  $K$ -dimension, because the residue field is  $K$ . Equivalently, each such length is the sum of the lengths at the curve points above that base point; no ramification factor enters. Summing (5.2) over  $b$  therefore gives

$$\mathrm{length} Z = \sum_b \mathrm{length}_{\mathcal{O}_{\mathbb{P}^1, b}}(B/J_0) \leq \sum_b \mathrm{length}_{\mathcal{O}_{\mathbb{P}^1, b}}(R/B) = \delta(C).$$

Only generic separability was needed. Nonreduced closed fibers and wild ramification are allowed by the coefficient pairing (5.4).  $\square$ 

<!-- page 18 -->

In particular, Proposition 4.3 yields

$$\nabla G_D(X) = 0 \implies \delta(C_X) \geq T. \quad (5.7)$$

<span id="page-17-0"></span>

## 6 From curve defects to matrix codimension

The preceding sections show that a critical matrix of the coefficient polynomial produces a reduced plane curve with large normalization defect. We now count these matrices by separating the choice of the curve from the choice of a matrix that produces it.

<span id="page-17-4"></span>**Proposition 6.1** (Gradient codimension). *Let  $K = \overline{\mathbb{F}}_2$ , let  $k \geq 2$ , and set*

$$q = \left\lfloor \frac{k-1}{3} \right\rfloor, \quad T = \binom{q+2}{2}.$$

*For pairwise distinct  $\theta_1, \dots, \theta_k \in K$ , put  $D = \text{diag}(\theta_1, \dots, \theta_k)$  and*

$$G_D(X) = [s^q t^q] \text{per}_k(X + sI + tD), \quad X \in \text{Mat}_k(K).$$

*Then*

$$\dim\{X \in \text{Mat}_k(K) : \nabla G_D(X) = 0\} \leq k^2 + k - T. \quad (6.1)$$

For the proof, fix these parameters and write

$$\Gamma_D = \{X \in \text{Mat}_k(K) : \nabla G_D(X) = 0\}.$$

Consider the morphism

<span id="page-17-3"></span>
$$f_D : \text{Mat}_k(K) \longrightarrow \mathbb{P}H^0(\mathbb{P}_K^2, \mathcal{O}(k)), \quad X \longmapsto [F_X], \quad F_X = \det(sI + tD + uX). \quad (6.2)$$

The coefficient of  $s^k$  is one, so a projective fiber fixes the polynomial  $F_X$  itself and hence the embedded curve  $C_X$ . Every curve in the image is reduced by Lemma 4.1. For  $X \in \Gamma_D$ , Propositions 4.3 and 5.2 give

<span id="page-17-2"></span>
$$T \leq \text{length } Z \leq \delta(C_X). \quad (6.3)$$

We will bound the dimension of  $f_D(\Gamma_D)$  using this defect, then bound the fibers of  $f_D$  by associating a finite subscheme of the fixed curve to each matrix in the fiber.

<span id="page-17-1"></span>

### 6.1 Curves with large normalization defect

Recall that, for a reduced curve  $C$  with normalization  $\nu : \tilde{C} \rightarrow C$ ,

$$\delta(C) = \text{length}(\nu_* \mathcal{O}_{\tilde{C}} / \mathcal{O}_C).$$

The normalization may be disconnected. We will keep track of its components explicitly when applying the dimension theorem for integral curves.

Over any algebraically closed field, let  $b \geq 1$  and  $0 \leq g \leq (b-1)(b-2)/2$  be integers. The locus of integral plane curves of degree  $b$  and normalization genus  $g$  is locally closed and, when nonempty, has dimension  $3b + g - 1$  [6, Lemma 2.6, Proposition 2.7, and Remark 2.8]. This is the cited theorem with surface  $\mathbb{P}^2$  and line bundle  $\mathcal{O}(b)$ . The locus includes every integral curve of the stated genus: the surface has no singular points to exclude, and nodality is not a hypothesis.

<!-- page 19 -->

<span id="page-18-1"></span>**Lemma 6.2.** *Let  $K$  be an algebraically closed field, and let  $k \geq 1$  and  $T \geq 0$  be integers. In the degree- $k$  plane linear system over  $K$ , the locus of reduced curves satisfying  $\delta(C) \geq T$  is constructible. If nonempty, it has dimension at most*

$$\frac{k(k+3)}{2} - T.$$

*Proof.* Write  $C = C_1 \cup \cdots \cup C_a$ , where the integral components have degrees  $b_i$  and normalization genera  $g_i$ . The Euler characteristics of the normalization and the curve are  $a - \sum_i g_i$  and  $1 - p_a(C)$ . The normalization exact sequence therefore gives

$$\delta(C) = p_a(C) - \sum_{i=1}^a g_i + a - 1, \quad p_a(C) = \frac{(k-1)(k-2)}{2}.$$

In particular, the term  $a - 1$  accounts for the disconnected normalization, and the identity includes the contribution of intersections between different components.

For fixed degrees and genera, multiplying the equations of the components defines a morphism from the product of their integral curve loci to the degree- $k$  linear system. Restricting to distinct factors gives precisely the reduced curves of this type. The image is constructible, and its dimension is at most

$$\begin{aligned} \sum_{i=1}^a (3b_i + g_i - 1) &= 3k + \sum_{i=1}^a g_i - a \\ &= \frac{k(k+3)}{2} - \delta(C). \end{aligned}$$

There are only finitely many degree and genus types:  $a \leq k$ ,  $\sum b_i = k$ , and  $0 \leq g_i \leq (b_i - 1)(b_i - 2)/2$ . The normalization identity determines  $\delta(C)$  from each type. The required locus is therefore a finite union of constructible images with the stated dimension bound.  $\square$ 

<span id="page-18-0"></span>

## 6.2 A row subscheme determines a matrix

Fix a curve  $C$  in the image of  $f_D$ , and let  $\mathcal{F}_C = f_D^{-1}([C])$ . Our remaining task is to bound this matrix fiber. For a critical matrix, its full-adjugate scheme  $Z$  supplied the defect bound (6.3) on its curve. We now use a row obtained from the adjugate to distinguish all matrices in the fixed fiber  $\mathcal{F}_C$ .

Put  $N = k(k-1)/2$ . For  $X \in \mathcal{F}_C$ , define

$$R_X = (1, \dots, 1) \text{ adj}(sI + tD + uX),$$

and define an ideal and its subscheme on the fixed curve by

$$J'_X = \text{im}(\mathcal{O}_C(1-k)^k \xrightarrow{R_X} \mathcal{O}_C), \quad Z'_X = V_C(J'_X). \quad (6.4)$$

Thus  $J'_X$  is locally generated by the row entries after trivializing their common twist. We use the prime to distinguish this row subscheme from the full-adjugate scheme  $Z$ .

After transposition, the equations  $R_X = 0$  say that an adjugate matrix annihilates a fixed vector. Adams, Harnad and Hurtubise use equations of this form for spectral divisors in a generic complex setting [1, Section 1b, equation (1.29) in arXiv:hep-th/9210089v1]. Here we prove the uniform finite length of  $Z'_X$  directly. The common boundary frame then makes this subscheme determine the matrix uniquely on a fixed embedded curve.

<!-- page 20 -->

<span id="page-19-2"></span>**Lemma 6.3** (The row subscheme). *For each  $X \in \mathcal{F}_C$ , the scheme  $Z'_X$  is finite of length  $N$ . If  $X, X' \in \mathcal{F}_C$  satisfy  $Z'_X = Z'_{X'}$  as subschemes of  $C$ , then  $X = X'$ .*

*Proof.* The projection  $\pi : C \rightarrow \mathbb{P}_{t:u}^1$  and the bundle

$$\mathcal{E} = \pi_* \mathcal{O}_C(k-1) = \bigoplus_{j=0}^{k-1} \mathcal{O}(k-1-j)$$

are fixed throughout  $\mathcal{F}_C$ . The entries of  $R_X$  give a map  $\rho_X : \mathcal{O}^k \rightarrow \mathcal{E}$  on  $\mathbb{P}^1$ . At  $b_0 = [1 : 0]$ , trivialize by  $t$  and put  $y = s/t$ . For every  $X$ , the map on this fiber sends the  $i$ -th standard basis vector to

<span id="page-19-1"></span>
$$h_i(y) = \prod_{j \neq i} (y + \theta_j) \quad \text{in} \quad K[y] / \prod_j (y + \theta_j). \quad (6.5)$$

Evaluation at the distinct roots  $-\theta_i$  shows that these  $k$  classes form a basis. In particular, all the maps  $\rho_X$  restrict to the same isomorphism at  $b_0$ . Each  $\rho_X$  is therefore generically full rank and injective as a sheaf map. Its cokernel is torsion of length

<span id="page-19-0"></span>
$$\text{length}(\text{coker } \rho_X) = \deg \mathcal{E} = \sum_{j=0}^{k-1} (k-1-j) = N. \quad (6.6)$$

On  $C$ , the adjugate identity gives

$$sR_X = -R_X(tD + uX).$$

On either affine base chart, the span of the row entries over the base ring is consequently stable under the affine  $s$ -coordinate. This coordinate generates the finite curve algebra over the base, so the span is already the ideal generated over the curve algebra, with its twist. Hence

$$\text{im} \rho_X = \pi_*(J'_X(k-1)).$$

Finite pushforward is exact, so

$$\text{coker } \rho_X = \pi_*(\mathcal{O}_{Z'_X}(k-1)).$$

This pushforward has finite support, and  $\pi$  is finite, so  $\mathcal{O}_{Z'_X}$  has finite support as well. Twisting preserves length, as does finite pushforward over the algebraically closed ground field. Equation (6.6) thus proves that  $Z'_X$  is finite of length  $N$ .

Suppose now that  $Z'_X = Z'_{X'}$ . Their ideal sheaves on the fixed curve are equal, so  $\rho_X$  and  $\rho_{X'}$  have the same image inside the same bundle  $\mathcal{E}$ . Since both maps are injective, there is an automorphism  $U$  of  $\mathcal{O}^k$  with

$$\rho_{X'} = \rho_X U.$$

Every such automorphism is an invertible constant matrix. Restricting this equality to  $b_0$ , where both maps are the same isomorphism (6.5), gives  $U = I$  and hence  $\rho_{X'} = \rho_X$ .

Multiplication by  $s$  maps  $\mathcal{E}$  to  $\mathcal{E}(1)$ , and the row identity says

$$s\rho_X = -\rho_X(1)(tD + uX).$$

The analogous equation for  $X'$  now gives  $\rho_X(1)u(X - X') = 0$ . The map  $\rho_X(1)$  is injective, so  $u(X - X') = 0$  as a matrix of sections of  $\mathcal{O}(1)$ . Since  $u$  is a nonzero section and  $X - X'$  is constant, this forces  $X = X'$ . The same argument works after extending the ground field, so the uniqueness statement also holds for geometric points.  $\square$ 

The lemma reduces the fiber count to the possible length- $N$  subschemes of  $C$ . We next bound the dimension of their Hilbert scheme in a form valid in characteristic two.

<!-- page 21 -->

<span id="page-20-0"></span>

### 6.3 Finite subschemes of a plane curve

For a punctual quotient of  $\mathcal{O}$ , Baranovsky's construction of punctual Quot schemes over  $\mathbb{C}$  uses commuting nilpotent operators and a cyclic vector after choosing a basis [3, Section 2, Lemma 2.2]. For the classical punctual-plane Hilbert dimension bound in arbitrary characteristic, see [20, Corollary 4.1]. The centralizer count below supplies the dimension bound needed here in every characteristic.

<span id="page-20-2"></span>**Lemma 6.4.** *Let  $C \subset \mathbb{P}_K^2$  be a reduced curve over an algebraically closed field  $K$ , and let  $N \geq 0$ . Then*

$$\dim \mathrm{Hilb}^N(C) \leq N.$$

*Proof.* Fix a point of the affine plane and an integer  $\ell \geq 1$ , and translate the point to the origin. Inside  $\mathrm{Hilb}^\ell(\mathbb{A}_K^2)$ , let  $P_\ell$  be the closed locus of quotients on which  $(x, y)^\ell$  acts by zero. Its geometric points are precisely the punctual subschemes supported at the origin: in a length- $\ell$  local algebra, the  $\ell$ -th power of the maximal ideal is zero.

The frame bundle of the tautological quotient algebra over  $P_\ell$  has dimension  $\dim P_\ell + \ell^2$ . In a frame, multiplication by the two coordinates gives commuting nilpotent matrices  $A, B$  of size  $\ell$ , and the unit gives a cyclic vector  $v \in K^\ell$ , meaning  $K[A, B]v = K^\ell$ . These data recover the ideal as

$$\{f \in K[x, y] : f(A, B)v = 0\},$$

and recover its frame. Thus the resulting morphism from the frame bundle to the finite-type scheme of such triples is injective on geometric points. Its geometric fibers have dimension zero, which suffices for a dimension upper bound.

There are finitely many nilpotent Jordan types for  $A$ . If its linear centralizer has dimension  $j$ , then its group centralizer is the open set of invertible elements in that vector space. The conjugacy orbit of  $A$  therefore has dimension  $\ell^2 - j$ . Within its centralizer, the nilpotent choices of  $B$  have dimension at most  $j - 1$ : they satisfy  $\det B = 0$ , whereas the determinant is one at the identity matrix in the same centralizer. This argument works in every characteristic. Consequently the commuting nilpotent pairs have dimension at most  $\ell^2 - 1$ . The choice of the cyclic vector adds at most  $\ell$  parameters, so

$$\dim P_\ell + \ell^2 \leq \ell^2 + \ell - 1, \quad \dim P_\ell \leq \ell - 1.$$

Fix  $p \in C$  and choose an affine plane chart around it, translated so that  $p$  is the origin. Inside the Hilbert scheme of this affine part of  $C$ , impose the same condition that the  $\ell$ -th power of the maximal ideal of  $p$  acts by zero. The resulting locus is a closed subscheme of  $P_\ell$ , and its geometric points are exactly the length- $\ell$  subschemes of  $C$  supported at  $p$ . Its dimension is therefore at most  $\ell - 1$ , including when  $p$  is singular. Fix a positive length type  $\ell_1 + \cdots + \ell_a = N$ . Consider ordered distinct points  $(p_1, \dots, p_a)$  of  $C$  together with subschemes of lengths  $\ell_i$  supported at  $p_i$ . This incidence is algebraic: containment in the  $\ell_i$ -th infinitesimal neighborhood of the moving point can be imposed using the  $\ell_i$ -th power of the diagonal ideal on  $C \times C$ . The support parameters have dimension at most  $a$ , and the fibers have dimension at most  $\sum_i (\ell_i - 1) = N - a$ . The incidence therefore has dimension at most  $N$ . Taking disjoint unions of its subschemes maps it to  $\mathrm{Hilb}^N(C)$ . Finitely many length types cover all geometric points of this Hilbert scheme, proving the claim. The case  $N = 0$  is immediate.  $\square$ 

<span id="page-20-1"></span>

### 6.4 The matrix fibers and the gradient locus

We now use the universal family of length- $N$  subschemes to compare the matrix fiber with  $\mathrm{Hilb}^N(C)$ .

<!-- page 22 -->

<span id="page-21-2"></span>**Proposition 6.5** (Dimension of a matrix fiber). *For the morphism  $f_D$  in (6.2), every fiber has dimension at most  $N = k(k - 1)/2$ .*

*Proof.* Fix a curve  $C$  in the image and its fiber  $\mathcal{F}_C$ . Form

$$\mathcal{I}_C = \{(X, Z') \in \mathcal{F}_C \times \text{Hilb}^N(C) : R_X|_{Z'} = 0\}.$$

This is a closed incidence. Indeed, restrict the row entries to the universal finite flat subscheme over the Hilbert scheme and push forward their common twist. This produces sections of a vector bundle on the product, whose zero locus is  $\mathcal{I}_C$ .

Every matrix  $X$  occurs in the incidence with its subscheme  $Z'_X$ . Conversely, row vanishing on  $Z'$  means  $J'_X \subset I_{Z'}$ , so  $Z' \subset Z'_X$ . The scheme  $Z'$  has length  $N$  by its membership in the Hilbert scheme, and  $Z'_X$  has length  $N$  by Lemma 6.3. Therefore they are equal. The same lemma shows that each fiber of  $\mathcal{I}_C$  over  $\text{Hilb}^N(C)$  has at most one geometric point. Such a finite-type fiber has dimension zero when nonempty, even if it is nonreduced. Projection to  $\mathcal{F}_C$  is surjective on geometric points, so

$$\dim \mathcal{F}_C \leq \dim \mathcal{I}_C \leq \dim \text{Hilb}^N(C) \leq N,$$

where the last inequality is Lemma 6.4.  $\square$ 

*Proof of Proposition 6.1.* By (6.3), every curve in  $f_D(\Gamma_D)$  has normalization defect at least  $T$ . Lemma 6.2 bounds the dimension of this constructible image by  $k(k + 3)/2 - T$ . Each fiber of the restriction of  $f_D$  to  $\Gamma_D$  is contained in a full matrix fiber and has dimension at most  $N$  by Proposition 6.5. Consequently

$$\dim \Gamma_D \leq \frac{k(k + 3)}{2} - T + \frac{k(k - 1)}{2} = k^2 + k - T,$$

as asserted.  $\square$ 

<span id="page-21-0"></span>

## 7 Characteristic transfer and smooth linear sections

Proposition 6.1 bounds an affine gradient locus in characteristic two. We now transfer that bound to complex parameters, then choose a linear section on which the coefficient polynomial defines a smooth projective hypersurface. The final proof will combine the resulting affine permanent projection with Theorem 2.3 to obtain the cubic lower bound.

<span id="page-21-1"></span>

### 7.1 Transferring the gradient bound

The proper family used for specialization is the projective zero scheme of the partial derivatives. In characteristic two this scheme need not be the singular scheme of the hypersurface itself. After passing to characteristic zero, Euler's identity will identify the two.

<span id="page-21-3"></span>**Lemma 7.1** (Specialization of a gradient locus). *Let*

$$F(\theta, x) \in \mathbb{Z}[\theta_1, \dots, \theta_a][x_1, \dots, x_v]$$

*be homogeneous of degree  $r \geq 2$  in  $x$ , where  $v \geq 2$ , and let  $1 \leq \delta \leq v$  be an integer. Suppose some  $\bar{\theta} \in \overline{\mathbb{F}}_2^a$  satisfies*

$$\dim V_{\mathbb{A}_{\overline{\mathbb{F}}_2}^v}(\partial_{x_1} F_{\bar{\theta}}^-, \dots, \partial_{x_v} F_{\bar{\theta}}) \leq v - \delta.$$

<!-- page 23 -->

Then there is a nonempty Zariski open subset  $U \subset \mathbb{A}_{\mathbb{C}}^a$  such that, for every  $\theta \in U$ , the polynomial  $F_{\theta}$  is nonzero and

<span id="page-22-2"></span>
$$\dim \text{Sing } V_{\mathbb{P}_{\mathbb{C}}^{v-1}}(F_{\theta}) \leq v - 1 - \delta. \quad (7.1)$$

We use dimension  $-1$  for the empty projective scheme.

*Proof.* Put  $R = \mathbb{Z}[\theta_1, \dots, \theta_a]$  and  $S = \text{Spec } R$ . The homogeneous ideal

$$I = (\partial_{x_1} F, \dots, \partial_{x_v} F) \subset R[x_1, \dots, x_v]$$

defines a closed subscheme

<span id="page-22-0"></span>
$$\mathcal{Z} = \text{Proj}(R[x]/I) \subset \mathbb{P}_S^{v-1}. \quad (7.2)$$

Its structural morphism  $\pi : \mathcal{Z} \rightarrow S$  is projective, hence proper. Differentiation commutes with specialization, and the closed projective subscheme in (7.2) commutes with base change. Thus its geometric fibers are exactly the projective gradient-zero schemes of the specialized polynomials.

The derivatives have positive homogeneous degree  $r - 1$ . At  $\bar{\theta}$ , their affine zero set is a cone. If its projectivization is nonempty, its dimension is one less than that of the cone: on each projective coordinate chart the corresponding punctured cone is a product with  $\mathbb{G}_m$ . If the projectivization is empty, the same upper bound holds with our convention. Hence

$$\dim \mathcal{Z}_{\bar{\theta}} \leq v - 1 - \delta.$$

Let  $s \in S$  be the image of the geometric point  $\bar{\theta}$ . The dimension of a scheme of finite type over a field is unchanged by extending that field, so the same bound holds for  $\mathcal{Z}_s$ . If  $v - 1 - \delta \geq 0$ , upper semicontinuity of fiber dimension for the proper morphism  $\pi$  gives an open neighborhood  $U_S$  of  $s$  on which this bound holds [22, Tag 0D4I]. If  $v - 1 - \delta = -1$ , the fiber  $\mathcal{Z}_s$  is empty. Properness makes  $\pi(\mathcal{Z})$  closed, so  $U_S = S \setminus \pi(\mathcal{Z})$  is an open neighborhood of  $s$  whose fibers are all empty. Thus the required neighborhood exists in every case, without a flatness assumption.

Since  $S$  is integral,  $U_S$  contains its generic point, which has characteristic zero. To see explicitly that the open has complex points, choose a nonempty principal open  $D(h) \subset U_S$ , with  $0 \neq h \in R$ . The polynomial  $h$  remains nonzero over  $\mathbb{C}$ , so  $D(h)_{\mathbb{C}}$  is nonempty. We may take  $U = (U_S)_{\mathbb{C}}$ . The same invariance under field extension shows that every complex fiber over  $U$  satisfies

<span id="page-22-1"></span>
$$\dim V_{\mathbb{P}_{\mathbb{C}}^{v-1}}(\nabla F_{\theta}) \leq v - 1 - \delta. \quad (7.3)$$

Since  $\delta > 0$ ,  $F_{\theta}$  cannot be the zero polynomial: otherwise the left side of (7.3) would be  $v - 1$ . Over  $\mathbb{C}$ , Euler's identity gives

$$rF_{\theta} = \sum_{i=1}^v x_i \partial_{x_i} F_{\theta}.$$

Thus the ideals  $(F_{\theta}, \nabla F_{\theta})$  and  $(\nabla F_{\theta})$  agree. These equations describe the actual projective hypersurface singular scheme. Indeed, on the chart  $x_i \neq 0$ , put  $z_j = x_j/x_i$  for  $j \neq i$  and  $f_i = F_{\theta}/x_i^r$ . The hypersurface has equation  $f_i = 0$  and cotangent presentation

$$\mathcal{O}_{V(f_i)} \xrightarrow{df_i} \mathcal{O}_{V(f_i)}^{v-1} \longrightarrow \Omega_{V(f_i)/\mathbb{C}} \longrightarrow 0.$$

Its  $(v - 2)$ -nd Fitting ideal is generated by the local partial derivatives of  $f_i$ . On  $f_i = 0$ , these are the homogeneous gradient equations in this chart: Euler's identity supplies the derivative in the omitted  $x_i$  direction. The Jacobian criterion therefore identifies this scheme with the singular scheme. Equation (7.3) proves (7.1).  $\square$ 

All coefficients in (7.2) are integral; in particular, the construction does not invert 2 or  $r$ . Division by  $r$  occurs only in characteristic zero. In applying the lemma to  $G_D$ , we use its coefficient formula (3.1), before multiplying by the projection scalar  $a_0$ , which vanishes in characteristic two.

<!-- page 24 -->

<span id="page-23-0"></span>

## 7.2 A smooth section of the required dimension

Avoiding the singular locus of a hypersurface is one condition on a linear section. The section must also meet its smooth locus transversely. The following incidence calculation establishes both conditions and keeps track of the projective dimension.

<span id="page-23-1"></span>**Proposition 7.2** (Smooth linear section). *Let  $F$  be a nonzero homogeneous complex polynomial of degree  $r \geq 2$  on a vector space  $V$  of dimension  $v$ . Set  $Y = V_{\mathbb{P}(V)}(F)$ , and suppose*

$$\dim \text{Sing } Y \leq v - 1 - \delta$$

*for an integer  $\delta \geq 1$ . If  $2 \leq d < v$  and  $d - 1 < \delta$ , then a nonempty Zariski open subset of  $\text{Gr}(d, V)$  consists of subspaces  $H$  for which  $F|_H$  is nonzero and defines a smooth degree- $r$  hypersurface in  $\mathbb{P}(H)$ .*

*Proof.* Write  $\mathcal{G} = \text{Gr}(d, V)$ , so  $\dim \mathcal{G} = d(v - d)$ . A point of  $\mathcal{G}$  is a vector subspace of dimension  $d$ , whose projectivization has dimension  $d - 1$ .

First consider pairs  $(p, H)$  with  $p \in \text{Sing } Y$  and  $p \in \mathbb{P}(H)$ . For fixed  $p$ , the choices of  $H$  form  $\text{Gr}(d - 1, V/p)$ , of dimension  $(d - 1)(v - d)$ ; here  $p$  also denotes its line in  $V$ . This incidence has dimension at most

$$(v - 1 - \delta) + (d - 1)(v - d) = \dim \mathcal{G} + d - 1 - \delta < \dim \mathcal{G}.$$

Its projection to  $\mathcal{G}$  is closed because  $\text{Sing } Y$  is projective. It is a proper subset, so outside it the section avoids every singular point of  $Y$ .

For  $p = [x] \in Y_{\text{reg}}$ , the nonzero differential  $dF_x$  has a kernel  $K_p \subset V$  of dimension  $v - 1$ . Euler's identity at  $F(x) = 0$  shows that  $p \subset K_p$ . If  $p \subset H$ , the restricted equation is singular at  $p$  exactly when

$$p \subset H \subset K_p.$$

The homogeneous partial derivatives define the Gauss morphism  $Y_{\text{reg}} \rightarrow \mathbb{P}(V^*)$ ,  $p = [x] \mapsto [dF_x]$ . The pairs above form a closed incidence in  $Y_{\text{reg}} \times \mathcal{G}$ : they are the inverse image of the closed flag incidence  $p \subset H \subset \ker \ell$  under  $(p, H) \mapsto (p, H, [dF_x])$ . For fixed  $p$ , these subspaces form  $\text{Gr}(d - 1, K_p/p)$ , of dimension  $(d - 1)(v - d - 1)$ . Since  $\dim Y_{\text{reg}} \leq v - 2$ , this tangency incidence has dimension at most

$$(v - 2) + (d - 1)(v - d - 1) = d(v - d) - 1.$$

Its image in  $\mathcal{G}$  is constructible, and the closure of that image has dimension at most  $\dim \mathcal{G} - 1$ . Removing this closure and the preceding singular-point incidence image leaves a nonempty open subset of the irreducible Grassmannian.

For  $H$  in that open, every zero of  $F|_H$  has nonzero differential on  $H$ . The restriction cannot vanish identically: if it did, every point  $p \in \mathbb{P}(H)$  would lie in  $Y$ , singular avoidance would put it in  $Y_{\text{reg}}$ , and differentiation of the zero restriction would force  $H \subset K_p$ , contrary to the tangency exclusion.

Thus  $F|_H$  is a nonzero homogeneous polynomial of degree  $r$ . Since  $d \geq 2$ , it defines a nonempty hypersurface of dimension  $d - 2$  in  $\mathbb{P}(H)$ . The nonzero differentials prove its smoothness.  $\square$ 

<!-- page 25 -->

<span id="page-24-0"></span>

## 7.3 A smooth form obtained from the permanent

<span id="page-24-1"></span>We now apply the two geometric results to the coefficient polynomial. The resulting form has linear degree and quadratically many variables, and is an affine projection of a permanent of linear size. **Proposition 7.3** (A smooth form obtained from the permanent). *Let  $k \geq 128$  be an integer, and put*

$$q = \left\lfloor \frac{k-1}{3} \right\rfloor, \quad r = k-2q, \quad d = \left\lfloor \frac{k^2}{100} \right\rfloor.$$

*There is a nonzero homogeneous polynomial  $G \in \mathbb{C}[x_1, \dots, x_d]$  of degree  $r$  such that its zero set in  $\mathbb{P}_{\mathbb{C}}^{d-1}$  is smooth and, for every integer  $m \geq 11k - 2q$ , there is an affine map  $\Phi_m : \mathbb{C}^d \rightarrow \text{Mat}_m(\mathbb{C})$  satisfying*

$$G = \text{per}_m \circ \Phi_m.$$

*The parameters also satisfy*

$$r - 1 \geq \frac{k}{4}, \quad d - 1 \geq \frac{k^2}{200}.$$
*Proof.* Set  $T = \binom{q+2}{2}$ . Since  $k \geq 128$ ,

$$q \geq \frac{k-4}{3} \geq \frac{k}{4}, \quad T \geq \frac{q^2}{2} \geq \frac{k^2}{32}.$$
$$\Delta := T - k \geq \frac{k^2}{32} - k \geq \frac{k^2}{64} > 0. \quad (7.4)$$

Also  $T \leq (k+2)(k+5)/18 < k^2$  for these  $k$ , so  $1 \leq \Delta \leq k^2$ .

Choose pairwise distinct  $\bar{\theta}_1, \dots, \bar{\theta}_k \in \overline{\mathbb{F}}_2$  and put  $\bar{D} = \text{diag}(\bar{\theta}_1, \dots, \bar{\theta}_k)$ . Proposition 6.1 gives

<span id="page-24-2"></span>
$$\dim V_{\mathbb{A}^{k^2}_{\overline{\mathbb{F}}_2}}(\nabla G_{\bar{D}}) \leq k^2 + k - T = k^2 - \Delta.$$

The coefficient formula (3.1), with the  $\theta_i$  treated as indeterminates, is integral in these parameters and homogeneous of degree  $r$  in the  $k^2$  matrix variables. Moreover,

$$r - 1 = k - 2q - 1 \geq \frac{k - 1}{3} \geq \frac{k}{4},$$

so  $r \geq 2$ . Lemma 7.1 supplies a nonempty open subset  $U \subset \mathbb{A}_{\mathbb{C}}^k$ . Choose  $\theta = (\theta_1, \dots, \theta_k) \in U(\mathbb{C})$  and put  $D = \text{diag}(\theta_1, \dots, \theta_k)$ . Then  $G_D \neq 0$  and

$$\dim \text{Sing } V_{\mathbb{P}^{k^2-1}_{\mathbb{C}}}(G_D) \leq k^2 - 1 - \Delta.$$

The complex coefficient projection permits arbitrary diagonal entries for this D.

For  $d = \lfloor k^2/100 \rfloor$ , we have  $2 \leq d < k^2$ , and (7.4) gives

$$d - 1 < \frac{k^2}{100} < \frac{k^2}{64} \leq \Delta.$$

**Proposition 7.2** therefore supplies a subspace  $H \subset \text{Mat}_k(\mathbb{C})$  of dimension  $d$  such that  $G_D|_H$  is nonzero and defines a smooth degree- $r$  hypersurface in  $\mathbb{P}(H)$ . Choose a linear isomorphism  $\Lambda: \mathbb{C}^d \rightarrow H$  and set  $G = G_D \circ \Lambda$ . This gives the asserted smooth form. The remaining scale estimate is

$$d - 1 \geq \frac{k^2}{100} - 2 \geq \frac{k^2}{200},$$

<!-- page 26 -->

where the last inequality holds for $k \geq 20$ .

Finally,  $0 \leq 3q \leq k - 1$ , so  $0 \leq q \leq \lfloor k/2 \rfloor$ . For each integer  $m \geq 11k - 2q$ , Proposition 3.1 gives a matrix  $A_m(X)$  of affine-linear forms with

$$\text{per}_m(A_m(X)) = a_0 G_D(X), \quad a_0 \neq 0.$$

Compose  $A_m$  with  $\Lambda$  and multiply its first row by  $a_0^{-1}$ . The resulting affine map  $\Phi_m : \mathbb{C}^d \rightarrow \text{Mat}_m(\mathbb{C})$  satisfies  $\text{per}_m \circ \Phi_m = G$ , as required.  $\square$ 

<span id="page-25-0"></span>

## 8 Counting polars of a smooth hypersurface

We now prove Theorem 2.3. A smooth degree- $r$  hypersurface in  $\mathbb{P}^{d-1}$  supplies  $r(r-1)^{d-2}$  simple intersections with first polars. These points persist for one sufficiently close affine determinant. Right and left kernel variables then express each selected intersection by bilinear equations, whose multidegrees give the numerical comparison stated in Section 2. The determinant kernel-incidence count and its Schur-complement reduction build on [21, Theorem 3 and Section 3.1]. We give the argument needed here for finitely many simple polar intersections, including unrestricted affine limits and possible excess components of the incidence.

For a constant vector  $w \in \mathbb{C}^N$ , write

$$\partial_w F = \sum_{j=1}^N w_j \frac{\partial F}{\partial x_j}.$$

We call this an ambient first polar: after restricting to an affine slice, the direction w need not be tangent to the slice. A common zero of s equations in s local coordinates is simple if its full Jacobian is invertible.

<span id="page-25-1"></span>

## 8.1 Simple polar intersections

The numerical count below is the classical top polar degree of a smooth hypersurface [19, Corollary 3.7]. We give the transversality argument to retain the individual simple points needed in the limit. General-transversality principles of this kind are developed in [11, Corollary 5]; the argument below works directly over C with the incidence of polar directions.

<span id="page-25-3"></span><span id="page-25-2"></span>**Lemma 8.1.** *Let  $r, d \geq 2$ , and let  $G \in \mathbb{C}[x_1, \dots, x_d]$  be homogeneous of degree  $r$ . Suppose that  $Y = V(G) \subset \mathbb{P}^{d-1}$  is a smooth hypersurface. There are constant directions  $w_1, \dots, w_{d-2} \in \mathbb{C}^d$  for which*

$$G = 0, \quad \partial_{w_i} G = 0 \quad (1 \leq i \leq d-2) \quad (8.1)$$
*has exactly  $\mu = r(r-1)^{d-2}$  distinct simple projective solutions. There is a linear form  $L_0$  nonzero at every one of these points.*

*Proof.* The sections  $\partial_w G$  of  $\mathcal{O}_Y(r-1)$  have no common zero on  $Y$ : otherwise all partial derivatives of  $G$  would vanish at a point of the smooth hypersurface. We spell out why general choices give simple points. If  $d = 2$ , the smooth degree- $r$  hypersurface in  $\mathbb{P}^1$  already consists of  $r$  distinct points, and there are no polar equations. Assume  $d \geq 3$ .

Put  $\mathcal{P} = (\mathbb{C}^d)^{d-2}$  and consider

$$\mathcal{I} = \{(x, w_1, \dots, w_{d-2}) \in Y \times \mathcal{P} : \partial_{w_i} G(x) = 0 \text{ for every } i\}.$$

<!-- page 27 -->

For each  $x$ , the equation in each separate  $w_i$  block is a nonzero linear equation. Thus  $\mathcal{I}$  is the total space of a vector bundle of rank  $(d-1)(d-2)$  over  $Y$ . In particular it is smooth, and  $\dim \mathcal{I} = d(d-2) = \dim \mathcal{P}$ . The incidence is closed in  $Y \times \mathcal{P}$ , so its projection to  $\mathcal{P}$  is proper because  $Y$  is projective. It is surjective:  $G$  and any  $d-2$  chosen polars are  $d-1$  positive-degree homogeneous equations in  $d$  variables, so the projective dimension theorem gives a common projective zero.

Characteristic-zero generic smoothness makes the generic fiber of each dominating component smooth. Remove the proper images of the non-dominating components and of the locus where the projection is not smooth. Properness makes these images closed, and generic smoothness ensures that they omit the generic point of  $\mathcal{P}$ . The resulting nonempty open subset has smooth zero-dimensional fibers. Each such fiber is a finite set of reduced points. At each point the differentials of the polar sections on  $Y$  are independent. Since  $dG \neq 0$  in local projective coordinates, the full system (8.1) is simple there.

This is a proper intersection of hypersurfaces of degrees  $r, r-1, \dots, r-1$  in  $\mathbb{P}^{d-1}$ . Projective Bézout therefore gives exactly  $r(r-1)^{d-2}$  points, each of multiplicity one. Finally, the linear forms vanishing at at least one of these finitely many points form a finite union of proper hyperplanes in  $(\mathbb{C}^d)^*$ . Choose  $L_0$  outside that union.  $\square$ 

<span id="page-26-0"></span>

## 8.2 A count that permits excess components

The kernel equations below need not meet properly everywhere, so we count only their selected simple zeros. The coefficient in the next lemma is the multihomogeneous Bézout number. Its standard specialization bound controls nonsingular isolated zeros even when other components are present [27, Sections 3–3.2]. We give a direct proof of the bilinear case needed here.

<span id="page-26-2"></span>**Lemma 8.2.** *Let  $Y = \prod_{j=1}^s \mathbb{P}^{a_j}$ , where  $a_j \geq 0$  and  $M = \sum_j a_j \geq 1$ . For each  $1 \leq \ell \leq M$ , let  $F_\ell$  be a multihomogeneous polynomial of degree one in two distinct coordinate groups, indexed by  $u_\ell, v_\ell$ , and degree zero in the other groups. Any finite collection of distinct simple common zeros of these equations has size at most*

<span id="page-26-1"></span>
$$[H_1^{a_1} \cdots H_s^{a_s}] \prod_{\ell=1}^M (H_{u_\ell} + H_{v_\ell}). \quad (8.2)$$

*Other zeros and components of any dimension are allowed.*

*Proof.* First construct a system with the displayed number of zeros, all simple. Give each occurrence of a coordinate group in an equation a different label. On  $\mathbb{P}^{a_j}$  choose the labeled linear forms so that every subfamily of at most  $a_j + 1$  coefficient vectors is independent. In coordinates  $[z_0 : \cdots : z_{a_j}]$ , forms

$$z_0 + tz_1 + \cdots + t^{a_j}z_{a_j}$$

with distinct values of  $t$  have this property by the Vandermonde determinant. When  $a_j = 0$ , use the nowhere-zero form  $z_0$  on  $\mathbb{P}^0$ . Replace equation  $\ell$  by  $Q_\ell = L_\ell R_\ell$ , using its two labeled forms on factors  $u_\ell$  and  $v_\ell$ .

At a common zero of all  $Q_\ell$ , let  $b_j$  count the labeled forms vanishing in factor  $j$ . General position implies  $b_j \leq a_j$ . Each of the  $M$  equations requires at least one vanishing form, and no label occurs in two equations. Hence

$$M \leq \sum_j b_j \leq \sum_j a_j = M.$$

Exactly one labeled factor vanishes in each equation, and exactly  $a_j$  forms vanish in factor  $j$ . Conversely, choosing one factor of each equation, with exactly  $a_j$  choices assigned to factor  $j$ ,

<!-- page 28 -->

determines one point of  $Y$ : the selected  $a_j$  hyperplanes in that factor meet in one point. No additional labeled form vanishes there, because  $a_j + 1$  such hyperplanes have empty intersection. Different choices therefore give different points. Expanding the product in (8.2) counts exactly these choices; denote that coefficient by  $B$ .

Every comparison zero is simple. In equation  $\ell$ , one factor is zero and the other is nonzero, so its differential is a nonzero multiple of the selected linear form's differential. In each projective factor the selected hyperplanes have independent differentials. The full Jacobian is therefore invertible. This construction also covers  $B = 0$ , when the comparison system has no common zero.

It remains to compare an arbitrary system with this one. Interpolate by

$$F_{\ell,t} = (1 - t)Q_\ell + tF_\ell \quad (t \in \mathbb{C}).$$

The common-zero incidence is closed in  $Y \times \mathbb{C}$ . On it, rank deficiency of the differential in the  $Y$  directions is a closed algebraic condition. Indeed, it is given by maximal Jacobian minors in each projective chart. Coordinate changes act invertibly on the differential, and changing a trivialization multiplies an equation by a unit. At a common zero the derivative of that unit contributes zero, so the rank condition is independent of the chart.

Since  $Y$  is projective, the parameter values having a rank-deficient common zero form a Zariski-closed subset  $\mathcal{B} \subset \mathbb{C}$ . The comparison system shows that  $0 \notin \mathcal{B}$ , so  $\mathcal{B}$  is finite. For  $t \notin \mathcal{B}$ , all zeros are isolated by the implicit function theorem. Their set is closed in the compact space  $Y$ , hence finite. The number of zeros is locally constant on  $\mathbb{C} \setminus \mathcal{B}$ : the implicit function theorem preserves each zero in a disjoint neighborhood, and compactness prevents additional zeros from appearing outside those neighborhoods as the parameter varies. The same argument covers an empty fiber. Because the complement of a finite subset of  $\mathbb{C}$  is connected, this number is always the number at  $t = 0$ , namely  $B$ .

Finally, choose any finite set of simple zeros at  $t = 1$ . They persist in disjoint neighborhoods for parameters sufficiently close to 1. Such parameters can be chosen outside  $\mathcal{B}$ , where the total count is  $B$ . The selected set has at most  $B$  members. This conclusion does not assign multiplicities to, or impose conditions on, any excess components at  $t = 1$ .  $\square$ 

<span id="page-27-0"></span>

### 8.3 Ambient polars of affine determinant limits

We next apply the product count to an arbitrary affine determinant approximation. The directions in the statement remain ambient directions; this permits us to use a projective polar certificate on an affine chart.

<span id="page-27-4"></span>**Proposition 8.3.** *Let  $N, n, \mu \geq 1$  and  $h \geq 0$  be integers. Suppose that  $P \in \mathbb{C}[x_1, \dots, x_N]$  is a coefficientwise limit of determinants of  $n \times n$  matrices of affine-linear forms. Let  $\Psi : \mathbb{C}^{h+1} \rightarrow \mathbb{C}^N$  be an affine map and  $w_1, \dots, w_h \in \mathbb{C}^N$  constant directions. If*

<span id="page-27-2"></span><span id="page-27-1"></span>
$$P(\Psi(\xi)) = 0, \quad (\partial_{w_i} P)(\Psi(\xi)) = 0 \quad (1 \leq i \leq h) \quad (8.3)$$

*has at least  $\mu$  distinct simple zeros, then*

$$\begin{aligned} \mu &\leq [H^{h+1}U^{n-1}V^{n-1}](H + U)^n(H + V)^{n-1}(U + V)^h \\ &\leq 2^h \binom{2n - 1}{h + 1}, \end{aligned} \quad (8.4)$$

<span id="page-27-3"></span>
$$n \geq \frac{h + 1}{4e} \mu^{1/(h+1)}. \quad (8.5)$$

*The binomial coefficient is zero if  $h + 1 > 2n - 1$ .*

<!-- page 29 -->

*Proof. Choose one sufficiently close determinant.* Fix  $\mu$  distinct simple zeros of (8.3). All output polynomials lie in the finite-dimensional coefficient space of degree at most  $n$ . With  $\Psi$  and the  $w_i$  fixed, the map

$$(Q, \xi) \mapsto (Q(\Psi(\xi)), (\partial_{w_1} Q)(\Psi(\xi)), \dots, (\partial_{w_h} Q)(\Psi(\xi)))$$

is polynomial in the coefficients of  $Q$  and the coordinates of  $\xi$ . At every selected zero for  $P$ , its  $\xi$ -Jacobian is invertible. The complex implicit function theorem preserves that simple zero for all sufficiently close coefficient vectors. Take disjoint neighborhoods of the  $\mu$  zeros and intersect their finitely many coefficient neighborhoods. There is an actual determinant in the resulting neighborhood,

$$Q(x) = \det A(x), \quad A(x) = A_0 + \sum_{j=1}^N x_j A_j, \quad A_j \in \text{Mat}_n(\mathbb{C}), \quad (8.6)$$

for which the same polar system has  $\mu$  distinct simple zeros. This choice constrains only the coefficients of  $Q$ . The matrix entries may be arbitrary complex numbers, however large; no bound on an approximation order or on coefficients of a parametrized family is used.

*Choose a common chart for the right kernels.* At each selected zero, the first row of the polar Jacobian is nonzero, so  $d(Q \circ \Psi) \neq 0$ . If  $A(\Psi(\xi))$  had rank at most  $n - 2$ , its adjugate would vanish and the determinant derivative in every direction would be zero. Since its determinant is zero, its rank is exactly  $n - 1$ . It has unique right and left projective kernel lines.

Choose a linear functional nonzero on every one of the finitely many right kernel lines. Such functionals are the complement of a finite union of proper hyperplanes. A fixed change of basis in the matrix domain makes this functional the first coordinate. Equivalently, replace A by AS for a suitable invertible constant matrix S. This multiplies Q and all its polars by the same nonzero constant and preserves simplicity. Continue to write A, Q for the resulting matrix and polynomial. Every selected right kernel now has a representative with first coordinate one. Put

$$B_i = \partial_{w_i} A = \sum_{j=1}^N (w_i)_j A_j.$$

These are constant matrices, and  $\partial_{w_i} Q = \text{tr}(\text{adj}(A)B_i)$ .

*Lift to a square system of bilinear equations.* Let  $A^{\text{hom}}(\xi_0, \xi)$  be the entrywise homogenization of the affine matrix  $A \circ \Psi$ , so  $A^{\text{hom}}(1, \xi) = A(\Psi(\xi))$ . On

$$\mathbb{P}^{h+1}_{[\xi_0:\xi]} \times \mathbb{P}^{n-1}_p \times \mathbb{P}^{n-1}_b$$

use the equations

<span id="page-28-0"></span>
$$A^{\text{hom}} p = 0, \quad (b^{\top} A^{\text{hom}})_j = 0 \quad (2 \leq j \leq n), \quad b^{\top} B_i p = 0 \quad (1 \leq i \leq h). \quad (8.7)$$

There are  $n + (n - 1) + h = h + 2n - 1$  equations, equal to the product dimension. In the chart  $p_1 \neq 0$ , the omitted first left-kernel equation follows from the others, since

$$0 = b^{\top}(A^{\text{hom}}p) = p_1(b^{\top}A^{\text{hom}})_1 + \sum_{j=2}^n p_j(b^{\top}A^{\text{hom}})_j.$$

At a selected point, rank  $n - 1$  implies  $\text{adj}(A) = \rho pb^T$  for normalized kernel representatives and some  $\rho \neq 0$ : every column of the adjugate is in the right kernel, every row is in the left kernel, and

<!-- page 30 -->

some cofactor is nonzero. Consequently  $\partial_{w_i} Q = \rho b^\top B_i p$  there. Each selected affine zero therefore has a unique lift satisfying (8.7).

The lift is not yet known to be simple. We prove this locally before applying Lemma 8.2; other components of the kernel system will impose no further requirement.

*Eliminate the kernel coordinates.* Fix one selected lift and normalize  $p_1 = 1$ . Choose a nonzero coordinate of its left kernel vector, move that row to the first position, and normalize the corresponding left coordinate to one. These are local coordinate choices, which can differ between selected points. The cofactor obtained by deleting this first row and first column is nonzero, because it is the corresponding entry of  $\rho bb^T$ . In these row orders write the ambient matrix near  $\Psi(\xi)$  as

$$A(x) = \begin{pmatrix} a(x) & \beta(x) \\ \gamma(x) & E(x) \end{pmatrix}, \quad p = \begin{pmatrix} 1 \\ u \end{pmatrix}, \quad b = \begin{pmatrix} 1 \\ v \end{pmatrix},$$

where  $E$  has size  $(n-1) \times (n-1)$ . The chosen cofactor makes  $E$  invertible at the selected point, so restrict to an ambient neighborhood on which it is invertible. When  $n = 1$ ,  $E$  is the empty matrix with determinant one, and the auxiliary vectors  $u, v$  are empty.

The same row permutation is applied to every  $B_i$ . The last  $n - 1$  right equations and all retained left equations give

$$\gamma + Eu = 0, \quad \beta + v^\top E = 0.$$
Their auxiliary Jacobian has invertible diagonal blocks  $E, E^T$ , so they eliminate the kernel coordinates holomorphically as

$$u = -E^{-1}\gamma, \quad v^T = -\beta E^{-1}. \quad (8.8)$$

The remaining right equation, evaluated on the slice, is

<span id="page-29-1"></span><span id="page-29-0"></span>
$$s(\xi) = S(\Psi(\xi)) = 0, \quad S(x) = a(x) - \beta(x)E(x)^{-1}\gamma(x).$$

The Schur determinant identity gives

$$Q(x) = \sigma \det(E(x))S(x), \quad (8.9)$$
where  $\sigma \in \{1, -1\}$  is the sign of the row permutation. It follows by subtracting  $\beta E^{-1}$  times the lower block rows from the first row. Here  $S$  is defined on an ambient neighborhood where  $E$  is invertible, so it can be differentiated in each ambient direction  $w_i$ .

After substituting (8.8), let  $g_i(\xi)$  denote the bilinear equation  $b^\top B_i p$ . For any constant ambient direction  $w$ , differentiation of  $S$  gives

$$\begin{aligned}\partial_w S &= \partial_w a - (\partial_w \beta) E^{-1} \gamma + \beta E^{-1} (\partial_w E) E^{-1} \gamma - \beta E^{-1} (\partial_w \gamma) \\ &= (1, -\beta E^{-1}) (\partial_w A) \begin{pmatrix} 1 \\ -E^{-1} \gamma \end{pmatrix}.\end{aligned}$$

Thus  $g_i = (\partial_{w_i} S) \circ \Psi$ . In particular this computation does not identify an ambient derivative with a derivative along the slice. If  $f = Q \circ \Psi$  and  $q_i = (\partial_{w_i} Q) \circ \Psi$ , differentiating (8.9) in the ambient space yields

$$\begin{aligned} f &= c s, \quad q_i = c g_i + c_i s, \\ c &= \sigma(\det E) \circ \Psi \neq 0, \quad c_i = \sigma(\partial_{w_i} \det E) \circ \Psi. \end{aligned} \quad (8.10)$$

The original equation vector  $(f, q_1, \dots, q_h)$  and the reduced vector  $(s, g_1, \dots, g_h)$  therefore differ by a triangular holomorphic matrix with diagonal entries  $c$ . At a common zero their Jacobians differ

<!-- page 31 -->

by the value of that invertible matrix. The original zero was simple, so the reduced Jacobian is invertible.

Finally, a tangent vector annihilated by the full kernel-system Jacobian first satisfies the differentials of the eliminated equations. Their invertible auxiliary block determines its  $(u, v)$  component from its  $\xi$  component. The remaining equations and the invertible reduced Jacobian force that  $\xi$  component to be zero, and hence the auxiliary component is zero as well. The full square Jacobian is invertible. All  $\mu$  selected lifts are thus distinct simple zeros of (8.7).

*Count the selected lifts.* The three groups of equations in (8.7) have multidegrees and multiplicities

| equations                               | multidegree | number  |
|-----------------------------------------|-------------|---------|
| $A^{\text{hom}}p$                       | $(1, 1, 0)$ | $n$     |
| $(b^{\top} A^{\text{hom}})_j, j \geq 2$ | $(1, 0, 1)$ | $n - 1$ |
| $b^{\top} B_i p$                        | $(0, 1, 1)$ | $h$ .   |

Lemma 8.2 gives the first inequality in (8.4), regardless of other zeros or components. The product has nonnegative coefficients. Setting  $U = V = 1$  sums the coefficients with the same  $H$ -exponent, and hence bounds the particular coefficient by

$$[H^{h+1}] 2^h (H+1)^{2n-1} = 2^h \binom{2n-1}{h+1}.$$

Since  $\mu > 0$ , we must have  $h+1 \leq 2n-1$ . For integers  $1 \leq b \leq a$ ,

$$\binom{a}{b} \leq \frac{a^b}{b!} \leq \left(\frac{ea}{b}\right)^b;$$

the last bound follows from  $\log(b!) \geq \int_1^b \log t \, dt \geq b \log b - b$ . Taking  $(h+1)$ st roots gives

$$\mu^{1/(h+1)} \leq 2^{h/(h+1)} \frac{e(2n-1)}{h+1} \leq \frac{4en}{h+1},$$

which is (8.5). No comparison between  $n$  and the number  $N$  of ambient variables, or between  $n$  and  $h+2$ , was assumed.  $\square$ 

<span id="page-30-0"></span>

## 8.4 The smooth-hypersurface lower bound

We have proved that a fixed finite set of simple polar intersections persists under arbitrary affine determinant approximation, and that its kernel lifts satisfy the multidegree bound. We now use the certificate provided by the smooth hypersurface.

*Proof of Theorem 2.3.* Let  $n$  be any size for which  $G$  is a coefficientwise limit of affine  $n \times n$  determinants. Choose the directions and  $L_0$  from Lemma 8.1. The affine hyperplane  $L_0 = 1$  identifies with the projective chart  $L_0 \neq 0$  and contains representatives of all  $\mu = r(r-1)^{d-2}$  selected points. Parametrize it by an affine isomorphism

$$\Psi : \mathbb{C}^{d-1} \longrightarrow \{x \in \mathbb{C}^d : L_0(x) = 1\}.$$

Restricting the homogeneous equations to this hyperplane is precisely their dehomogenization in that projective chart. Thus the equations

$$G \circ \Psi = 0, \quad (\partial_{w_i} G) \circ \Psi = 0 \quad (1 \leq i \leq d-2)$$

<!-- page 32 -->

have  $\mu$  distinct simple affine solutions. The directions remain constant vectors in  $\mathbb{C}^d$ ; they need not be tangent to  $L_0 = 1$ . Apply Proposition 8.3 with  $N = d$ ,  $h = d - 2$ , and  $P = G$ . It gives

$$n \geq \frac{d-1}{4e} (r(r-1)^{d-2})^{1/(d-1)} \geq \frac{(r-1)(d-1)}{4e},$$

where the last inequality uses  $r \geq r - 1 > 0$ . This holds for every admissible size  $n$ , so taking the minimum proves the theorem.  $\square$ 

<span id="page-31-0"></span>

## 9 The permanent lower bound and its consequences

Proposition 7.3 supplies a smooth form with an exact affine permanent projection. Combining it with Theorem 2.3 proves the main lower bound.

*Proof of Theorem 1.1.* Let  $m \geq 1408$  be an integer and put  $k = \lfloor m/11 \rfloor$ . Then  $k \geq 128$ . With  $q = \lfloor (k-1)/3 \rfloor$ , we have  $q \geq 0$  and

$$m \geq 11k \geq 11k - 2q.$$

Proposition 7.3 supplies a nonzero homogeneous form  $G$  of degree  $r$  in  $d$  variables, with smooth projective zero set, and a fixed affine map  $\Phi_m$  such that  $G = \text{per}_m \circ \Phi_m$ . Lemma 2.1 and Theorem 2.3 give

$$\overline{\text{dc}}(\text{per}_m) \geq \overline{\text{dc}}(G) \geq \frac{(r-1)(d-1)}{4e} \geq \frac{k^3}{3200e},$$

using the two scale bounds in Proposition 7.3. The affine substitution is fixed before any determinant approximation is chosen, so this step applies to the unrestricted coefficientwise border model.

Finally,

$$k \geq \frac{m}{11} - 1 \geq \frac{m}{12},$$

where the last inequality holds for  $m \geq 132$ . Therefore

$$\overline{\text{dc}}(\text{per}_m) \geq \frac{m^3}{5\,529\,600e},$$

which proves the stated choices of  $c$  and  $m_0$ .  $\square$ 

<span id="page-31-1"></span>

### 9.1 Determinantal complexity and branching programs

The border lower bound gives the same estimate for exact determinant representations. A direct determinant construction also transfers it to algebraic branching programs and their fixed-budget limits.

**Corollary 9.1** (Exact determinantal complexity). *For every integer  $m \geq 1408$ ,*

$$\text{dc}(\text{per}_m) \geq \frac{m^3}{5\,529\,600e}.$$

*Proof.* An exact determinant representation is also a constant sequence of approximating determinants. Hence  $\overline{\text{dc}}(f) \leq \text{dc}(f)$  for every  $f$ , and Theorem 1.1 applies.  $\square$ 

<!-- page 33 -->

**Corollary 9.2** (Affine-linear algebraic branching programs). *Over  $\mathbb{C}$ , an algebraic branching program is a finite directed acyclic graph with distinct designated source  $s$  and sink  $t$ , whose edges carry affine-linear forms; its output is the sum of the commutative products of labels along all directed  $s$ -to- $t$  paths. Such a program computing  $\text{per}_m$  requires  $\Omega(m^3)$  vertices and  $\Omega(m^3)$  edges, even after trimming to the vertices and edges on source-to-sink paths. The same bounds hold if  $\text{per}_m$  is a coefficientwise (equivalently, Zariski) limit of outputs with a fixed vertex budget, respectively a fixed edge budget, along the approximation.*

*Proof.* Let a program with  $N$  vertices have output  $f$ . Sum parallel-edge labels and topologically order the vertices. With adjacency convention  $A_{v,u} = \text{label}(u \rightarrow v)$ , the matrix  $A$  is strictly triangular,  $\det(I - A) = 1$ , and  $(I - A)^{-1} = I + A + \cdots + A^{N-1}$ . The path-sum formula and the block determinant identity give

$$f = e_t^\top (I - A)^{-1} e_s = \det \begin{pmatrix} I - A & e_s \\ -e_t^\top & 0 \end{pmatrix}.$$

This is an affine-linear determinant of size  $N + 1$ . Padding with isolated vertices covers all programs with at most  $N$  vertices. Taking closures therefore gives  $\overline{\text{dc}}(f) \leq N + 1$  for every output in the fixed-budget border model, even when the graph varies. After summing parallel edges, there are finitely many graph types for a fixed vertex budget, and each output depends polynomially on the affine-label coefficients. Hence the output set is constructible, so its two closures agree by the argument in Section 2.

For a nonzero output, trim away all vertices and edges outside source-to-sink paths. The remaining underlying graph is connected, so  $N \leq E + 1$ , where  $E$  is its edge count. Thus  $\overline{\text{dc}}(f) \leq E + 2$ . For a fixed-edge-budget approximation to the nonzero permanent, discard any zero outputs and trim each remaining program separately; the same uniform determinantal bound passes to the limit. The finite graph-type argument also applies to this trimmed edge-budget model. Theorem 1.1 now yields both cubic lower bounds.  $\square$ 

<span id="page-32-0"></span>

## 9.2 Smooth initial forms

Theorem 2.3 also applies locally to a polynomial that need not be homogeneous. Its first nonzero homogeneous term can be obtained as a coefficientwise limit of translated and rescaled copies of that polynomial.

**Corollary 9.3** (Smooth initial form). *Let  $g \in \mathbb{C}[x_1, \dots, x_d]$ , where  $d \geq 2$ , and let  $a \in \mathbb{C}^d$ . Suppose that the lowest nonzero homogeneous term  $G_r(x)$  of  $g(a + x)$  has degree  $r \geq 2$  and defines a smooth hypersurface in  $\mathbb{P}^{d-1}$ . Then*

$$\overline{\text{dc}}(g) \geq \frac{(r - 1)(d - 1)}{4e}.$$

*The same lower bound holds for  $\text{dc}(g)$ .*

*Proof.* Fix a size  $n$  for which  $g$  belongs to the coefficientwise closure  $\mathcal{C}_n$  of affine determinants of size  $n$ . Then  $\deg g \leq n$ , and  $\mathcal{C}_n$  is closed in the space of polynomials of degree at most  $n$ . For every fixed  $t \in \mathbb{C} \setminus \{0\}$ , Lemma 2.1 gives

$$t^{-r} g(a + tx) \in \mathcal{C}_n.$$

Writing  $g(a + x) = \sum_{j=r}^{\deg g} G_j(x)$  as a sum of homogeneous terms, the polynomial on the left is  $\sum_{j=r}^{\deg g} t^{j-r} G_j(x)$ . It converges coefficientwise to  $G_r$  as  $t \rightarrow 0$ . Closedness therefore gives  $G_r \in \mathcal{C}_n$ . Theorem 2.3 now bounds this same size  $n$  below by  $(r - 1)(d - 1)/(4e)$ . Taking the least admissible  $n$  proves the border assertion, and  $\text{dc}(g) \geq \overline{\text{dc}}(g)$  proves the exact assertion.  $\square$ 

<!-- page 34 -->

<span id="page-33-15"></span><span id="page-33-14"></span><span id="page-33-13"></span><span id="page-33-12"></span><span id="page-33-11"></span><span id="page-33-10"></span><span id="page-33-9"></span><span id="page-33-8"></span><span id="page-33-7"></span><span id="page-33-6"></span><span id="page-33-5"></span><span id="page-33-4"></span><span id="page-33-3"></span><span id="page-33-2"></span><span id="page-33-1"></span><span id="page-33-0"></span>

## References

[1] M. R. Adams, J. Harnad, and J. Hurtubise. Darboux coordinates and Liouville-Arnold integration in loop algebras. Communications in Mathematical Physics, 155(2):385–413, 1993. Preprint: arXiv:hep-th/9210089v1; numbered locators in the text refer to this version. [2] Jarod Alper, Tristram Bogart, and Mauricio Velasco. A lower bound for the determinantal complexity of a hypersurface. Foundations of Computational Mathematics, 17(3):829–836, 2017. [3] Vladimir Baranovsky. On punctual Quot schemes for algebraic surfaces. arXiv:alggeom/9703038v3, 1998. Version of 18 July 1998; first submitted 28 March 1997. [4] Jin-yi Cai. A note on the determinant and permanent problem. Information and Computation, 84(1):119–127, 1990. [5] Jin-Yi Cai, Xi Chen, and Dong Li. Quadratic lower bound for permanent vs. determinant in any characteristic. Computational Complexity, 19(1):37–56, 2010. [6] Karl Christ, Xiang He, and Ilya Tyomkin. On the Severi problem in arbitrary characteristic. Publications Mathématiques de l’IHÉS, 137:1–45, 2023. [7] Holger Dell, Thore Husfeldt, Dániel Marx, Nina Taslaman, and Martin Wahlén. Exponential time complexity of the permanent and the Tutte polynomial. ACM Transactions on Algorithms, 10(4):21:1–21:32, 2014. Preprint: arXiv:1206.1775v1; numbered locators in the text refer to this version. [8] Barbara Fantechi, Lothar Göttsche, and Duco van Straten. Euler number of the compactified Jacobian and multiplicity of rational curves. Journal of Algebraic Geometry, 8(1):115–133, 1999. [9] Maciej Gałązka. Vector bundles give equations of cactus varieties. Linear Algebra and its Applications, 521:254–262, 2017. Preprint: arXiv:1605.08005v1; numbered locators in the text refer to this version. [10] Bruno Grenet. An upper bound for the permanent versus determinant problem. Author preprint, 2012. 25 May 2012. [11] Steven L. Kleiman. The transversality of a general translate. Compositio Mathematica, 28(3):287–297, 1974. [12] Mrinal Kumar and Ben Lee Volk. A quadratic lower bound on determinantal complexity. arXiv:2609.34462v1, 2026. 28 September 2026. [13] Joseph M. Landsberg, Laurent Manivel, and Nicolas Ressayre. Hypersurfaces with degenerate duals and the Geometric Complexity Theory Program. Commentarii Mathematici Helvetici, 88(2):469–484, 2013. [14] Joseph M. Landsberg and Nicolas Ressayre. Permanent v. determinant: An exponential lower bound assuming symmetry and a potential path towards Valiant’s conjecture. Differential Geometry and its Applications, 55:146–166, 2017. [15] Roy Meshulam. On two extremal matrix problems. Linear Algebra and its Applications, 114/115:261–271, 1989.

<!-- page 35 -->

- [16] Thierry Mignon and Nicolas Ressayre. A quadratic bound for the determinant and permanent problem. *International Mathematics Research Notices*, 2004(79):4241–4253, 2004.
- [17] Ketan D. Mulmuley and Milind Sohoni. Geometric complexity theory I: An approach to the P vs. NP and related problems. *SIAM Journal on Computing*, 31(2):496–526, 2001.
- [18] Ketan D. Mulmuley and Milind Sohoni. Geometric complexity theory II: Towards explicit obstructions for embeddings among class varieties. *SIAM Journal on Computing*, 38(3):1175–1206, 2008.
- [19] Ragni Piene. Polar classes of singular varieties. *Annales scientifiques de l'École Normale Supérieure*, 11(2):247–276, 1978.
- [20] Alexander Premet. Nilpotent commuting varieties of reductive Lie algebras. *Inventiones Mathematicae*, 154(3):653–683, 2003. [Author manuscript](#), Corollary 4.1.
- [21] Karthik Sheshadri. A near-quadratic lower bound on the border determinantal complexity of  $\sum_i x_i^n$  via conormal specialization. [arXiv:2606.13628v1](#), 2026. 11 June 2026.
- [22] The Stacks Project Authors. The Stacks project. <https://stacks.math.columbia.edu>, 2026. Tags 032L, 00PD, 0D4I, and 054K; accessed 24 September 2026.
- [23] Ilya Tyomkin. On Zariski's theorem in positive characteristic. *Journal of the European Mathematical Society*, 15(5):1783–1803, 2013.
- [24] L. G. Valiant. Completeness classes in algebra. In *Proceedings of the Eleventh Annual ACM Symposium on Theory of Computing*, STOC '79, pages 249–261. Association for Computing Machinery, 1979.
- [25] L. G. Valiant. The complexity of computing the permanent. *Theoretical Computer Science*, 8(2):189–201, 1979.
- [26] Joachim von zur Gathen. Permanent and determinant. *Linear Algebra and its Applications*, 96:87–100, 1987.
- [27] Charles W. Wampler. Isotropic coordinates, circularity, and Bezout numbers: Planar kinematics from a new perspective. In *ASME 1996 Design Engineering Technical Conferences*, 1996. Paper 96-DETC/MECH-1210.

<!-- Converted from AN_UPPER_BOUND_OF_9_OVER_4_FOR_THE_MATRIX_MULTIPLICATION_EXPONENT.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## An Upper Bound of 9/4 for the Matrix Multiplication Exponent

## OpenAI

October 2, 2026

## Abstract

We prove that the exponent of matrix multiplication over the complex numbers is at most 9/4.

## 1 Introduction

The exponent  $\omega$  of matrix multiplication over  $\mathbb{C}$  is the infimum of the real numbers  $\tau$  such that, for every  $\varepsilon > 0$ , two  $n \times n$  matrices can be multiplied in  $O_\varepsilon(n^{\tau+\varepsilon})$  scalar arithmetic operations. The dimension  $n$  tends to infinity; the algorithm and its constants may depend on  $\varepsilon$ . We prove the following bound.

<span id="page-0-0"></span>**Theorem 1.1.** *For every  $\varepsilon > 0$ , two  $n \times n$  complex matrices can be multiplied using  $O_\varepsilon(n^{9/4+\varepsilon})$  arithmetic operations. In particular,  $\omega \leq 9/4$ .*

Strassen’s seven-product algorithm for two-by-two matrices showed that recursion can reduce the arithmetic exponent below three [13]. Bilinear algorithms can be represented by trilinear coefficient arrays, or tensors; linear substitutions and tensor products then express reductions and recursive composition. Approximate bilinear algorithms enlarge the available constructions, and Bini’s interpolation argument converts them into exact asymptotic algorithms [3]. Schönhage’s asymptotic sum inequality turns efficient simultaneous computations of independent matrix products into bounds on the exponent [11]. Strassen’s laser method extracts such independent products from tensor powers [14, 15]. His asymptotic spectrum describes asymptotic tensor comparisons through numerical invariants compatible with sums, products, and restrictions [16, 4].

Coppersmith and Winograd combined tensor powers with progression-free sets to extract independent products from an auxiliary form [5]. Higher-power analyses by Stothers [12] and Davie–Stothers [6], Vassilevska Williams [18], and Le Gall [10] developed this construction; Le Gall formulated its analysis through convex optimization. Alman and Vassilevska Williams refined the extraction of independent components [2]. Duan, Wu, and Zhou analyzed losses caused by combining components across recursion levels [7]. Further asymmetric analyses by Vassilevska Williams, Xu, Xu, and Zhou [19] and Alman et al. [1] improved the resulting bounds. Dupont et al. report  $\omega < 2.371177$  by optimizing this combination-loss framework [8].

The present proof combines explicit tensor degenerations with the spectral viewpoint. It derives inequalities for character values on polynomial multiplication, then uses their discrete growth to bound the values on matrix multiplication. Interpolation, counting words with prescribed frequencies, and balancing the tensor legs retain their roles from the earlier tensor-power methods. The central finite construction here separates blocks that already have independent variables on two of their

<!-- page 2 -->

three legs. Theorem 1.1 concerns the asymptotic arithmetic exponent; its proof does not specify a competitive finite matrix size.

Separation and polynomial multiplication. The three variable groups of a trilinear form are called legs. A basic difficulty in tensor constructions is that useful pieces can share variables. A full direct sum requires independent variables on all three tensor legs. Our principal construction starts with blocks that are independent on two legs and share the third. A finite Fourier projection supplies a tentative block label on the shared leg, and a degeneration whose total weight is the square of the label mismatch retains exactly the correct labels. The resulting independent blocks each carry an auxiliary dot product. The number of output blocks compensates for the cost of the Fourier copies at the exponential scale. Proposition 3.1 and Corollary 3.2 give this construction and its entropy consequence for arbitrary tensors with this block structure.

We apply the separation inequality to ordinary polynomial multiplication. A determinant filtration compares neighboring input degrees, while a three-sector decomposition compares one input length with roughly three times that length. The determinant filtration is preserved by every multiplication map, so one choice of bases and weights works simultaneously for all first-input slices.

**Route to the exponent.** We use Strassen’s spectral viewpoint [16, 4]: tensor characters are normalized numerical invariants that add on direct sums, multiply on tensor products, and are monotone under restriction. The detecting-character result, Lemma 2.2, makes it sufficient to bound these invariants on matrix multiplication for every character. Each character has value  $n^{3t}$  there for a positive parameter  $t$ . Multiplication of polynomials with coefficient vectors of lengths  $a, b$  has an output vector of length  $a + b - 1$ . We measure this tensor by a normalized geometric mean of its character values under all six permutations of the legs. The resulting profile  $P(a, b)$  is positive and symmetric in the input lengths. Polynomial interpolation gives  $P(a, b) \leq (a + b - 1)^{1/t}$ . The two constructions above show that its successive increments do not increase in either input length and that

$$P(a, 3h + a - 1) \geq 3P(a, h).$$

Together with  $P(1, b) = b$ , these properties force  $P(a, a) \geq a^{4/3}$ . Comparing the two growth rates yields  $t \leq 3/4$ , hence  $3t \leq 9/4$ .

Section 2 introduces the character framework and states the required existence result. Section 3 proves the separation inequality, and Section 4 derives the two polynomial inequalities. Section 5 proves the discrete growth estimate and completes the arithmetic argument. Appendix A gives a complete proof of the character-existence result used here.

<span id="page-1-0"></span>

## 2 Tensors and their characters

We first describe the numerical invariants to which the constructions will be applied. Throughout tensors are finite trilinear forms over  $\mathbb{C}$ . Their three variable groups are called the  $X$ -,  $Y$ -, and  $Z$ -legs. A *restriction* applies an independent linear substitution on each leg. We write  $A \geq B$  if  $B$  is a restriction of  $A$ .

The tensor product multiplies coefficient arrays and pairs the corresponding variable indices on each leg. Let  $S$  be the set of tensors modulo mutual restriction. Full direct sum and tensor product make  $S$  a commutative semiring, and restriction induces an order compatible with both operations. We write products either by juxtaposition or by  $\otimes$ . The zero tensor is 0, the scalar tensor  $xyz$  is 1, and the integer  $m \geq 0$  denotes the direct sum of  $m$  copies of 1. Thus  $mA = A^{\oplus m}$ . In a full direct sum, the summands have disjoint variables on all three legs.

<!-- page 3 -->

The tensor rank  $R(A)$  is the least integer  $m$  with  $m \geq A$ . It is finite by expansion in bases. Every nonzero tensor restricts to 1, by evaluating its three arguments on suitable lines, so

$$R(A) \geq A \geq 1 \quad (A \neq 0). \quad (2.1)$$

Rank is monotone, subadditive, and submultiplicative. We do not assume its additivity. A leg flattening is the matrix obtained by placing that leg against the pair of other legs. Its matrix rank is restriction-monotone, additive on full direct sums, and multiplicative on tensor products.

The trilinear form encoding n × n matrix multiplication and its exact-rank exponent are

<span id="page-2-1"></span>
$$T_n = \sum_{i,k=1}^n x_{ij}y_{jk}z_{ki}, \quad \nu = \inf_{n \geq 2} \log_n R(T_n). \quad (2.2)$$

Reindexing identifies  $T_n T_m$  with  $T_{nm}$ . Flattening and the displayed expansion give  $n^2 \leq R(T_n) \leq n^3$ , so  $2 \leq \nu \leq 3$  and  $R(T_n) \geq n^\nu$ . At the end of the proof we convert the bound on  $\nu$  into the asserted arithmetic bound.

**Definition 2.1.** A *tensor character* is an additive, multiplicative, restriction-monotone map  $\lambda : S \rightarrow \mathbb{R}_{\geq 0}$  with  $\lambda(1) = 1$ .

The three flattening ranks are examples. Characters are the spectral points of the tensor semiring [16, 4]. They satisfy  $\lambda(m) = m$  and  $1 \leq \lambda(A) \leq \text{R}(A)$  for  $A \neq 0$ . The following special case of spectral separation is the only existence statement needed. Its proof in Appendix A uses finite dimensional separation, compactness, and a fixed-point theorem.

<span id="page-2-0"></span>**Lemma 2.2** (Detecting characters). *Let  $d \geq 2$  and  $k \geq 0$  be integers with  $k < d^\nu$ , where  $\nu$  is defined by (2.2). There is a tensor character  $\lambda$  with  $\lambda(T_d) \geq k$ .*

## 2.1 Dot-product exponents

For  $m \geq 1$ , define the oriented dot products by

$$B_X(m) = x \sum_{i=1}^m y_i z_i,$$

and  $B_Y(m), B_Z(m)$  obtained by cyclically permuting the legs. For any character there are numbers  $p_X, p_Y, p_Z \in [0, 1]$  such that

<span id="page-2-2"></span>
$$\lambda(B_X(m)) = m^{p_X}, \quad \lambda(B_Y(m)) = m^{p_Y}, \quad \lambda(B_Z(m)) = m^{p_Z}. \quad (2.3)$$

Indeed,  $f(m) = \lambda(B_X(m))$  is positive and nondecreasing, satisfies  $f(mn) = f(m)f(n)$ , and lies between 1 and  $m$ . Put  $p_X = \log_2 f(2)$ . For  $r \geq 1$ , let  $\ell = \lceil r \log_2 m \rceil$ . Comparison with  $2^\ell \leq m^r < 2^{\ell+1}$  gives  $f(2)^\ell \leq f(m)^r \leq f(2)^{\ell+1}$ . Taking logarithms and letting  $r \rightarrow \infty$  proves the first identity; the other two follow in the same way.

The product  $B_X(m)B_Y(m)B_Z(m)$  has variables  $x_{bc}, y_{ac}, z_{ab}$  and monomials  $x_{bc}y_{ac}z_{ab}$ , so it is isomorphic to  $T_m$ . Consequently

$$\lambda(T_m) = m^{p_X + p_Y + p_Z}. \quad (2.4)$$
Setting all off-diagonal variables of  $T_m$  to zero leaves  $m$  independent scalar products. Hence  $T_m \geq m$ , and  $p_X + p_Y + p_Z \geq 1$ . In particular, the parameter  $t = (p_X + p_Y + p_Z)/3$  used below is always positive.

<!-- page 4 -->

## 2.2 Degenerations and interpolation

We use only the following elementary form of degeneration. After fixed linear substitutions, give each variable an integer weight, multiply it by the corresponding power of a parameter  $\varepsilon$ , and retain the terms of minimum total weight. Write  $A \rightsquigarrow B$  if this procedure takes  $A$  to  $B$ , with the convention  $0 \rightsquigarrow 0$ . Individual weights may be negative. Shifting the minimum total weight to zero makes the resulting tensor a polynomial in  $\varepsilon$  with constant coefficient  $B$ .

<span id="page-3-3"></span>**Lemma 2.3** (Interpolation). *If  $A \rightsquigarrow B$ , then  $\lambda(A) \geq \lambda(B)$  for every tensor character  $\lambda$ .*

*Proof.* This is the interpolation passage from approximate to exact bilinear algorithms [3], applied to characters. Let  $F(\varepsilon) = B + \varepsilon F_1 + \cdots + \varepsilon^L F_L$  be the transformed tensor. For each nonzero  $\varepsilon$ , it is a restriction of  $A$ . The polynomial  $F(\varepsilon)^{\otimes j}$  has degree at most  $jL$  and constant coefficient  $B^{\otimes j}$ . Interpolation at  $jL + 1$  distinct nonzero points writes this coefficient as a linear combination of specializations. A linear combination of tensors on common spaces is a restriction of their full direct sum: identify the corresponding variables and absorb each scalar coefficient into one leg. Therefore

$$\lambda(B)^j \leq (jL + 1)\lambda(A)^j.$$

Taking  $j$ th roots and letting  $j \rightarrow \infty$  proves the result. The degeneration, and hence  $L$ , is fixed during this limit.  $\square$ 

<span id="page-3-1"></span>

## 3 Separating a shared tensor leg

Suppose blocks share their first leg, while each of the other two legs determines the same block label. The following construction makes the blocks fully independent. Its auxiliary factor is retained in the output and will supply the entropy gain.

<span id="page-3-0"></span>**Proposition 3.1** (Finite separation). *Let  $M \geq 1$  and*

$$A = \sum_{h=1}^M A_h, \quad A_h \in X \otimes Y_h \otimes Z_h,$$

*where the  $Y_h$  are disjoint coordinate spaces and so are the  $Z_h$ . There are no terms between unmatched second- and third-leg sectors. Then*

<span id="page-3-2"></span>
$$A^{\oplus 5M} \rightsquigarrow \bigoplus_{h=1}^M (A_h \otimes B_X(M)). \quad (3.1)$$

*Each  $A_h$  on the right has its own copy of  $X$ .*

*Proof.* Choose a common first-leg basis  $x_a$  and sector bases  $y_{h,b}, z_{h,c}$ , and write

$$A = \sum_{h,a,b,c} c_{h,a,b,c} x_a y_{h,b} z_{h,c}.$$

The internal index ranges may depend on  $h$ . Set  $L = 5M$ , and choose a primitive  $L$ th root of unity  $\zeta$ . Index the  $L$  source copies by  $r = 0, \dots, L - 1$ . Introduce target variables  $X_{a,g}, Y_{h,b,u}, Z_{h,c,v}$ ,

<!-- page 5 -->

where  $g, u, v \in \{1, \dots, M\}$ . The index  $g$  is a tentative sector label;  $u, v$  will supply the retained dot product. Make the substitutions

$$\begin{aligned} x_a^{(r)} &\mapsto \sum_{g=1}^M \zeta^{2rg} X_{a,g}, \\ y_{h,b}^{(r)} &\mapsto \sum_{u=1}^M \zeta^{r(u-h)} Y_{h,b,u}, \\ z_{h,c}^{(r)} &\mapsto \frac{1}{L} \sum_{v=1}^M \zeta^{r(-v-h)} Z_{h,c,v}. \end{aligned}$$

All copies map into the same target spaces. Summing over  $r$  multiplies each target coefficient by

$$\frac{1}{L} \sum_{r=0}^{L-1} \zeta^{r[u-v+2(g-h)]}.$$

This is the indicator of equality modulo  $L$ . Since  $|u - v + 2(g - h)| \leq 3(M - 1) < L$ , precisely the terms satisfying

<span id="page-4-1"></span>
$$u - v + 2(g - h) = 0 \tag{3.2}$$

survive. The phase on each leg uses only indices already present on that leg.

To force the tentative label  $g$  to equal  $h$ , give the target variables the weights

$$w(X_{a,g}) = g^2, \quad w(Y_{h,b,u}) = hu - h^2, \quad w(Z_{h,c,v}) = -hv.$$

On every surviving term, (3.2) gives

$$g^2 + hu - h^2 - hv = (g - h)^2 \geq 0.$$

The weight-zero tensor is therefore

$$D = \sum_{h,a,b,c,u} c_{h,a,b,c} X_{a,h} Y_{h,b,u} Z_{h,c,u}.$$

All three variable groups distinguish  $h$ . For each fixed  $h$ , the remaining equality of the  $u$  indices supplies exactly  $B_X(M)$ . Thus  $D$  is the full direct sum in (3.1). The transformed tensor has degree at most  $(M - 1)^2$ , even though some individual variable weights are negative.  $\square$ 

The source in (3.1) uses  $5M$  copies in total. The output has  $M$  full direct-sum blocks, each with an  $M$ -dimensional dot product. These are two different multiplicities: the dot-product index does not label additional full direct-sum blocks.

<span id="page-4-0"></span>**Corollary 3.2** (Shared-leg entropy inequality). *Let  $T = \sum_{i=1}^s T_i$  be a sum of nonzero tensors with a common first space and matched, pairwise disjoint sectors on the other two legs, as in Proposition 3.1. For every tensor character  $\lambda$  and every probability vector  $q = (q_1, \dots, q_s)$ ,*

<span id="page-4-2"></span>
$$\lambda(T) \geq e^{p X H(q)} \prod_{i=1}^s \lambda(T_i)^{q_i}, \quad H(q) = - \sum_{i=1}^s q_i \log q_i. \tag{3.3}$$

*Here logarithms are natural and  $0 \log 0 = 0$ .*

<!-- page 6 -->

*Proof.* We use the fixed-frequency counting familiar from tensor-power arguments; see, for example, [10, Appendix A of the full version]. Proposition 3.1 turns the number of words of a given frequency into the entropy factor in (3.3). First take  $q$  rational and let  $N$  run through multiples of a common denominator. On the second and third legs of  $T^{\otimes N}$ , retain only words with  $Nq_i$  occurrences of sector  $i$ . Every supported term has the same sector word on these two legs. The retained tensor  $A$  therefore has

$$M = \frac{N!}{\prod_i (Nq_i)!}$$

matched sectors, with the first leg still shared. Each sector is a product of the prescribed  $T_i$ , up to reordering factors, and hence has character value  $C_N = \prod_i \lambda(T_i)^{Nq_i}$ . Proposition 3.1 and Lemma 2.3 give

$$5M\lambda(T)^N \geq 5M\lambda(A) \geq M^{1+p_X} C_N.$$

Cancel  $M$  and take  $N$ th roots. Stirling's formula gives  $N^{-1} \log M \rightarrow H(q)$ , proving (3.3) for rational  $q$ . For each fixed  $N$ , degeneration monotonicity was established first; no uniform bound on its degree as  $N$  grows is required. Finally,  $\lambda(T_i) \geq 1$ , so the right side of (3.3) is continuous on the probability simplex. Rational approximation proves the result for all  $q$ .  $\square$ 

<span id="page-5-0"></span>

## 4 Two inequalities for polynomial multiplication

We now apply the shared-leg inequality to a family with a simple rank bound. For positive integers  $a, b$ , let

$$C(a, b) = \sum_{i=0}^{a-1} \sum_{j=0}^{b-1} x_i y_j z_{i+j}. \quad (4.1)$$

This is multiplication of homogeneous binary forms of degrees  $a - 1$  and  $b - 1$ , paired with the dual of the output space. Evaluation at  $a + b - 1$  distinct points followed by interpolation gives  $R(C(a, b)) \leq a + b - 1$ . Its output flattening has rank  $a + b - 1$ , since every output monomial is a product of input monomials. Hence

<span id="page-5-1"></span>
$$R(C(a, b)) = a + b - 1. \quad (4.2)$$

Fix a character  $\lambda$ , put  $t = (p_X + p_Y + p_Z)/3 > 0$ , and let  $\lambda_\pi(A)$  denote its value after permuting the legs of  $A$  by  $\pi \in S_3$ . Each  $\lambda_\pi$  is again a character; denote its first-leg dot-product exponent by  $p_X^{(\pi)}$ . Each of the three original exponents occurs twice, so

<span id="page-5-2"></span>
$$\sum_{\pi \in S_3} p_X^{(\pi)} = 2(p_X + p_Y + p_Z) = 6t. \quad (4.3)$$

Products over permuted legs are a standard balancing device in tensor-power analysis [10, Appendix A.3 of the full version]. Here all six permutations make the profile insensitive to the leg exchanges used below. Define the *symmetrized profile*

<span id="page-5-3"></span>
$$P(a, b) = \left( \prod_{\pi \in S_3} \lambda_\pi(C(a, b)) \right)^{1/(6t)}. \quad (4.4)$$

Interchanging the input legs permutes the factors in this product. Also  $C(1, b) = B_X(b)$ . Together with (4.2) and (4.3), these observations give

<span id="page-5-4"></span>
$$P(a, b) = P(b, a) > 0, \quad P(1, b) = b, \quad P(a, b) \leq (a + b - 1)^{1/t}. \quad (4.5)$$

The next two lemmas give the additional constraints that force the diagonal values of  $P$  to grow.

<!-- page 7 -->

## 4.1 A determinant filtration

We obtain neighboring input lengths by tensoring with  $B_X(2)$ , which doubles the second-input and output spaces, and retaining the multiplication induced on suitable quotient and kernel spaces. The filtration must be preserved by multiplication by every first input, so that the resulting comparison is a degeneration of the whole tensor.

**Lemma 4.1** (Discrete concavity). *For  $a \geq 1$  and  $b \geq 2$ ,*

<span id="page-6-1"></span>
$$2P(a, b) \geq P(a, b + 1) + P(a, b - 1). \quad (4.6)$$

*By symmetry, the analogous inequality holds in the first argument.*

*Proof.* Let  $V_e$  be the degree- $e$  homogeneous forms in  $u, v$ , and set  $W_1 = \text{span}(s, w)$  for a second pair of variables. The tensor  $C(a, b) \otimes B_X(2)$  represents multiplication

$$V_{a-1} \times (V_{b-1} \otimes W_1) \longrightarrow V_{a+b-2} \otimes W_1.$$

Put  $D = uw - vs$ . For  $e \geq 1$ , diagonal substitution  $(s, w) = (u, v)$  gives the exact sequence

$$0 \longrightarrow DV_{e-1} \longrightarrow V_e \otimes W_1 \longrightarrow V_{e+1} \longrightarrow 0. \quad (4.7)$$

The last map is surjective on monomials. Its kernel contains  $DV_{e-1}$ ; multiplication by  $D$  is injective, and both the kernel and  $V_{e-1}$  have dimension  $e$ , proving exactness. This is the determinant exact sequence underlying the degree-one Clebsch–Gordan construction [9, Section 2.6 of the author version]. We next check the compatibility with all multiplication maps that is needed for the tensor degeneration.

Choose quotient lifts  $u^{e-i}v^is$  for  $0 \leq i \leq e$ , followed by  $v^ew$ , and append the kernel basis  $Du^{e-1-j}v^j$  for  $0 \leq j < e$ . Their diagonal images and their kernel factors are the standard monomial bases. Use these bases at degrees  $b - 1$  and  $a + b - 2$ . For every  $f \in V_{a-1}$ , multiplication commutes with diagonal substitution and sends  $Dg$  to  $D(fg)$ . Thus every slice has the form

<span id="page-6-0"></span>

|                 | input quotient | input kernel |
|-----------------|----------------|--------------|
| output quotient | $M_f^+$        | 0            |
| output kernel   | *              | $M_f^-$      |

in these fixed bases. Here  $M_f^+$  is multiplication  $V_b \rightarrow V_{a+b-1}$ , and  $M_f^-$  is multiplication  $V_{b-2} \rightarrow V_{a+b-3}$ . In particular, the two diagonal tensor blocks are exactly  $C(a, b + 1)$  and  $C(a, b - 1)$ .

Give weight zero to the first leg and to all quotient coordinates, weight  $-1$  to the second-leg kernel coordinates, and weight  $+1$  to the output-dual kernel coordinates. The only potentially negative block in (4.8) is zero. The block marked \* has weight  $+1$  and disappears. The weight-zero tensor therefore consists of  $C(a, b + 1)$  and  $C(a, b - 1)$ , with a common first leg and disjoint second and third legs. For example, when  $a = b = 2$ , the identity  $u(vw) = v^2s + vD$  shows that multiplication of a quotient lift can have both quotient and kernel components.

Applying degeneration monotonicity and Corollary 3.2 to these two blocks, for any probability pair  $q = (q_+, q_-)$  we obtain

$$2^{p_X^{(\pi)}} \lambda_\pi(C(a, b)) \geq e^{p_X^{(\pi)} H(q)} \lambda_\pi(C(a, b + 1))^{q_+} \lambda_\pi(C(a, b - 1))^{q_-}.$$

Use the same  $q$  for all six characters. By (4.3), multiplication and the power  $1/(6t)$  yield

$$2P(a, b) \geq e^{H(q)} P(a, b + 1)^{q_+} P(a, b - 1)^{q_-}.$$

For positive  $A, B$ , the maximum of  $e^{H(q)} A^{q_+} B^{q_-}$  is  $A + B$ , attained at  $q = (A, B)/(A + B)$ . For positive  $q_+, q_-$ , this follows from the weighted arithmetic-geometric mean inequality applied to  $A/q_+$  and  $B/q_-$ ; the boundary follows by continuity. Taking this common maximizing pair proves (4.6).  $\square$ 

<!-- page 8 -->

|         |       |       |       |       | $Z$ -index |                    |
|---------|-------|-------|-------|-------|------------|--------------------|
|         | 0     | 1     | 2     | 3     | 4          |                    |
| $y = 0$ | $x_0$ | $x_1$ |       |       |            | Shaded: weight 0   |
| $y = 1$ |       | $x_0$ | $x_1$ |       |            | Crossed: weight +1 |
| $y = 2$ |       |       | $x_0$ | $x_1$ |            | Blank: no term     |
| $y = 3$ |       |       |       | $x_0$ | $x_1$      |                    |

<span id="page-7-1"></span>

Figure 1: The degeneration of  $C(2, 4)$ , with  $a = 2, h = 1$ . A cell  $(y, z)$  contains  $x_i$  when  $z = y + i$ . The three shaded blocks survive, and the two crossed terms disappear. The blocks have disjoint  $Y$ - and  $Z$ -coordinates but share  $x_0, x_1$ . The middle block is  $C(2, 1)$  with its second and third legs exchanged and its first-leg basis reversed.

## 4.2 Three sectors

**Lemma 4.2** (Shifted tripling). *For all positive integers  $a, h$ ,*

<span id="page-7-2"></span>
$$P(a, 3h + a - 1) \geq 3P(a, h). \quad (4.9)$$

*Proof.* Put  $B = 3h + a - 1$ . A supported term of  $C(a, B)$  has indices  $0 \leq x < a$ ,  $0 \leq y < B$ , and  $z = x + y$ . Partition the  $Y$ -indices and  $Z$ -indices as follows:

|     | left             | middle                    | right                         |
|-----|------------------|---------------------------|-------------------------------|
| $Y$ | $[0, h - 1]$     | $[h, 2h + a - 2]$         | $[2h + a - 1, 3h + a - 2]$    |
| $Z$ | $[0, h + a - 2]$ | $[h + a - 1, 2h + a - 2]$ | $[2h + a - 1, 3h + 2a - 3]$ . |

Give weight +1 to middle  $Y$ -coordinates, weight -1 to middle  $Z$ -coordinates, and zero to all other coordinates. A left  $Y$ -index forces a left  $Z$ -index, because  $x + y \leq h + a - 2$ ; a right  $Y$ -index forces a right  $Z$ -index. Thus no supported term has negative weight. The weight-zero part consists exactly of the three matched sectors. Figure 1 shows the smallest nontrivial example.

Translations identify the two outer branches with  $C = C(a, h)$ . The middle branch is

$$\sum_{u=0}^{a-1} \sum_{r=0}^{h-1} x_{a-1-u} y_{h+u+r} z_{h+a-1+r}.$$

It is  $C$  with its second and third legs exchanged and its first-leg basis reversed. The reversal identifies this individual branch; no different first-leg maps are applied to the three branches of the whole tensor.

Let  $\sigma$  exchange the second and third legs. The uniform probability vector on the three branches gives

$$\lambda_{\pi}(C(a, B)) \geq 3^{p_X^{(\pi)}} \lambda_{\pi}(C)^{2/3} \lambda_{\pi}(C^{\sigma})^{1/3}.$$

Composition with  $\sigma$  permutes the six leg permutations. Thus  $\prod_{\pi} \lambda_{\pi}(C^{\sigma}) = \prod_{\pi} \lambda_{\pi}(C)$ . Multiplying the six inequalities and taking the power  $1/(6t)$  proves (4.9).  $\square$ 

<span id="page-7-0"></span>

## 5 Discrete growth and the arithmetic exponent

The tensor constructions are complete. The following lemma turns the profile's concavity and shifted tripling into growth along the diagonal.

<!-- page 9 -->

<span id="page-8-0"></span>**Lemma 5.1** (Diagonal growth). *Let  $P : \mathbb{N}_{>0}^2 \rightarrow \mathbb{R}_{>0}$  be symmetric, with  $P(1, b) = b$ . Suppose it satisfies (4.6) for  $a \geq 1, b \geq 2$  and (4.9) for  $a, h \geq 1$ . Then  $P(a, a) \geq a^{4/3}$  for every  $a \geq 1$ .*

*Proof.* For fixed  $a$ , concavity makes the increments  $\Delta_{a,h} = P(a, h+1) - P(a, h)$  nonincreasing in  $h$ . Set  $D_a = P(a, a)$  and  $H_a = 2D_a/(3a-1)$ . Tripling with  $h = a$  gives

$$2D_a \leq P(a, 4a-1) - D_a = \sum_{h=a}^{4a-2} \Delta_{a,h} \leq (3a-1)\Delta_{a,a}.$$

Thus  $\Delta_{a,a} \geq H_a$ . For  $a \geq 2$ , symmetry and concavity bound the two increments between consecutive diagonal values:

Substituting  $D_a = (3a - 1)H_a/2$ , rearranging, and iterating from  $H_1 = 1$  gives

$$D_a - D_{a-1} = \Delta_{a-1,a-1} + \Delta_{a,a-1} \geq H_{a-1} + H_a. \quad (5.1)$$
 $3a-1)H_a/2$ , rearranging, and iterating from  $H_1 = 1$  gives

$$H_a \geq \left(1 + \frac{1}{3(a-1)}\right) H_{a-1} \quad (a \geq 2),$$
$$H_a \geq \prod_{m=1}^{a-1} \left(1 + \frac{1}{3m}\right) \quad (a \geq 1). \quad (5.2)$$

For  $a = 1$  the product is empty and equals 1. For  $m \geq 1$ , the elementary inequality  $(1 + 1/(3m))^3 \geq 1 + 1/m$  now gives

$$H_a^3 \geq \prod_{m=1}^{a-1} \left(1 + \frac{1}{3m}\right)^3 \geq \prod_{m=1}^{a-1} \left(1 + \frac{1}{m}\right) = a.$$

Since  $(3a - 1)/2 \geq a$ , we conclude  $D_a \geq aH_a \geq a^{4/3}$ .

*Proof of Theorem 1.1.* For every character, the profile (4.4) satisfies all hypotheses of Lemma 5.1. Combining it with (4.5) gives

$$a^{4/3} \leq P(a, a) \leq (2a - 1)^{1/t}.$$
Letting  $a \rightarrow \infty$  forces  $t \leq 3/4$ . Equation (2.4) therefore gives  $\lambda(T_d) \leq d^{9/4}$  for every character.

For each integer  $d \geq 2$ , take  $k_d = \lceil d^\nu \rceil - 1$ . Then  $d^\nu - 1 \leq k_d < d^\nu$ , so Lemma 2.2 supplies a character with  $\lambda(T_d) \geq k_d$ . Hence

$$d^\nu \leq d^{9/4} + 1.$$

Taking logarithms and letting  $d \rightarrow \infty$  yields  $\nu \leq 9/4$ . The detecting character may depend on  $d$ , the upper bound applies uniformly to every character.

To obtain an arithmetic algorithm, fix  $\varepsilon > 0$  and choose  $0 < \delta < \varepsilon$ . The definition of  $\nu$  supplies a fixed integer  $u \geq 2$  and an exact rank decomposition of  $T_u$  of length  $r < u^{9/4+\delta}$ . Its bilinear identities remain valid on matrix blocks: their coefficients are central scalars, and each product has its left-input block before its right-input block. For  $N$  a power of  $u$ , recursive application therefore has cost

$$S(N) \leq rS(N/u) + C_{u,r}(N/u)^2.$$

Flattening gives  $r \geq u^2$ . Summing the recursion levels gives  $S(N) = O(N^{\log_u r})$  if  $r > u^2$ , and  $S(N) = O(N^2 \log N)$  if  $r = u^2$ . Both are  $O_\varepsilon(N^{9/4+\varepsilon})$ . Padding an arbitrary  $n$  to the next power of  $u$  increases its size by less than the fixed factor  $u$  and proves the theorem.  $\square$ 

Remark 5.2. All coefficients of the recursive algorithm are fixed once ε is chosen. The argument is in the complex arithmetic model. If algebraic coefficients are desired, the equations for an exact rank decomposition have rational coefficients; a complex solution therefore implies a solution over Q, by the Nullstellensatz. The finitely many resulting coefficients lie in one number field.

<!-- page 10 -->

<span id="page-9-0"></span>

## A Existence of detecting characters

We prove Lemma 2.2 directly within the asymptotic-spectrum framework [16, 4]. A *state* is a normalized, additive, restriction-monotone map  $S \rightarrow \mathbb{R}_{\geq 0}$ . Every state satisfies  $0 \leq \lambda(s) \leq \mathrm{R}(s)$ , and  $\lambda(s) \geq 1$  for  $s \neq 0$ . A character is a state that is also multiplicative.

Fix integers  $d \geq 2$  and  $k \geq 0$  with  $k < d^\nu$ . To obtain a character with  $\lambda(T_d) \geq k$ , we will construct states satisfying the stronger family of inequalities

<span id="page-9-1"></span>
$$\lambda(T_d s) \geq k \lambda(s) \quad (s \in S). \quad (\text{A.1})$$

This family is preserved by normalized tensor multiplication: for any nonzero  $z$ , replacing  $\lambda(x)$  by  $\lambda(zx)/\lambda(z)$  preserves every inequality by applying (A.1) to  $zs$ . The next lemma explains why this invariance produces multiplicativity in a nonempty compact convex family of states. We will then prove that the required family is nonempty. An empty family would give tensors  $D$  and  $s \neq 0$  with  $D + ks \geq D + T_d s$ . Repeating this conversion while keeping  $D$  fixed would contradict  $k < d^\nu$ .

### A.1 Obtaining multiplicativity

<span id="page-9-2"></span>**Lemma A.1.** *Let  $\mathcal{K}$  be a nonempty compact convex set of states in the topology of coordinatewise convergence. Suppose that, for every nonzero  $z \in S$ , the map*

$$(P_z \lambda)(x) = \frac{\lambda(zx)}{\lambda(z)}$$

*takes  $\mathcal{K}$  into itself. Then  $\mathcal{K}$  contains a multiplicative state.*

*Proof.* Since  $\lambda(z) \geq 1$ , each  $P_z$  is continuous in the product topology. The space  $\mathbb{R}^S$  is Hausdorff and locally convex, so the Schauder–Tychonoff fixed-point theorem [17] applies: a continuous self-map of a nonempty compact convex subset of such a space has a fixed point. Choose a fixed point  $\mu$  of  $P_z$  and freeze  $c = \mu(z)$ . The subset

$$\mathcal{K}' = \{\lambda \in \mathcal{K} : \lambda(zx) = c\lambda(x) \text{ for every } x \in S\}$$

is nonempty and compact. Because  $c$  is fixed, its defining equations are linear in  $\lambda$ , so it is convex. Taking  $x = 1$  shows that  $\lambda(z) = c$  throughout  $\mathcal{K}'$ , so all its members are fixed by  $P_z$ . Moreover, every  $P_w$  with  $w \neq 0$  preserves it:

$$(P_w \lambda)(zx) = \frac{\lambda(zwx)}{\lambda(w)} = c \frac{\lambda(wx)}{\lambda(w)} = c(P_w \lambda)(x).$$

The construction can be repeated in  $\mathcal{K}'$ , retaining all earlier frozen equations. By induction, every finite collection of the original maps  $P_z$  has a common fixed point in  $\mathcal{K}$ . Their fixed sets are closed, so compactness and the finite intersection property give a simultaneous fixed point for all nonzero  $z$ . It satisfies  $\lambda(zx) = \lambda(z)\lambda(x)$  for  $z \neq 0$ . Additivity implies  $\lambda(0) = 0$ , which handles multiplication by zero.  $\square$ 

### A.2 Constructing the detecting state space

*Proof of Lemma 2.2.* For the fixed integers  $d, k$  above, let  $\mathcal{K}$  be the subset of  $\prod_{s \in S} [0, \mathrm{R}(s)]$  defined by normalization, additivity, monotonicity, and (A.1). These conditions are closed affine equalities and inequalities. The product is compact, so  $\mathcal{K}$  is compact and convex. We must first show that it is nonempty.

<!-- page 11 -->

Suppose it were empty. Compactness supplies a finite inconsistent subsystem of the defining conditions. Let  $E \subset S$  contain every coordinate appearing in this subsystem, together with 0 and 1. Adjoin  $\lambda(0) = 0$ ,  $\lambda(1) = 1$ , and write each coordinate bound homogeneously as

$$\lambda(s) \geq 0, \quad \text{R}(s)\lambda(1) - \lambda(s) \geq 0 \quad (s \in E).$$

The resulting finite system remains inconsistent.

Let  $e_s, s \in E$ , be the coordinate vectors of  $\mathbb{R}^E$ . Quotient by the span of the selected additive relation vectors and  $e_0$ , and write  $u$  for the image of  $e_1$ . Let  $C$  be the cone generated by the images of all inequality vectors. Before taking the quotient, these vectors have the forms

$$e_b - e_a \ (b \geq a), \quad e_{T_d s} - k e_s, \quad e_s, \quad \text{R}(s)e_1 - e_s.$$

The finitely generated cone  $C$  is closed. If  $-u \notin C$ , separation gives a linear functional  $L$  nonnegative on  $C$  with  $L(u) > 0$ . Dividing by  $L(u)$  would give a normalized solution of the finite subsystem, including its bounds. This contradicts inconsistency, so  $-u \in C$ .

All vectors and relations have integer coefficients. Membership  $-u \in C$  is a feasible rational linear system, so there are rational nonnegative cone coefficients and rational coefficients for the relation vectors. Clearing denominators yields a positive integer  $m$  and an identity with nonnegative integer coefficients on the inequality vectors.

Map this identity to the additive Grothendieck group of  $S$  by sending  $e_s$  to  $[s]$ . This group adjoins formal additive inverses to the commutative monoid  $(S, +)$ ; in particular, all additive relation vectors map to zero. The bound vectors map to the order differences  $[s] - [0]$  and  $[\mathrm{R}(s)] - [s]$ . Direct sums combine the ordinary order differences into  $[y] - [x]$  with  $y \geq x$ . Distributivity combines the special differences into  $[T_d s] - k[s]$  for one  $s \in S$ . We obtain

$$-m[1] = [y] - [x] + [T_d s] - k[s], \quad y \geq x.$$

Equality in this group means equality after adding a common element of the monoid. Thus there is  $c \in S$  with

$$m + y + T_d s + c = x + ks + c.$$

Put  $D = y + c$ . Using  $y \geq x$  gives the catalytic comparison

<span id="page-10-0"></span>
$$D + ks \geq D + m + T_d s. \quad (\text{A.2})$$

Here  $s \neq 0$ : otherwise  $D \geq D + m$ , contradicting the additivity and monotonicity of any flattening rank.

*Ruling out the obstruction.* The tensor  $D$  is a fixed additive cost. Reusing (A.2) converts  $nk$  copies of  $s$  into  $n$  copies of  $T_ds$  while paying for  $D$  only once. We show that this contradicts the definition of  $\nu$ . Additive iteration gives, for every integer  $n \geq 1$ ,

<span id="page-10-1"></span>
$$D + nks \geq D + nm + nT_ds \geq nT_ds.$$

Since  $s \geq 1$ , we have  $R(D)s \geq R(D) \geq D$ . With  $K = nk + R(D)$ , it follows that

$$Ks \geq nT_ds, \quad K^j s \geq n^j T_{dj} s \quad (j \geq 1). \quad (\text{A.3})$$
For the induction, multiply the  $j$ th comparison by  $K$ , then use  $Ks \geq nT_ds$ :

$$K^{j+1}s \geq n^j T_d^j(Ks) \geq n^{j+1} T_d^{j+1}s.$$

<!-- page 12 -->

This keeps a single factor  $s$  and requires no cancellation. Also  $K > 0$ , since the first right-hand side in (A.3) is nonzero.

We next use the  $n^j$  scalar copies to obtain a second matrix-multiplication factor. Its matrix dimension will multiply  $d^j$ , while the auxiliary tensor  $s$  still occurs only once. Fix  $n$  and  $\delta > 0$ . By the definition of  $\nu$ , choose a fixed integer  $u \geq 2$  with  $\mathrm{R}(T_u) \leq u^{\nu+\delta}$ , and set

$$\ell_j = \left\lfloor \frac{j \log_u n}{\nu + \delta} \right\rfloor, \quad g_j = u^{\ell_j}.$$

Submultiplicativity gives

$$\mathrm{R}(T_{g_j}) \leq \mathrm{R}(T_u)^{\ell_j} \leq u^{(\nu+\delta)\ell_j} \leq n^j.$$

Thus the diagonal tensor  $n^j$  restricts to  $T_{g_j}$ . Multiplying this restriction by  $T_{d^j}s$  and using  $s \geq 1$ , we obtain

$$K^j s \geq n^j T_{d^j}s \geq T_{d^j g_j}s \geq T_{d^j g_j}.$$

A direct sum of  $K^j$  copies of  $s$  has rank at most  $K^j \mathrm{R}(s)$ . Therefore

$$\mathrm{R}(s)K^j \geq \mathrm{R}(T_{d^j g_j}) \geq (d^j g_j)^\nu.$$

First let  $j \rightarrow \infty$ , keeping  $n, \delta, u$  fixed. Since  $g_j^{1/j} \rightarrow n^{1/(\nu+\delta)}$ , taking  $j$ th roots gives

$$nk + \mathrm{R}(D) \geq d^\nu n^{\nu/(\nu+\delta)}.$$

Next let  $\delta \downarrow 0$  at fixed  $n$ ; the choice of  $u$  has disappeared from the inequality. We get  $nk + \mathrm{R}(D) \geq nd^\nu$ . Finally divide by  $n$  and let  $n \rightarrow \infty$ . The catalyst  $D$  is fixed, so  $k \geq d^\nu$ , a contradiction. Consequently  $\mathcal{K}$  is nonempty.

*Completing the construction.* For nonzero  $z$ , the map  $P_z$  of Lemma A.1 preserves normalization, additivity, and monotonicity. It preserves (A.1), because

$$(P_z \lambda)(T_d s) = \frac{\lambda(T_d z s)}{\lambda(z)} \geq k \frac{\lambda(z s)}{\lambda(z)} = k(P_z \lambda)(s).$$

Its coordinate bounds follow from  $zx \leq \mathrm{R}(x)z$ . Lemma A.1 supplies a multiplicative state in  $\mathcal{K}$ , hence a character. Taking  $s = 1$  in (A.1) gives  $\lambda(T_d) \geq k$ .  $\square$ 

<span id="page-11-3"></span><span id="page-11-2"></span><span id="page-11-1"></span><span id="page-11-0"></span>

## References

1. [1] J. Alman, R. Duan, V. Vassilevska Williams, Y. Xu, Z. Xu, and R. Zhou, More asymmetry yields faster matrix multiplication, in *Proc. 2025 Annual ACM-SIAM Symposium on Discrete Algorithms*, SIAM, 2025, 2005–2039. doi:10.1137/1.9781611978322.63.
2. [2] J. Alman and V. Vassilevska Williams, A refined laser method and faster matrix multiplication, *TheoretiCS 3* (2024), Article 21, 1–32. doi:10.46298/theoretics.24.21. Conference version in SODA 2021, 522–539.
3. [3] D. Bini, Relations between exact and approximate bilinear algorithms. Applications, *Calcolo 17* (1980), 87–97. doi:10.1007/BF02575865.
4. [4] M. Christandl, P. Vrana, and J. Zuiddam, Universal points in the asymptotic spectrum of tensors, *J. Amer. Math. Soc. 36* (2023), 31–79. doi:10.1090/jams/996.

<!-- page 13 -->

- [5] D. Coppersmith and S. Winograd, Matrix multiplication via arithmetic progressions, *J. Symbolic Comput.* **9** (1990), 251–280. [doi:10.1016/S0747-7171\(08\)80013-2](https://doi.org/10.1016/S0747-7171(08)80013-2).
- [6] A. M. Davie and A. J. Stothers, Improved bound for complexity of matrix multiplication, *Proc. Roy. Soc. Edinburgh Sect. A* **143** (2013), 351–369. [doi:10.1017/S0308210511001648](https://doi.org/10.1017/S0308210511001648).
- [7] R. Duan, H. Wu, and R. Zhou, Faster matrix multiplication via asymmetric hashing, in *Proc. 64th IEEE Annual Symposium on Foundations of Computer Science*, IEEE, 2023, 2129–2138. [doi:10.1109/FOCS57990.2023.00130](https://doi.org/10.1109/FOCS57990.2023.00130).
- [8] E. Dupont, M. Eisenberger, B. Kozlovskii, A. Mehrabian, F. J. R. Ruiz, A. See, R. Zhou, J. Alman, V. Vassilevska Williams, and M. Balog, Improving the matrix multiplication exponent with modern optimization and AlphaEvolve, preprint, 2026. [arXiv:2608.16884](https://arxiv.org/abs/2608.16884).
- [9] E. Kowalski, *An introduction to the representation theory of groups*, Graduate Studies in Mathematics **155**, American Mathematical Society, 2014. [doi:10.1090/gsm/155](https://doi.org/10.1090/gsm/155). Author version: *Representation theory*, February 17, 2017, **Section 2.6**.
- [10] F. Le Gall, Powers of tensors and fast matrix multiplication, in *Proc. 39th International Symposium on Symbolic and Algebraic Computation*, ACM, 2014, 296–303. Full version: [arXiv:1401.7714v1](https://arxiv.org/abs/1401.7714v1).
- [11] A. Schönhage, Partial and total matrix multiplication, *SIAM J. Comput.* **10** (1981), 434–455. [doi:10.1137/0210032](https://doi.org/10.1137/0210032).
- [12] A. J. Stothers, *On the complexity of matrix multiplication*, Ph.D. thesis, University of Edinburgh, 2010. [hdl:1842/4734](https://hdl.ac.edu/1842/4734).
- [13] V. Strassen, Gaussian elimination is not optimal, *Numer. Math.* **13** (1969), 354–356. [doi:10.1007/BF02165411](https://doi.org/10.1007/BF02165411).
- [14] V. Strassen, The asymptotic spectrum of tensors and the exponent of matrix multiplication, in *Proc. 27th Annual Symposium on Foundations of Computer Science*, IEEE, 1986, 49–54. [doi:10.1109/SFCS.1986.52](https://doi.org/10.1109/SFCS.1986.52).
- [15] V. Strassen, Relative bilinear complexity and matrix multiplication, *J. Reine Angew. Math.* **375/376** (1987), 406–443. [doi:10.1515/crll.1987.375-376.406](https://doi.org/10.1515/crll.1987.375-376.406).
- [16] V. Strassen, The asymptotic spectrum of tensors, *J. Reine Angew. Math.* **384** (1988), 102–152. [doi:10.1515/crll.1988.384.102](https://doi.org/10.1515/crll.1988.384.102).
- [17] A. Tychonoff, Ein Fixpunktsatz, *Math. Ann.* **111** (1935), 767–776. [doi:10.1007/BF01472256](https://doi.org/10.1007/BF01472256).
- [18] V. Vassilevska Williams, Multiplying matrices faster than Coppersmith–Winograd, in *Proc. 44th Annual ACM Symposium on Theory of Computing*, ACM, 2012, 887–898. [doi:10.1145/2213977.2214056](https://doi.org/10.1145/2213977.2214056). Expanded corrected author version: *Multiplying matrices in  $O(n^{2.373})$  time*, July 1, 2014.
- [19] V. Vassilevska Williams, Y. Xu, Z. Xu, and R. Zhou, New bounds for matrix multiplication: from alpha to omega, in *Proc. 2024 Annual ACM-SIAM Symposium on Discrete Algorithms*, SIAM, 2024, 3792–3835. [doi:10.1137/1.9781611977912.134](https://doi.org/10.1137/1.9781611977912.134).

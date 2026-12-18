<!-- Converted from EDGE_RESPONSE.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Edge response

## How a distant spectrum distinguishes local events

Exactly one particle lies in a fixed interval at a spectral edge. Someone who knows its position answers a fixed yes-or-no question about it. An observer sees every particle beyond a distant cutoff R. How well can the observer predict the answer?

The proposed classification. For the Bessel and Airy point processes, condition on exactly one point in the interval. For every measurable binary question about its position with equally likely answers, the optimal advantage over guessing has order

$$R^{-k/2} \quad \text{for some integer } k \geq 1.$$

Every such integer occurs. The question is fixed as R increases. There is no nonconstant fair question whose advantage decays faster than all powers.

## Two results and their connection

For arbitrary observations of a whole edge region, we derive a rank-one leading term for the signed difference between the joint law and the product of its marginals. The error is uniform over measurable tests of both configurations. At the hard edge the local coefficient is a dilation derivative. At the soft edge it is a translation derivative.

We then analyze what happens when this coefficient vanishes. In the sector with one point, a conditional determinant reduces the problem to three sequences of moments. Smooth statistics in at most three separated intervals detect the first surviving coefficient. This gives a matching lower bound even when the usual first-moment test cancels.

## What the classification adds

For each  $k$ , even a uniformly distributed real number can be extracted deterministically from the position with joint distance from independence of order  $R^{-k/2}$  (page 14). Exact independence is ruled out in the one-point sector. The full-configuration estimate also gives a quantitative transfer argument for a separate question about singular perturbations in *Spectral Observation*.

**14 December 2026 / Proof draft for independent review.** This manuscript presents proposed theorems. Priority has not been established. Both edge processes have  $\beta = 2$ . Rates use the spectral coordinate on page 2. Numerical checks on pages 15–16 test selected identities and consequences.

<!-- page 2 -->

## 02 STATEMENTS

## Two laws of distant observation

Use the standard Bessel coordinate  $x > 0$  with order  $\nu > -1$ , or the reflected Airy coordinate  $x \in \mathbb{R}$  in which the points run to  $+\infty$ . Write  $P$  for the law,  $A_M = \{x \leq M\}$  within the domain,  $B_R = (R, \infty)$ ,  $X_M$  and  $Y_R$  for the respective point lists. Let  $P_M, P^R$  be their marginal laws and  $\mathcal{J}_{M,R}$  their joint law. We use variation *mass*  $\|\sigma\|_{\text{var}} = \sup_{|F| \leq 1} |\int F \, d\sigma|$  and probability distance  $d_{\text{TV}}(P, Q) = \|P - Q\|_{\text{var}}/2$ .

## Theorem 1 The leading signed measure

Transform all points by  $x \mapsto x/(1 + \delta)^2$  for Bessel or  $x \mapsto x - \delta$  for Airy, then restrict to  $A_M$ . Denote the variation derivative of that law at zero by  $\dot{P}_M$ . For Bessel let  $P_\star$  be the law at index  $\nu + 2$  and  $d = 1/[2(\nu + 1)]$ . For Airy take the reduced Palm law at zero and  $d = K(0, 0)/\text{Ai}(0)^2$ . For  $1 \leq M \leq R/2$  put  $\varepsilon = \sqrt{M/R}$ . Then

$$\left| \left\| \mathcal{J}_{M,R} - P_M \otimes P^R - d \dot{P}_M \otimes (P_{\star}^R - P^R) \right\|_{\text{var}} \leq C \varepsilon^2. \right. \quad (1)$$

Moreover  $\|\dot{P}_M\|_{\text{var}} \asymp \sqrt{M}$  and  $\|P_\star^R - P^R\|_{\text{var}} \asymp R^{-1/2}$ . Thus both joint distance from independence and the supremum of absolute covariances of event indicators have order  $\varepsilon$  as  $\varepsilon \rightarrow 0$ . The constants depend only on the model. Here  $u \asymp v$  means that  $u/v$  stays between fixed positive bounds.

## Theorem 2 All orders for a single position

Fix  $M \geq 1$ . Under  $P_1 = P(\cdot \mid \#X_M = 1)$  write  $U$  for the unique position. For any fixed bounded real  $b$  with  $\mathbb{E}_1 b(U) = 0$  and  $P_1(b(U) \neq 0) > 0$ , define

$$\ell_b(R) = \sup_{|G| \leq 1} \left| \mathbb{E}_1[b(U)G(Y_R)] \right|.$$

There is a finite integer  $k \geq 1$ , computed on page 9, for which

$$\ell_b(R) \asymp_b R^{-k/2}. \quad (2)$$

Every  $k$  is realized by a deterministic  $b$  taking only the values  $\pm 1$  with equal probability. In that case  $\ell_b$  is the distance  $d_{\text{TV}}$  between the two conditional exterior laws, and optimal success is  $(1 + \ell_b)/2$  by the binary testing formula.

**Scope.** Page 14 extends (2) to arbitrary records, including a uniform real number. The constants in (2) may depend on  $M$  and the question. There is no uniform lower bound over all questions. Nothing here asserts the classification for several unknown positions or for general  $\beta$ .

<!-- page 3 -->

## 03 PRELIMINARIES

## Common structure of the two kernels

All operators act with Lebesgue measure. A determinantal process with kernel  $K$  has joint intensities  $\det(K(x_i, x_j))_{i,j=1}^n$ . For a bounded multiplier  $W$  supported on a region of finite expected count,

$$\mathbb{E} \prod (1 + W(x)) = \det(I + KW),$$

where the determinant uses the kernel compressed to that region. This follows by the Fredholm expansion. The joint intensities or these expectations determine the law. Both edge kernels are real orthogonal projections, locally of trace class, with finite trace on AM [1–3]. Put

|        | $f(x)$                     | $h(x)$                                  |                                                          |
|--------|----------------------------|-----------------------------------------|----------------------------------------------------------|
| Bessel | $J_\nu(\sqrt{x})/\sqrt{2}$ | $\sqrt{x} J_{\nu+1}(\sqrt{x})/\sqrt{2}$ | $K(x, t) = \frac{f(x)h(t) - h(x)f(t)}{t - x}. \quad (3)$ |
| Ai     | $A_i(x)$                   | $A_i'(x)$                               |                                                          |

The diagonal is continuous inside the domain. The two integral formulas, with diagonal values obtained by continuity, are

$$K_{\text{Be}} = \frac{1}{2} \int_0^1 J_\nu(r\sqrt{x}) J_\nu(r\sqrt{t}) r dr, \quad K_{\text{Ai}} = \int_0^\infty \text{Ai}(r-x) \text{Ai}(r-t) dr.$$

The Bessel variable here equals four times the Laguerre variable of *Spectral Observation*. In particular,  $R$  in (1)–(2) is a spectral cutoff, distinct from a cutoff in the phase  $\sqrt{x}$ .

## The two directions in (1)

Under the transformations on page 2, the Bessel upper integration endpoint becomes  $1 + \delta$  and the Airy lower endpoint becomes  $-\delta$ . On  $A_M$  the derivative of the kernel in trace norm is  $ff^*$ , by continuity of the integrands as rank-one operators. Write

$$\lambda = 0 \text{ (Bessel),} \quad \lambda = h(0)/f(0) \text{ (Airy),} \quad g(t) = (h(t) - \lambda f(t))/t.$$

On  $B_R$ ,  $K_* = K - d^{-1}gg^*$ . For Airy this is the Palm formula since  $g(t) = K(0, t)/f(0)$ . For Bessel subtract the integral at order  $\nu + 2$  and use the two Bessel recurrences. The difference of integrands is  $(\nu + 1)/\sqrt{xt}$  times the  $r$ -derivative of  $J_{\nu+1}(r\sqrt{x})J_{\nu+1}(r\sqrt{t})$ , giving the stated coefficient.

## Large positive arguments

With  $\chi(t) = \sqrt{t} - \nu\pi/2 - \pi/4$  or  $\chi(t) = 2t^{3/2}/3 - \pi/4$ , respectively, the classical expansions [4] give

$$f(t) = \pi^{-1/2}t^{-1/4}(\cos \chi(t) + o(1)), \quad h(t) = \pi^{-1/2}t^{1/4}(\sin \chi(t) + o(1)). \quad (4)$$

The diagonal is asymptotic to  $1/(2\pi\sqrt{t})$  or  $\sqrt{t}/\pi$ , by (3) and the differentiated expansions. Near zero the Bessel functions  $f, g$  are  $O(x^{\nu/2})$ . At  $-\infty$  the Airy functions  $f, h$  decay faster than every exponential.

<!-- page 4 -->

## 04 PROOF TOOL

## Derivatives of a determinantal law

Let D(D) denote the point process law for a positive trace-class contraction D. The trace norm is ∥ · ∥1. We use derivatives of the generating determinant in arbitrary self-adjoint trace-class directions. They are finite signed measures even at the boundary of the set of contractions.

**Lemma A.** For  $j \geq 1$ ,

$$\left\| \mathcal{D}_D^{(j)}[H_1, \dots, H_j] \right\|_{\text{var}} \leq 2^j \prod_{i=1}^j \|H_i\|_1. \quad (5)$$

Taylor’s formula holds in variation along segments of contractions. Dependence on any rank-one parameter is affine.

## Proof on a finite set

Use the coefficients of  $\det(I + D(Z - I))$  as the masses of occupancy words, with  $Z$  the diagonal matrix of site variables. By spectral decomposition it suffices to take  $H_i = u_i u_i^*$  for unit vectors. For orthonormal  $u_i$ , change basis so these are the first  $j$  directions, indexed by  $J$ . Write  $W$  for  $Z - I$  in this basis. The mixed derivative replaces the rows indexed by  $J$  in  $I + DW$  by the corresponding rows of  $W$ .

In the other rows, subtract multiples of these selected rows to remove all terms involving  $D_{Jc,J}$ . The derivative is therefore unchanged on replacing  $D$  by  $0_J \oplus D_{Jc,Jc}$ . Each selected parameter is affine individually. Its mixed derivative equals the alternating sum over the  $2^j$  choices of zeros and ones for those parameters. Every choice gives a genuine probability law. This proves (5) in the orthonormal case.

For independent  $u_i$  choose an orthonormal basis of their span. The top-degree coefficient in the selected rows acquires the factor  $\det(\langle u_i, u_l \rangle)_{i,l} \leq 1$ , by taking the determinant of the coordinate matrix times its adjoint. Dependent vectors give zero since the update has rank less than  $j$ .

## Passage to the continuum

Compress to increasing finite spans of normalized indicators of disjoint finite cells with dense union, extending by zero outside each exhaustion. Given occupied cells, place independent uniform points in them. This realizes the compressed determinant, also coefficient by coefficient for derivatives, because the multiplier is replaced by its cell averages. Comparisons can be made on a common refinement.

Compressions converge in trace norm. Integrating (5) for j + 1 along the segment between two compressed bases, and using multilinearity for the directions, makes the signed measures Cauchy in variation. The j = 0 argument uses (5) at j = 1. Fredholm determinant continuity for bounded multipliers identifies the limits, including coefficients by local uniform convergence in the parameters. Taylor’s formula passes to the limit. □

<!-- page 5 -->

## From an operator block to a signed measure

First truncate the exterior at a finite endpoint. Write the kernel on the disjoint union as

$$K = D + H(C), \quad D = \begin{pmatrix} D_A & 0 \\ 0 & D_B \end{pmatrix}, \quad H(C) = \begin{pmatrix} 0 & C \\ C^* & 0 \end{pmatrix}.$$
The law at  $D$  is the product of the marginals. Changing the sign on the second space is a unitary commuting with site multipliers. Hence  $\mathcal{D}(D + tH(C))$  is even in  $t$ . The entire segment  $-1 \leq t \leq 1$  consists of contractions by convexity.

## A bound uniform in the number of sites

Since  $\|H(C)\|_1 = 2\|C\|_1$ , Lemma A gives

$$\|\mathcal{D}(K) - \mathcal{D}(D)\|_{\text{var}} \leq 8\|C\|_1^2.$$

Writing  $\mathcal{Q}(C) = \frac{1}{2}\mathcal{D}_D^{(2)}[H(C), H(C)]$ , the same lemma gives

$$\begin{aligned} \|\mathcal{D}(K) - \mathcal{D}(D) - \mathcal{Q}(C)\|_{\text{var}} &\leq (4^*/24)\|C\|_1^*, \\ \|\mathcal{Q}(C) - \mathcal{Q}(C_0)\| &< 8(\|C\|_1 + \|C_0\|_1)\|C - C_0\|_1. \end{aligned} \quad (6)$$

The second line is the difference of two bilinear evaluations. It is valid even if  $D + H(C_0)$  fails to be a contraction.

## An exact identity at rank one

If  $C_0 = uv^*$ , then

$$\mathcal{Q}(C_0) = -\mathcal{D}'_{D_A}[uu^*] \otimes \mathcal{D}'_{D_B}[vv^*]. \quad (7)$$
Indeed take bounded generating multipliers  $1 + W_i$  on the two blocks. Set  $F_i = I + D_i W_i$ . The Schur complement of  $F_A$  gives the joint generating determinant at  $D + tH(C_0)$  as

$$\det F_A \det F_B \left( 1 - t^2 \langle u, W_A F_A^{-1} u \rangle \langle v, W_B F_B^{-1} v \rangle \right).$$
Each factor paired with its determinant is a directional derivative. This computation near zero multipliers  $W_i$  identifies the measures by uniqueness, or by continuation of the determinant. In particular the formula has no higher terms for an actual rank-one cross block.

Why the norm matters. A calculation for one gap probability would identify one value of the signed measure. The dimension-free remainder in (6) controls the error even when the observer chooses the most informative event separately at each distance.

<!-- page 6 -->

## The error across the unobserved interval

In this section restrictions of functions to the indicated blocks are implicit. Take  $C_0 = fg^*$  from page 3 and  $u = h - \lambda f$ . For  $x \in A_M$ ,  $t \in B_R$  the exact kernel is

$$K(x, t) = \frac{f(x)g(t) - u(x)f(t)/t}{1 - x/t}.$$

We claim, uniformly in the exterior truncation, that

$$\|C_0\|_1 \leq C_1(M/R)^{1/4}, \quad \|C - C_0\|_1 \leq C_1(M/R)^{3/4}. \quad (8)$$

## On the positive half-line

Here the  $L^2$  estimates from (4) and the behavior near zero give

$$\|f_A\|_2 \lesssim M^{1/4}, \quad \|u_A\|_2 \lesssim M^{3/4}, \quad \|g_B\|_2 \lesssim R^{-1/4}, \quad \|f_B/t\|_2 \lesssim R^{-3/4}.$$

Expand the denominator into a geometric series. Each term is rank one and has trace norm equal to the product of the two  $L^2$  norms. Successive bounds gain a factor  $M/R \leq 1/2$ . The first series after its leading term costs  $O((M/R)^{5/4})$  and the second series costs  $O((M/R)^{3/4})$ .

## The negative Airy half-line

The error there has numerator  $xf(x)g(t) - u(x)f(t)$  over  $t - x$ . Use

$$(t - x)^{-1} = \int_0^\infty e^{vx} e^{-vt} dv.$$

Both near factors have bounded  $L^2$  norm. The first far norm is at most  $CR^{-1/4}e^{-vR}$ , giving  $O(R^{-5/4})$  after integration. The second is at most  $CR^{-1/4}e^{-vR}/\sqrt{2v}$ , giving  $O(R^{-3/4})$ . The leading rank-one estimate still holds. This proves (8).

## Identification on the infinite exterior

By (6)–(8), the error after (7) is  $O(M/R)$ . On the near block  $\mathcal{D}'_{D_A}[f f^*] = \dot{P}_M$  by trace-norm differentiability and (5). On the far block  $\mathcal{D}'_{D_B}[g g^*] = -d(P_{\star}^R - P^{\bar{R}})$  with both laws truncated, by affinity and page 3. This proves (1) on every truncation.

For a finite signed measure, the variation masses of its restrictions to increasing generating sigma fields increase to its full mass. Apply conditional expectation convergence to its sign under its normalized variation. This passes (1) to  $B_R$  without differentiating an infinite-trace determinant.

<!-- page 7 -->

## Sharpness and a cancellation experiment

Let  $a$  be a nonzero smooth nonnegative bump supported inside  $(1/2, 1)$  or  $(1, 2)$  and let  $L_T = \sum_x a(x/T)$ . Uniformly for  $T \geq 1$ ,

$$\text{Var } L_T = \frac{1}{2} \iint |a(x/T) - a(t/T)|^2 |K(x, t)|^2 dx dt = O(1). \quad (9)$$

The identity uses the projection property. Pairs with one coordinate below 1 cost at most a constant times the finite trace there. For  $x, t \geq 1$  use

$$|K(x, t)| \leq C \frac{(x/t)^{1/4} + (t/x)^{1/4}}{|x - t|}.$$

Rescaling both variables removes T. Lipschitz continuity handles the diagonal, and the squared weights at zero and infinity are integrable after the denominator is included.

## A bounded witness to each derivative

Centering  $L_T$  shows  $|\mathbb{E}e^{i\theta L_T}| \geq 1 - \theta^2 \text{Var } L_T/2$ . On the support of the statistic put  $W = e^{i\theta a(\cdot/T)} - 1$ . For a rank-one direction  $vv^*$  the derivative of this expectation is the expectation times

$$\langle v, W(I + KW)^{-1}v \rangle = i\theta \int a(x/T) |v(x)|^2 dx + O\left(\theta^2 \int_{\text{supp } a(\cdot/T)} |v|^2\right). \quad (10)$$

All kernels here are compressed to the support. This follows by a Neumann series. Take  $v = f, T = M$  for the first bump and  $v = g, T = R$  for the second. In these two cases the weighted integrals have orders  $\sqrt{M}$  and  $R^{-1/2}$  by (4), since the oscillatory terms average to zero. The unweighted integrals have matching upper bounds. Positivity and continuity handle bounded  $T$ .

A fixed sufficiently small  $\theta$  proves the lower bounds. The upper bounds follow from (5) and (8)'s norm estimates. Variation mass is multiplicative on products. For the event version take the positive sets of the two zero-mass signed factors, each of which attains half the corresponding mass. This completes Theorem 1.  $\square$ 

## Conditioning can remove the first term

For  $j \geq 1$  let  $p_j(a) = P(\#A_a = j)$ , where  $\#A_a$  counts process points. This function is differentiable by the transformations on page 2, tested on the count event in a larger fixed head. It goes to zero at both ends of the cutoff range, by the mean asymptotics and  $\text{Var } N \leq \mathbb{E}N$  for a determinantal count. It is positive somewhere by simplicity and the existence of infinitely many points. At an interior maximum  $a_j$  the response is  $2a_j p'_j(a_j)$  or  $p'_j(a_j)$ , hence zero. Embed the event in  $A_{\max(1, a_j)}$ . Dividing (1) by its fixed probability gives  $O(R^{-1})$  in exterior distance. At a fixed cutoff with nonzero derivative the distance has order  $R^{-1/2}$ .

<!-- page 8 -->

## An exact conditional formula

Fix  $A = A_M$ , let  $K_A$  denote compression, and put  $T = (I - K_A)^{-1}$ . This inverse exists. Indeed an eigenfunction at 1 would extend by zero to a vector fixed by the projection  $K$ . Its image under  $K$  is real analytic throughout the open domain, by (3) or its integral formulas, and vanishes on an open interval. This is impossible for a nonzero vector. Compactness gives  $\|K_A\| < 1$ . For Airy, differentiation on compact sets under the integral is justified by exponential decay in the negative tail. For Bessel use square integrability at zero.

## Condition on one location

Define the extended resolvent and its diagonal by

$$L = K + K_{\cdot A} T K_{A \cdot}, \quad l(x) = L(x, x), \quad Z = \int_A l(x) \, dx = \text{tr}(T K_A).$$

Here  $K_{\cdot A}$  maps functions on  $A$  to the full space. The restricted kernel  $L_B$  on any finite exterior window  $B$  is the kernel given a void in  $A$ . The probability of one point in  $A$  is  $\det(I - K_A)Z > 0$ . Under this conditioning the point  $U$  has density  $l/Z$ , and the process in  $B$  given  $U = x$  has kernel

$$L_B - L_{Bx}L_{xB}/l(x). \quad (11)$$

For a direct verification, factor the determinant of  $I + K \operatorname{diag}(-I + zv, W)$  on  $A \cup B$  first at the increment  $-I$  on  $A$ . The factor is  $\det(I - K_A)$  and the remaining determinant is  $\det(I + L \operatorname{diag}(zv, W))$ . At  $z = 0$  this gives the void formula. The coefficient of  $z$  is the integral against  $v(x)$  of

$$l(x) \det(I + (L_B - L_{Bx}L_{xB}/l(x))W) .$$

This follows by a Schur complement and the rank-one determinant lemma, first for small  $W$ , then by continuation. These identities give (11) and the asserted density. For (12) only the generating determinants and affinity are needed. In particular  $L_B$  is a positive contraction, also directly by the Schur complement of  $I - K$ .

## The single operator that carries a centered question

For bounded real  $b$  satisfying  $\int_A b l = 0$ , set

$$S_{b,B}(t, u) = \int_A b(x) L(x, t) L(x, u) dx, \quad t, u \in B.$$

Rank-one affinity in (11) and the cancellation of the constant term give the exact signed law

$$\mathbb{E}_1[b(U) \mathbf{1}_{\{Y_B \in \cdot\}}] = -Z^{-1} \mathcal{D}'_{L_B}[S_{b,B}]. \quad (12)$$

Here  $Y_B$  denotes the record in  $B$ . Integration in trace norm is justified by the Hilbert–Schmidt property of the cross block. Equation (12) retains the full observation.

<!-- page 9 -->

# The rule that assigns the exponent

Introduce two real analytic functions, the resolvent transforms of  $f, h$ ,

$$Q = f + K_A T f_A, \quad H = h + K_A T h_A.$$

A commutator identity gives the same form for  $L$  as for  $K$  [5],

$$(t - x)L(x, t) = Q(x)H(t) - H(x)Q(t). \quad (13)$$

To check it, write  $J$  for multiplication by  $\mathbf{1}_A$  and  $X$  for multiplication by the coordinate. Since  $L = K + KJL = K + LJK$ , the commutator  $[L, X]$  equals  $(I + LJ)[K, X](I + JL)$ . The latter is the transform of  $fh^* - hf^*$ . This identity can be established first on bounded regions by ordinary multiplication. For the unbounded Airy head, exhaust it by bounded intervals. Trace-norm convergence of the head compressions and boundedness of the inverses pass the pointwise kernel identities to the limit.

## Estimates for the transformed functions

As  $t \rightarrow +\infty$ ,  $\|K_{At}\|_2 = O_M(t^{-3/4})$  by (3). Thus

$$Q(t) = f(t) + O_M(t^{-3/4}), \quad H(t) = h(t) + O_M(t^{-3/4}), \quad l(t) = K(t, t) + O_M(t^{-3/2}). \quad (14)$$

For  $x \in A$ ,  $\|K_{Ax}\|_2^2 \leq K(x, x)$  by projection. Consequently  $Q, H$  are square integrable there with polynomial weights of every degree and, in the Airy case, arbitrary exponential weights. These estimates also justify real analyticity on the open domain by local analytic extension of the kernels. In particular  $Q$  is nonzero almost everywhere by (4) and (14).

**Moment rule.** For  $j = 0, 1, \dots$  form three numbers, all integrals over  $A$ ,

$$a_j = \int b(x)x^j Q(x)^2 dx, \quad c_j = \int b(x)x^j Q(x)H(x) dx, \quad d_j = \int b(x)x^j H(x)^2 dx.$$

Assign them respective weights  $j, j + \frac{1}{2}, j + 1$ . Let  $\kappa$  be the smallest weight of a nonzero number. Then the exponent in (2) is  $k/2 = \kappa + \frac{1}{2}$ .

## Why this procedure terminates

If all  $a_j$  vanished,  $bQ^2 dx$  would be a finite signed measure with all moments zero and an entire bilateral Laplace transform. The transform vanishes by its Taylor series. Uniqueness gives  $bQ^2 = 0$  almost everywhere, contradicting the hypothesis on  $b$ . This rules out simultaneous cancellation at every order.

<!-- page 10 -->

## A trace-norm expansion at infinity

Write  $B = B_R$  for now and  $S_b = S_{b,B}$ . For each  $j \geq 0$  put

$$W_j(t,u) = \sum_{p+q=j,\ p,q \geq 0} t^{-p-1}u^{-q-1}, \qquad W_{-1} = 0.$$

The expansion through weight  $\kappa$  is obtained by retaining terms of weight at most  $\kappa$  from

$$\sum_{j \geq 0} W_j(t, u) \left\{ a_j H(t) H(u) - c_j [H(t) Q(u) + Q(t) H(u)] + d_j Q(t) Q(u) \right\}. \quad (15)$$

Here and below the sum denotes an asymptotic expansion. On the negative Airy half-line the geometric series need not converge pointwise.

## Proof with an explicit remainder

For  $t > R \geq 2M$  expand each factor  $L(x, t)$  in (13) using

$$\frac{1}{t-x} = \sum_{p=0}^{N-1} \frac{x^p}{t^{p+1}} + \frac{x^N}{t^N(t-x)}.$$

On  $A \times B$ ,  $t - x \geq t/2$  even for negative  $x$ . The  $p$ th summand of  $L$  has Hilbert–Schmidt norm  $O_M(R^{-p-1/4})$  for its  $H(t)$  term and  $O_M(R^{-p-3/4})$  for its  $Q(t)$  term by (14). The two remainder norms satisfy the corresponding estimates with  $p = N$ . Constants here may depend on the expansion order.

Now  $S_b = L_{BA} b L_{AB}$ , where  $b$  acts by multiplication. Multiplying the expansions costs  $O_b(R^{-N-1/2})$  in trace norm for all products involving a remainder, using  $\|UV\|_1 \leq \|U\|_{\text{HS}} \|V\|_{\text{HS}}$ . The finite terms with  $p + q < N$  give (15), and those with  $p + q \geq N$  have the same error bound. A term of weight  $w$  costs  $O_b(R^{-w-1/2})$ . Take  $N > \kappa + 1$  and write  $S^{[\kappa]}$  for the terms of exactly the first nonzero weight. We have proved

$$\|S_b - S^{[\kappa]}\|_1 = O_b(R^{-\kappa-1}), \quad \|S_b\|_1 = O_b(R^{-\kappa-1/2}). \quad (16)$$

The same estimates hold after any further restriction of the exterior. Apply (5) in (12), then exhaust the exterior as on page 6. This proves the upper half of (2).

The remaining problem. A trace-norm upper bound alone cannot show that the resulting signed probability law is visible. The diagonal of a mixed QH term oscillates about zero. Even at integer weight the two diagonal terms can have opposite averages. Pages 11–12 give bounded tests for both cases.

<!-- page 11 -->

### How to detect a nonzero coefficient

Choose  $m \in \{1, 2, 3\}$  disjoint compact intervals inside  $(1, \infty)$  with positive separation. Let  $w_i$  be smooth nonnegative bumps inside them. On their union scaled by  $R$ , abbreviate  $L_B, S_{b,B}$  by  $L, S$ , and write  $w_i$  also for multiplication by  $w_i(t/R)$ . Put

$$W(\theta) = \exp(i \sum_i \theta_i w_i) - 1, \quad D(\theta) = \det(I + LW(\theta)), \quad F(\theta) = \text{tr}(W(\theta)(I + LW(\theta))^{-1}S).$$

For real  $\theta$ , (12) gives

$$\mathbb{E}_1 \left[ b(U) \exp \left( i \sum_i \theta_i \sum_{t \in Y_R} w_i(t/R) \right) \right] = -D(\theta)F(\theta)/Z. \quad (17)$$

For  $|\theta_i| \leq \eta$  small enough,  $|D(\theta)| \geq 1/2$  uniformly as  $R \rightarrow \infty$ . Indeed the corresponding determinant for  $K_B$  is at least  $3/4$  in modulus by (9) and centering, after decreasing  $\eta$ . The two expectations differ by  $O_M(R^{-1/2})$  by (5), since  $L_B - K_B = K_{BA}TK_{AB}$  has trace norm  $O_M(R^{-1/2})$ .

### Mixed derivatives give bounded tests

In a fixed complex polydisc about zero,  $F$  is analytic with  $|F| \leq C_b R^{-\kappa-1/2}$  by the Neumann series and (16). Disjoint supports give

$$(\partial_1 \cdots \partial_m F)(0) = i^m (-1)^{m-1} \sum_{\sigma \in \mathfrak{S}_m} \text{tr}(w_{\sigma(1)} L w_{\sigma(2)} L \cdots L w_{\sigma(m)} S). \quad (18)$$

For  $m = 1$  the trace is  $\text{tr}(w_1 S)$ . No multiplier carries two distinct derivatives. The sum for  $m = 2$  consists of two equal traces. For  $m = 3$  it is twice the sum over the three choices of the middle interval, by symmetry.

If the expression in (18) times  $R^{\kappa+1/2}$  has a nonzero limit, form the alternating sum of  $F$  at the  $2^m$  corners with each parameter 0 or  $h_0$ . It is  $h_0^m$  times (18) plus  $O_b(h_0^{m+1} R^{-\kappa-1/2})$  by the uniform analytic bound. Choose  $h_0 > 0$  sufficiently small, fixed before  $R$  increases. Some corner has  $|F| \gtrsim_b R^{-\kappa-1/2}$ . By (17) this proves the required lower bound, using a real or imaginary part if desired.

**Why smooth windows suffice.** The variance control concerns only the denominator  $D$ . Derivatives are taken on its quotient  $F$ , so the growing expected number of particles inside each window causes no loss.

<!-- page 12 -->

## Why three intervals suffice

Set  $q_s = R^{1/4}Q(Rs)$  and  $p_s = R^{-1/4}H(Rs)$ . In integrals on fixed compact subintervals of  $(1, \infty)$ , (4) and (14) give the weak limits

$$q_s^2 \longrightarrow \frac{s^{-1/2}}{2\pi}, \qquad p_s^2 \longrightarrow \frac{s^{1/2}}{2\pi}, \qquad q_sp_s \longrightarrow 0.$$

Indeed the phases have no stationary point there after rescaling. Products in distinct integration variables have the product limits by boundedness and approximation by separated continuous functions. Between separated supports,

$$RL(Rs, Rt) = (q_s p_t - p_s q_t) / (t - s).$$

Use (16) to retain only the first nonzero weight in (18). The trace error is  $O_b(R^{-\kappa-1})$  because the other operators are bounded. The leading  $S(Rs, Rt)$  scales as  $R^{-\kappa-3/2}$ . The  $m$  integrations and  $m - 1$  factors of  $L$  then leave  $R^{-\kappa-1/2}$ .

## One or two intervals

At integer weight  $\kappa = n$ , put  $a = a_n$ ,  $d' = d_{n-1}$ , taking  $d' = 0$  for  $n = 0$ . After scaling, the kernel for  $S$  is  $aW_n(s, t)p_sp_t + d'W_{n-1}(s, t)q_sq_t$ . Its averaged diagonal is

$$\frac{(n+1)a + nd'}{2\pi}\, s^{-n-3/2}.$$

This works unless  $(n+1)a+nd'=0$ . At weight  $n+1/2$ , the scaled kernel is  $-c_n W_n(s, t)(p_s q_t + q_s p_t)$ . Multiplying by  $RL(Rt, Rs)$  and averaging gives  $-c_n W_n(s, t)/((2\pi)^2 \sqrt{st})$ . This is nonzero with constant sign.

## Three intervals in the remaining integer case

Now  $n \geq 1$  and  $d' \neq a$ . With  $v$  the middle variable in the trace and  $s, t$  the others, the scaled product  $S(s, t)L(t, v)L(v, s)$  after averaging and removing the common factor  $1/((2\pi)^3\sqrt{stv})$  gives

$$\frac{a s tW_n(s, t) + d' v W_{n-1}(s, t)}{(v - s)(v - t)}.$$

Sum over the three choices of  $v$ . Write  $D = stv$  and  $H_j^*$  for the complete homogeneous polynomial of degree  $j$  in  $1/s, 1/t, 1/v$ , with  $H_{-1}^* = 0$ . The numerator is

$$a(H_n^* - H_{n-1}^*/v) + d'(v^2 H_{n-1}^* - v H_{n-2}^*)/D.$$

The sums of  $1, v, v^2, 1/v$  divided by  $(v - s)(v - t)$  are  $0, 0, 1, 1/D$  by interpolation. The result is  $(d' - a)H_{n-1}^*/D$ , nonzero with constant sign. Integrating against any such nonzero bumps proves the lower bound in all cases.  $\square$ 

<!-- page 13 -->

## Constructing a question at any order

Fix a desired integer  $k \geq 1$  and put  $\kappa = (k - 1)/2$ . On  $A$  form the finite-dimensional space  $V$  spanned by  $l$  and the moment densities on page 9 of weight strictly less than  $\kappa$ . Choose a target density

u(x) =    x x nQ(x)H(x), κ = n + nQ(x) 2 , κ = n, 1 .

All functions are real analytic in the open domain and integrable on A.

## The target is outside the span

A relation holding almost everywhere in  $A$  would extend throughout the open domain by analyticity. At  $+\infty$  a moment density of weight  $w$  is  $O(t^{w-1/2})$  by (14). After division by  $t^{\kappa-1/2}$  the target is, up to  $o(1)$ , either  $\cos^2 \chi(t)/\pi$  or  $\cos \chi(t) \sin \chi(t)/\pi$ . All lower moment densities tend to zero after this normalization. The only additional function  $l(t)$  is asymptotic to a positive constant times  $t^{-1/2}$  or  $t^{1/2}$ . Its normalized contribution would diverge, vanish or converge to a constant. None can give the oscillations of the target. Thus  $u \notin V$ .

## A deterministic sign from an approximation problem

Take a best  $L^1(A, dx)$  approximation  $v_*$  to  $u$  in  $V$ . Existence follows by finite dimensionality and boundedness of any minimizing sequence in  $L^1$ . Define

$$b(x) = \text{sgn}(u(x) - v_*(x)).$$

The zero set has measure zero by analyticity, so any tie rule works. Differentiating the approximation error at  $v_*$  in each direction  $v \in V$  is justified by domination by  $|v|$ . Therefore

$$\int_A bv = 0 \quad (v \in V), \quad \int_A bu = \int_A |u - v_*| > 0.$$
**A consequence for exact independence.** Suppose an event of the position has probability strictly between zero and one under  $P_1$ . Center its indicator to form  $b$ . If the event were independent of the record beyond even one finite cutoff  $R_0 > M$ , it would be independent of every smaller record beyond  $R > R_0$ . This contradicts (2). The result concerns a fixed event. Choosing new events as  $R$  changes is a different problem.

<!-- page 14 -->

## 14 A STRONGER CONSEQUENCE

## Uniform records at every allowed rate

Let  $D = \psi(U)$  be any fixed measurable record of the one position with values in a standard Borel space. All laws on this page are conditional on exactly one point. Write  $\mu$  for the law of  $D$  and  $\pi_R$  for the law of the exterior under this conditioning.

**Corollary 3.** Unless  $D$  is almost surely constant, there is a finite integer  $k \geq 1$  for which

$$d_{\text{TV}}\left(\text{Law}_1(D, Y_R), \mu \otimes \pi_R\right) \asymp R^{-k/2}.$$
For each prescribed  $k$ , one can choose  $\psi$  so that  $D$  is uniform on  $[0, 1]$  and the displayed rate holds. Thus even the joint record of all binary digits can have that rate.

## Proof of the classification

For each moment density u from page 9, define the finite signed measure

$$\tau_u = \psi_{\#}(u(x) dx) - \left( \int_A u(x) dx \right) \mu,$$

where  $\psi_{\#}$  denotes the image measure. Let  $\kappa$  be the least weight where some  $\tau_u \neq 0$ . Such a weight exists. Otherwise every centered event indicator of  $D$  would have all moments zero, contrary to page 9 for an event with probability in  $(0, 1)$ .

Choose an event that detects such a  $\tau_u$ . Its centered indicator has first weight  $\kappa$  and gives the lower bound by (2). For the joint upper bound, use (11) before integrating over the location. The joint difference on any truncated exterior equals

$$-\frac{1}{Z} \int_A (\delta_{\psi(x)} - \mu) \otimes \mathcal{D}'_{L_B} [L_{Bx} L_{xB}] dx.$$

Expand the two factors as on page 10. For each term the record factor integrates to  $\tau_u$ . The error has the same variation bound as in (16), because  $\|\delta_{\psi(x)} - \mu\|_{\text{var}} \leq 2$  and the integrated rank-one norms are bounded by Cauchy–Schwarz in  $x$  and (5). This argument works by testing against arbitrary bounded functions of the joint record. Exhaust the exterior to conclude.

## Construction of a uniform record

Use the fair sign on page 13 as the first digit. In each half repeat the same minimization on that subset, with the same target and constraints. At every finite stage the cells have positive Lebesgue measure. A nontrivial analytic relation cannot hold on such a set, so the proof on page 13 still works. This gives equiprobable binary strings of every length. Every lower-weight density integrates on each cell to its total integral times the cell probability. Passing from dyadic intervals to Borel sets makes all lower  $\tau_u$  zero. The target remains detectable by the first digit. The binary expansion defines the desired uniform record.  $\square$ 

<!-- page 15 -->

## 15 COMPUTATION

# Two checks of the cancellation mechanism

The accompanying `check_response.py` uses NumPy and SciPy. For  $\nu = 1/2$  change to phase  $s = \sqrt{x}$ . The transformed kernel is

$$\frac{\sin(s-t)}{\pi(s-t)} - \frac{\sin(s+t)}{\pi(s+t)}.$$

All results here are finite quadrature checks. They neither measure total variation nor certify a continuum limit.

## A stationary one-point probability

For the head  $(0, a]$  solve  $\partial_\delta P_\delta(N = 1) = 0$  by a scalar root search. Gauss–Legendre quadrature gives  $a = 3.8780980233$ ,  $(p_0, p_1) = (0.09393221, 0.82334853)$  and responses  $(-0.5378260, \approx 0)$ . On  $(r, 2r]$  let  $G = \exp(\frac{i}{2} \sum_t \sin^2(\pi(t/r - 1)))$ . Write  $C_j = \text{Cov}(\mathbf{1}_{\{N=j\}}, G)$  and  $\hat{C}_0$  for the leading term from (1).

| $r$ | $ C_0 $         | $ C_0 - \hat{C}_0 $ | $ C_1 $         | $r^2 C_1 $ |
|-----|-----------------|---------------------|-----------------|------------|
| 20  | $9.911 10^{-4}$ | $1.584 10^{-5}$     | $9.890 10^{-6}$ | 0.003956   |
| 40  | $4.888 10^{-4}$ | $2.310 10^{-6}$     | $2.144 10^{-6}$ | 0.003431   |
| 80  | $2.437 10^{-4}$ | $4.263 10^{-7}$     | $5.116 10^{-7}$ | 0.003274   |
| 160 | $1.218 10^{-4}$ | $9.488 10^{-8}$     | $1.264 10^{-7}$ | 0.003236   |
| 320 | $6.087 10^{-5}$ | $2.294 10^{-8}$     | $3.150 10^{-8}$ | 0.003226   |

The full covariance comes from the Schur complement with the actual cross block. The prediction uses its rank-one approximation. Refining 52 head nodes to 76 and  $60 + r$  far nodes by a factor of 1.5 changed the complex covariances and predictions by less than  $2 10^{-14}$ . A separate eight-site check of (7) enumerated 256 words with maximum absolute residual below  $10^{-16}$ .

## A three-interval test of the lower bound

For  $a = 4$  use windows in  $s/r$  of width 0.30 starting at 1, 1.5, 2, with sine-squared weights. Use real scores obtained by  $L^2$  projection away from the lower constraints, normalized in phase coordinates. The third score also cancels  $2a_1 + d_0$ . The table gives the real traces in (18) divided by  $Z$ , counting reversed paths once, for three different scores. Here  $R = r^2$ .

| $r$ | $r T_1$   | $r^2 T_2$    | $r^3 T_3$        |
|-----|-----------|--------------|------------------|
| 80  | 0.0232504 | -0.000256765 | -6.657 $10^{-8}$ |
| 160 | 0.0232529 | -0.000257072 | -7.164 $10^{-8}$ |
| 320 | 0.0232549 | -0.000257187 | -7.292 $10^{-8}$ |
| 640 | 0.0232553 | -0.000257246 | -7.322 $10^{-8}$ |

The third signal is small. Increasing both quadrature sizes changed the scaled third column of traces by less than  $2 10^{-6}$  in relative terms in this run. These examples use real scores. Page 13 gives a proof for binary questions.

<!-- page 16 -->

## 16 COMPUTATION

## A delayed sign change at the soft edge

The preceding calculation can be checked against numbers predicted from the head alone. Write  $w_i$  for the three windows as functions of the scaled spectral argument  $t/R$ . Define  $I_i = (2\pi)^{-1} \int w_i(s) s^{-3/2} ds$ . For the three different scores of page 15, the limiting constants computed from page 12 are

$$\lim_{R \rightarrow \infty} \left( \sqrt{R} T_1, R T_2, R^{3/2} T_3 \right) = \frac{1}{Z} \left( I_1 a_0, -I_1 I_2 c_0, I_1 I_2 I_3 (d_0 - a_1) \right).$$

Each moment on the right is evaluated for its own score. In the third entry  $2a_1 + d_0 = 0$ . In the Bessel example on page 15 the three limits are 0.02325536,  $-0.0002572651$  and  $-7.33168\,10^{-8}$ . The last row of the numerical table differs from these predictions by approximately 0.00032%, 0.0073% and 0.135%, respectively.

## Independent Airy calculation

Take  $M = 1$ . For numerical integration truncate the head to  $[-12, 1]$ . Use the reflected Airy functions in (3) and three windows of width 0.004 in  $t/R$  starting at 1, 1.5, 2. On each interval use one sine-squared arch. In Lebesgue  $L^2$  take the normalized residuals of  $Q^2$  against  $l$ ,  $QH$  against  $l, Q^2$ ,  $xQ^2$  against  $l, Q^2, QH, 2xQ^2 + H^2$ .

The probes use the full cross kernels calculated from  $K$  and  $T = (I - K_A)^{-1}$ . The prediction uses only moments of the three scores and the window integrals. Entries below are ratios of measured scaled traces to the predicted limits.

| $R$   | One interval | Two intervals | Three intervals |
|-------|----------------------------|--------|-----------------|
| 128   | 0.9572                     | 0.9775 | −5.4443         |
| 256   | 0.9966                     | 0.9646 | −1.7080         |
| 512   | 0.9976                     | 0.9847 | −0.2943         |
| 1024  | 0.9988                     | 0.9922 | 0.3460          |
| 2048  | 0.9994                     | 0.9961 | 0.6715          |
| 4096  | 0.9997                     | 0.9981 | 0.8354          |
| 8192  | 0.9999                     | 0.9990 | 0.9176          |
| 16384 | 0.9999                     | 0.9995 | 0.9588          |
| 32768 | 1.0000                     | 0.9998 | 0.9794          |
| 65536 | 1.0000                     | 0.9999 | 0.9897          |

The predicted three-interval limit is approximately  $-4.62708\,10^{-16}$  in this normalization. The scaled trace at  $R = 2048$  is  $-3.10714\,10^{-16}$ . The discrepancy is still about 33%. The sign changed between 512 and 1024. At 65536 the relative error is about 1.03%.

Numerical method. From 2048 onward we integrate in panels of at most six phase radians and expand $1/(u-t)$ between separated windows around the first midpoint. The geometric ratio is below 0.0041. Seven terms avoid forming dense far matrices. At 2048 both methods agree within $10^{-6}$ relatively. Increasing to nine terms and refining the quadrature changed ratios by less than $2\,10^{-6}$. These are numerical checks, with no rigorous error certificate.

<!-- page 17 -->

## Quantitative transfer under a change of law

This appendix addresses the limitation on page 30 of the companion draft [12]. It is independent of Theorem 2. Use the Laguerre variable  $y = x/4$  and the ordinary Bessel law  $P_0$  of order  $\nu > -1$  for an increasing list  $y$ . Let a new law on  $y$  have density  $F$  relative to  $P_0$ . Restore a fixed number  $m$  of additional points  $0 < w_1 < \cdots < w_m < y_1$  with any conditional law. Write  $N(L)$  for the resulting count up to  $L$  and  $N_0(L)$  for the ordinary count. Denote the record in  $W \subset (L, \infty)$  by  $Y_W$  under either law.

**Theorem 4.** Suppose  $p > 1$ ,  $F \in L^p(P_0)$ , and for each  $T \geq 1$  some  $F_T$  measurable from  $y \cap (0, T]$  satisfies  $\|F - F_T\|_p \leq CT^{-1/2}$ . Then

$$\sup_W d_{\text{TV}} \left( \text{Law}(N(L), Y_W), \text{Law}_0(N_0(L) + m, Y_W) \right) = O_p(L^{-(1-1/p)/2}). \quad (19)$$

The subscript on the bound indicates dependence on p. All sets W here are deterministic Borel sets.

## Proof by successive scales

Set  $\gamma = 1 - 1/p$ . For  $T \leq L/2$  let  $\sigma$  be the ordinary joint law of the head through  $T$  and the exterior beyond  $L$ , minus the product law. By Theorem 1,  $\|\sigma\|_{\text{var}} \lesssim \sqrt{T/L}$ . The head marginal of  $|\sigma|$  is at most twice the ordinary head marginal. Hence for any head function  $V$ ,

$$\sup_{|G| \leq 1} |\text{Cov}_0(V, G(Y_{(L, \infty)}))| \leq \int |V| d|\sigma| \leq 2^{1/p} \|V\|_p \|\sigma\|_{\text{var}}^\gamma.$$
Expand  $F$  as  $F_1$  plus the differences  $F_{2j} - F_{2j-1}$  through the largest  $2^j \leq L/2$ , plus the remainder. Each difference costs  $O(2^{-j/2}(2^j/L)^{\gamma/2})$  in this covariance bound. The sum is  $O_p(L^{-\gamma/2})$  by a geometric series. The remainder costs  $O(L^{-1/2})$ . Since  $\mathbb{E}_0 F = 1$  this controls the entire exterior under the changed law.

Bessel number rigidity [7] makes  $N_0(L)$  a measurable function of the full exterior, with the same version under the absolutely continuous law. Adjoin that function plus  $m$  before restricting the record. Restoring the actual points makes no difference unless  $y_1 > L$ , whose probability is exponentially small in  $\sqrt{L}$  under  $P_0$  by the count determinant and (4), hence also under the density  $F$  by Hölder. This proves (19).  $\square$ 

**Rigidity at the open endpoint.** Even if rigidity is stated only for relatively compact intervals, apply it on  $[1/n, L]$  and feed an empty configuration below  $1/n$  to the exterior function. Almost surely the first Bessel point is positive, so for all sufficiently large  $n$  this recovers the desired count from the record above  $L$  alone.

<!-- page 18 -->

## Two families covered by the estimate

We specify limiting laws directly. Their identification with matrix limits uses the separate representation argument in [12, (S16)–(S19)]. Fix  $1 < p < \infty$  and choose an integer  $m$  sufficiently large as detailed below. Take  $\nu = h + 2m > -1$ . On  $0 < w_1 < \cdots < w_m < y_1$  use a density relative to  $dw P_0(dy)$  proportional to

$$J(w, y) = \Delta(w)^2 \prod_{i < m, j \geq 1} (1 - w_i/y_j)^2 \Psi(w, y),$$

where  $\Delta$  denotes the Vandermonde product. Marginalizing  $w$  and normalizing gives  $F$ . Empty products are one.

## Fixed covariance spikes

Fix  $a > -1$ , rank  $r \geq 0$ ,  $h = a - r$  and a positive definite  $r \times r$  matrix  $D$ . Put

$$\Psi(w, y) = \prod_{i=1}^m w_i^h f_{(w,y)}(D), \quad f_z = \text{density of } \sum_i g_i g_i^* / z_i$$

on the real vector space of Hermitian matrices. The  $g_i$  are independent standard complex Gaussian columns. At  $r = 0$  set  $f_z = 1$ . The smoothing estimate on page 19 handles the possibility  $h \leq -1$ .

## A fixed set of singularities

Fix sites  $0 = p_0 < \cdots < p_l = P$  with exponents  $\alpha_j > -1$  and a fixed allocation of  $k$  ordered points  $z_i$  to the bounded chambers between the sites. Use right-hand coordinates translated by  $P$ . Set  $h = \sum_j \alpha_j + 2k$  and

$$\begin{aligned} W(z) &= \Delta(z)^2 \prod_{i,j} |z_i - p_j|^{\alpha_j}, \\ L_z(u) &= u^{\alpha_l} \prod_{i,j < l} (u + P - p_j)^{\alpha_j} \prod_{i=1}^k (u + P - z_i)^2, \end{aligned}$$

$$\Psi(w, y) = \int W(z) \prod_{i=1}^m L_z(w_i) \prod_{i>1} \frac{L_z(y_j)}{y_j^h} dz.$$

Here  $W$  is integrable on the prescribed chambers. Take  $q = \sum_{j<l} \max(\alpha_j, 0) + 2k$  and choose  $m$  so  $\nu > 3pq - 1$ . All infinite products converge almost surely by reciprocal summability in the tail.

## Local approximations

Choose a fixed  $n_0 > r^2 + 1$  in the spike case and  $n_0 = 1$  otherwise. Set  $F_T = 0$  if fewer than  $n_0$  points lie through  $T$ . Otherwise discard every  $y_j > T$  from all factors, including the Gaussian sum, integrate over  $w$ , and divide by the original normalizing constant. This gives a function of the head alone.

<!-- page 19 -->

## Why the local approximations converge

For fixed  $n_0$ ,  $P_0(y_{n_0} > t) \leq Ce^{-c\sqrt{t}}$  for  $t \geq 1$ . Indeed apply Markov to  $e^{-N_0(t)}$  and use  $\det(I - (1 - e^{-1})K) \leq e^{-(1-e^{-1})\text{tr } K}$  on the head. Put  $U_T = \sum_{y_j > T} 1/y_j$ . For each finite  $s \geq 1$ ,

$$\|U_T\|_s = O_s(T^{-1/2}).$$

The positive multiplier determinant and  $\det(I + D) \leq e^{\text{tr} D}$  for  $D \geq 0$  bound  $\mathbb{E}_0 \exp(\sqrt{T}U_T)$  by  $\exp(\int_T^\infty (e^{\sqrt{T}/u} - 1)K_0(u, u) du) = O(1)$ , where  $K_0$  is the kernel in  $y$  units. Use (4) and monotone truncation. Removing the cross product over  $y_j > T$  costs at most  $2my_1U_T$  in absolute error since every factor is in  $[0, 1]$ .

## Singularities

The full and truncated products over the  $y_j$  in  $\Psi$  are bounded by  $Z_q = \prod_j (1 + C/y_j)^q$ . For  $C$  sufficiently large their absolute difference is at most  $C'Z_q U_T$ , by subtracting logarithms and using the derivative of the exponential. The same determinant bound gives  $\mathbb{E}_0 Z_q^{3p} < \infty$ , since near zero  $K_0(u, u) = O(u^\nu)$  and  $\nu > 3pq - 1$ . The factors  $L_z(w)$  are bounded by  $Cw^{\alpha_1}(1 + w)^C$ . Integrating in  $z, w$  thus bounds the marginal by  $C(1 + y_1)^C Z_q$ , and its truncation error on  $y_{n_0} \leq T$  by the same bound times  $CU_T$ . Hölder with three factors gives the required  $L^p$  rate.

## Spikes

For  $r > 0$ , put  $D_0 = r^2$ . The characteristic function of the sum from  $y_1, \dots, y_{n_0}$  has modulus at a Hermitian argument  $V$  bounded by

$$(1 + \|V\|_{\text{HS}}^2/y_{n_0}^2)^{-n_0/2}.$$

Indeed each Gaussian column gives  $\prod_j (1 + \lambda_j(V)^2/y_i^2)^{-1/2}$ . Fourier inversion bounds the density and its gradient by  $C(1 + y_{n_0})^{D_0+1}$ . Convolution preserves these bounds. Omitting the tail costs this bound times  $CU_T$  by its expected trace. All densities vanish outside the positive semidefinite cone.

After including the  $w$  terms, evaluation at  $D$  requires  $\|g_i\|^2 \leq w_i \operatorname{tr} D$  for all  $i \leq m$ . This adds a factor at most  $C \prod_i \min(1, w_i^r)$  to both bounds. At zero the resulting powers are  $w_i^a$ , integrable. Integrating leaves a polynomial in  $1 + y_{n_0}$ , times  $U_T$  for the error. In both models the omitted event  $y_{n_0} > T$  costs exponentially little by Hölder. Normalizers are finite and positive. For spikes, finitely many columns have a positive Gram density in the cone interior by the full-rank submersion, and the independent remaining trace can be arbitrarily small with positive probability by summability.

<!-- page 20 -->

# Transferring the sharp constants

Write  $\mathcal{R}$  for minimum mean squared error,  $p_{\text{hit}}$  for optimal exact-count success and  $I$  for mutual information in bits. Compare the experiments in (19) with  $p \geq 2$ . Write  $\delta_L = L^{-(1-1/p)/2}$ . Then uniformly in  $W$ ,

$$\begin{aligned} |p_{\text{hit}} - p_{\text{hit},0}| &= O(\delta_L), \\ |I - I_0| &= O(\delta_L \log L), \\ |\mathcal{R} - \mathcal{R}_0| &= O(\delta_L \log^2 L). \end{aligned} \quad (20)$$

A known integer shift of the target does not change these optima. The first inequality follows from bounded loss. For the second, couple the joint laws with mismatch probability  $\eta = O(\delta_L)$ . The two integer targets have means  $O(\sqrt{L})$  by Hölder, the ordinary second moment, and the fixed number of restored points. Conditioning on the mismatch flag changes each conditional entropy by at most its binary entropy. On agreement the conditional laws coincide. On mismatch each entropy is at most  $\log_2(e(1 + C\sqrt{L}/\eta))$  by the geometric maximum-entropy bound. Weight this by  $\eta$  and apply also to the marginal entropies.

For squared loss clip the targets to distance  $C_1 \log L$  from  $\mathbb{E}_0 N_0(L) + m$ . The ordinary count is a Bernoulli sum [3] with variance  $O(\log L)$  by page 21. Bernstein's bound gives tails at deviation  $t$  of at most  $2 \exp(-ct^2/(\log L + t))$ . Under the tilt use Cauchy–Schwarz and allow a shift of at most  $m$ . Integrating these bounds makes the  $L^2$  clipping error smaller than  $L^{-3}$  for  $C_1$  large. Optimal root risk changes by at most that error, by the triangle inequality. The clipped problems have bounded actions in the clipping interval and squared loss  $O(\log^2 L)$ , proving (20).

### Corollary 5 The information curve

Use phase  $s = 2\sqrt{y}$ , cutoff  $\rho = 2\sqrt{L}$ , and observe the shell  $\rho < s \leq \rho + \rho^\alpha$ ,  $0 < \alpha < 1$  fixed. For either represented family on page 18 with  $p \geq 2$ , put  $S = (2\pi^2)^{-1} \log \rho$ . Then

$$\mathcal{R} \sim (1 - \alpha)S, \quad p_{\text{hit}} \sim \frac{1}{\sqrt{2\pi(1 - \alpha)S}}, \quad I \longrightarrow -\frac{1}{2} \log_2(1 - \alpha). \quad (21)$$

Here  $\log$  denotes the natural logarithm. In particular  $\alpha = 3/4$  gives one bit. The proof follows from (20) and the ordinary argument on pages 21–22. It uses fixed perturbation parameters throughout. This is a statement about the hidden count, distinct from the binary position problem in Theorem 2.

<!-- page 21 -->

## 21 ORDINARY REFERENCE

## The variance that the record cannot remove

For completeness we give the ordinary argument adapted from [12]. Work in phase  $s = \sqrt{x}$ .

Write  $\mathcal{A} = (0, \rho]$ ,  $W = (\rho, \rho + w]$ ,  $w = \rho^\alpha$ , and  $\mathcal{U} = (\rho + w, \infty)$ . The ordinary phase kernel  $\mathcal{K}$  includes the square roots of both Jacobians. Put  $B_w = \int_{\mathcal{A} \times \mathcal{U}} |\mathcal{K}|^2$ . Projection gives  $\text{Var}_0 N_0 = B_0$ . We need

$$B_w = (2\pi^2)^{-1} \log(\rho/(1+w)) + O(1), \quad B_w \leq \mathbb{E}_0 V \leq B_w + O(1), \quad (22)$$
where  $V = \text{Var}_0(N_0 \mid Y_W)$ .

## Phase estimates

For  $t \geq s \geq 1$  the Bessel formulas on page 3 give  $|\mathcal{K}(s, t)| \leq C/(1 + t - s)$  by the envelope on page 7 with the Jacobians and the bounded phase diagonal. For  $s, t$  comparable and  $t - s \geq 1$  they give

$$\mathcal{K}(s, t) = \frac{\sin(t - s)}{\pi(t - s)} + O(1/s).$$

Indeed the leading two cosines and sines give also  $\sin(t + s - \nu \pi - \pi/2)/(\pi(t + s))$ , and the fixed-order Bessel remainders in (4) are  $O(1/s)$  inside the parentheses in phase. The head  $s < 1$  costs bounded trace. For  $1 \leq z = t - s < \rho/2$  the available length in  $s$  is  $(z - w)_+$ . The squared-kernel error contributes at most  $C f_1^{\rho/2} z(1/(\rho z) + 1/\rho^2) dz = O(1)$ . Smaller or larger displacements cost  $O(1)$  by the envelope. Thus

$$B_w = \frac{1}{\pi^2} \int_1^{\rho/2} (z - w) + \frac{\sin^2 z}{z^2} dz + O(1),$$

giving (22)’s first formula, including w = 0.

## A predictor and its error

Take a weight equal to one on A, zero on U, and decreasing linearly between them. Estimate N0 by the expected total weighted sum minus the observed weighted sum. Its risk is the variance of the total weighted sum. In the projection formula (9) the two regions A, U contribute exactly Bw. For pairs touching the shell and with both variables above 1, each shell coordinate contributes at most

$$C \int_0^\infty \min(1, z^2/w^2)(1+z)^{-2} dz = O(1/w).$$

The head contributes O(1). Integrating over the shell proves the upper risk bound. A matching lower bound, including a probability estimate, follows next.

<!-- page 22 -->

## 22 ORDINARY REFERENCE

## From conditional variance to information

Restrict the ordinary kernel to  $\mathcal{A} \cup W$ , calling it  $D$ . Dilate to the projection with diagonal blocks  $D, I - D$  and both off-diagonal blocks  $\sqrt{D(I - D)}$  on an auxiliary copy  $G$ . Its block  $T$  from  $G$  to  $\mathcal{A}$  satisfies  $\|T\|_{\text{HS}}^2 = B_w$  by projection of the original full kernel. Write  $B = B_w$ .

## Control of the lower tail

First work with finitely many sites. Reveal  $W$  site by site. When the current kernel has first row  $(p, v^*)$  and remaining block  $D'$ , conditioning gives  $D' - vv^*/p$  on presence,  $D' + vv^*/(1-p)$  on absence, omitting zero-probability branches. Its compression to  $\mathcal{A} \cup G$  is therefore a matrix martingale with rank-one or zero increments. Write  $Q_0, Q$  for its initial and final values. With  $F$  Hermitian,

$$\text{Var}(\text{tr } FQ) = \mathbb{E} \text{tr}(FQ FQ) - \text{tr}(FQ_0 FQ_0) \leq \text{tr } F^2.$$

Indeed for rank-one increments  $J$ ,  $(\text{tr } FJ)^2 = \text{tr}(FJ FJ)$ , and cross terms vanish by martingale-orthogonality. Take  $F$  with zero diagonal blocks and off-diagonal blocks  $T/2, T^*/2$ . Then  $Z' = \text{tr } FQ$  has mean  $B$ , variance at most  $B/2$  and  $(Z')^2 \leq B \|Q_{AG}\|_{\text{HS}}^2 \leq BV$  by contraction.

Thus  $\mathbb{E}V \geq B$  and

$$P_0\{V < (1 - \eta)^2 B\} \leq 1/(2\eta^2 B). \quad (23)$$

Use the finite cells on page 4 for continuous records. Joint variation convergence gives mean variation convergence of posteriors under the limiting record law, by inserting the approximating conditional kernel with the limiting marginal. Conditional first two moments converge in probability by truncation and uniform exponential moments of counts. Also $B$ converges by trace-norm convergence. Pass (23) using the open event. Almost every posterior is a subsequential limit of Bernoulli sums with its first two moments.

## Local probabilities and entropy

For Bernoulli sums of variance  $v \rightarrow \infty$  the masses satisfy  $\sqrt{v}p_j = \phi((j - \mu)/\sqrt{v}) + o(1)$  uniformly, with  $\phi$  the normal density. At scaled frequency  $t$  the centered log characteristic function is  $-t^2/2 + O(|t|^3/\sqrt{v})$  for bounded  $t$ , and the modulus is at most  $e^{-2t^2/\pi^2}$  up to  $\pi\sqrt{v}$ . Fourier inversion proves the claim, also for the indicated limits. Entropy is  $\frac{1}{2} \log_2(2\pi ev) + o(1)$  by the Gaussian upper bound after adding uniform unit noise, and for the lower bound summing  $-p_j \log_2(\sqrt{v}p_j)$  on growing central ranges after taking the limit on each fixed range. Omitted terms are eventually nonnegative.

With  $\eta = B^{-1/8}$  the exceptional probability in (23) is  $O(B^{-3/4})$  and  $V/B \rightarrow 1$  in probability by (22). The local estimate gives mean maximal mass  $\sim 1/\sqrt{2\pi B}$ . The entropy lower bound off the exception and Jensen's upper bound give conditional entropy  $\frac{1}{2} \log_2(2\pi eB) + o(1)$ . Subtract from marginal entropy to obtain (21).

<!-- page 23 -->

## 23 CONTEXT

## Prior work and tests for the proposed result

The kernel formulas, resolvent method and conditioning identities have substantial precedents [1–6]. Bufetov proves rigidity for these processes [7] and relates Bessel Palm laws to shifts of the index [8]. Bornemann obtains a first correction to independence for the two extreme GUE eigenvalues [9]. Poinas studies mixing of point processes [10]. Work on distances between fermionic states and determinantal laws is also relevant [11].

The main claims for priority review are the uniform signed expansion (1) with an infinite exterior and the full classification (2), including the three-interval lower bound and realization of every exponent. The literature comparison here is selective. The proof does not rely on an absence of earlier results.

## Where to scrutinize the argument

The most sensitive steps are the passage from coefficients to variation in (5), the exact conditional signed measure (12), and the survival of the three-interval sum on page 12. All three are given with proofs. Does the classification extend to two or more unknown positions? The rank-one affinity used in (12) is specific to one position.

## Sources

[1] C. A. Tracy and H. Widom. Level-Spacing Distributions and the Bessel Kernel. arXiv hepth/9304063. [2] C. A. Tracy and H. Widom. Level-Spacing Distributions and the Airy Kernel. arXiv hepth/9211141. [3] J. B. Hough, M. Krishnapur, Y. Peres and B. Virág. Determinantal Processes and Independence. arXiv math/0503110. [4] NIST Digital Library of Mathematical Functions. §9.7, Airy asymptotics and §10.17, Bessel asymptotics. [5] C. A. Tracy and H. Widom. Fredholm Determinants, Differential Equations and Matrix Models. Commun. Math. Phys. 163 (1994), 33–72. [6] S. M. Nishigaki. Tracy–Widom method for Jánossy density and joint distribution of extremal eigenvalues of random matrices. arXiv 2109.00790. See also T. Claeys and G. Glesner on conditional processes, arXiv 2112.10642. [7] A. I. Bufetov. Rigidity of Determinantal Point Processes with the Airy, the Bessel and the Gamma Kernel. arXiv 1506.07581. [8] A. I. Bufetov. A Palm hierarchy for determinantal point processes with the Bessel kernel. Proc. Steklov Inst. Math. 297 (2017), 90–97. [9] F. Bornemann. Asymptotic Independence of the Extreme Eigenvalues of GUE. arXiv 0902.3870. [10] A. Poinas. A bound of the β-mixing coefficient for point processes in terms of their intensity functions. arXiv 1806.05910. [11] C. Boccato, F. Pieroni and D. Trevisan. On distances among Slater Determinant States and Determinantal Point Processes. arXiv 2504.08971. See also L. Bittel et al., arXiv 2409.17953. [12] Spectral Observation. Companion research draft, 14 December 2026, especially pp. 11–14, 19–22, 25–26 and 30. Theorems 1 and 2 here are independent of this draft.

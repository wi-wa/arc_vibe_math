<!-- page 1 -->

# The Tate conjecture for divisors in positive characteristic

OpenAI · December 19, 2026 · [PDF](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf) · [LaTeX source](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build)

## Abstract

We prove the Tate conjecture for divisors on smooth proper varieties over finitely generated fields of positive characteristic. Over finite fields the result holds integrally at every invertible prime. We deduce the full Birch and Swinnerton-Dyer formula and finiteness of the Tate–Shafarevich group for all abelian varieties over global function fields.

## 1. Introduction

### 1.1. The Tate conjecture

Let $p$ be prime. We prove the Tate conjecture [72, Conjecture 1] for divisors on smooth proper varieties over finitely generated fields of characteristic $p$.

**Main Theorem.** Let $Y$ be a smooth proper variety of any dimension over a finitely generated field $K$ of characteristic $p>0$. For every prime $\ell\ne p$ the divisor cycle map

$$
c_1\colon\operatorname{Pic}(Y)\otimes_\mathbb{Z}\mathbb{Q}_\ell\longrightarrow
 H^2_{\mathrm{\acute et}}(Y_{\bar K},\mathbb{Q}_\ell(1))^{\operatorname{Gal}(\bar K/K)}
$$

is surjective. If $K$ is finite, it is also surjective with $\mathbb{Z}_\ell$ in place of $\mathbb{Q}_\ell$.

Now suppose that $K$ is a global function field of characteristic $p$. We prove the Birch and Swinnerton-Dyer conjecture for every abelian variety $A/K$, in Tate's formulation [74, §4, p. 425]. The Tate–Shafarevich group $\text{Ш}(A/K)$ is finite and

$$
\operatorname{ord}_{s=1}L(A,s)=\operatorname{rk} A(K).
$$

For the leading coefficient at $s=1$, see Section 1.2.

We deduce both results from the following theorem on surfaces over finite fields.

**Theorem 1.1 (Surfaces over finite fields).** Let $S$ be a smooth projective surface over a finite field $k_0$, not necessarily geometrically connected. For every prime $\ell$ invertible in $k_0$, the cycle map $c_1$ sends $\operatorname{Pic}(S)\otimes_\mathbb{Z}\mathbb{Q}_\ell$ onto the geometric Frobenius invariants in $H^2_{\mathrm{\acute et}}(S_{\overline{k_0}},\mathbb{Q}_\ell(1))$. We also have $-\operatorname{ord}_{s=1}\zeta(S,s)=\rho_S$, where $\rho_S$ is the rank of the image of $\operatorname{Pic}(S)$ in $\operatorname{NS}(S_{\overline{k_0}})$.

### Previous work

Tate formulated both assertions of Theorem 1.1 [71, Conjectures 4.2 and 4.3, p. 294] and related them in [74, §5, Theorem 5.2(ii)–(iv), p. 436]. Over finite fields, A. J. de Jong reduced the rational Tate conjecture for divisors on smooth projective varieties to the case of surfaces. Morrow [55, §4, Theorem 4.3] simplified de Jong's proof.

Ambrosi [2, Corollary 1.2.3] reduced the rational assertion of the Main Theorem to precisely the surface case proved in Theorem 1.1. Kahn [38, Proposition 7 and Théorème 8] gave another proof of this reduction. We treat integral coefficients in Section 14.

For products of two smooth projective geometrically connected curves over a finite field, the conjecture follows from Tate's homomorphism theorem for Jacobians [73, Main Theorem].

For K3 surfaces over finite fields of characteristic at least five, see the account of the work of Nygaard, Nygaard–Ogus, Maulik and Charles following Theorem 1 in [49]. Madapusi Pera [49, Theorem 1] proved the conjecture in odd characteristic. In characteristic two see his Appendix A to [42, Theorem A.1 and erratum, p. 1] and the repair of Proposition A.12 by Ito, Ito and Koshikawa [35, Proposition 6.5 and Remark 6.9].

Our use of Brauer classes of growing order has a precedent in the work of Lieblich, Maulik and Snowden [48, Propositions 3.2.8 and 3.5.6] on twisted sheaves on K3 surfaces. Charles [11, Theorem 1.3 and §4] developed this approach into another proof in characteristic at least five.

Birch and Swinnerton-Dyer [6] formulated their conjecture for elliptic curves over $\mathbb{Q}$. For the classical deduction of finiteness of $\text{Ш}(A/K)$ over global function fields from Theorem 1.1, see Geisser [24, Corollary 5.4]. Kato and Trihan [39, p. 541] state the rank and leading coefficient formulas assuming finiteness of one primary part of $\text{Ш}(A/K)$.

<!-- page 2 -->

### 1.2. The Birch and Swinnerton-Dyer conjecture

Let $K$ be a global function field of characteristic $p$ with field of constants $\mathbb{F}_q$. Write $K=\mathbb{F}_q(B)$, where $B$ is a smooth projective geometrically connected curve over $\mathbb{F}_q$. Let $A/K$ be an abelian variety and put $r=\operatorname{rk} A(K)$. Write $|B|$ for the set of closed points of $B$. Fix a prime $\ell\ne p$ and put

$$
P_v(T)=\det(1-T\Phi_v\mid H^1_{\mathrm{\acute et}}(A_{\bar K},\mathbb{Q}_\ell)^{I_v}),
 \qquad L(A,s)=\prod_{v\in |B|} P_v(q_v^{-s})^{-1}.
$$

Here $q_v=\#\kappa(v)$, $I_v$ is inertia and $\Phi_v$ is geometric Frobenius at $v$. We include the places of bad reduction and take the rational continuation in $q^{-s}$ given by curve cohomology (Lemma 13.12, cf. [25, §§2, 4]). At good reduction $P_v(1)$ counts the points of the reduced abelian variety over $\kappa(v)$. With $K_v$ the completion at $v$, put

$$
\text{Ш}(A/K)=\ker\left(H^1(K,A)\longrightarrow\prod_{v\in|B|} H^1(K_v,A)\right).
$$

Let $\mathcal{A}/B$ be the Néron model of $A$, and put $c_v=\#\pi_0(\mathcal{A}_v)(\kappa(v))$. Thus $c_v=1$ at every place of good reduction. Write $\chi(B,\operatorname{Lie}\mathcal{A})$ for the Euler characteristic of its Lie algebra bundle over $\mathbb{F}_q$.

Let $\operatorname{Reg}(A/K)$ be the absolute determinant in integral bases of the bilinear Néron–Tate height for the Poincaré bundle on the free quotients of $A(K)$ and $A^\vee(K)$. We use natural logarithms, giving $v$ weight $\log q_v$, and take the empty determinant to be one.

We use Tate's formulation [74, §1, (A), (B)] with all Euler factors included [25, Conjecture 2.1, Proposition 4.4 and Corollary 4.5].

**Theorem 1.2 (Birch and Swinnerton-Dyer).** For every abelian variety $A$ over a global function field $K$, the group $\text{Ш}(A/K)$ is finite, including its $p$-primary part, and $\operatorname{ord}_{s=1}L(A,s)=r$. Moreover,

$$
\lim_{s\to1}\frac{L(A,s)}{(s-1)^r}
 =
 \frac{\#\text{Ш}(A/K)\,\operatorname{Reg}(A/K)}
      {\#A(K)_{\rm tors}\,\#A^\vee(K)_{\rm tors}}\,
 q^{\chi(B,\operatorname{Lie}\mathcal{A})}\prod_v c_v . \tag{1.1}
$$

The connection with Theorem 1.1 comes from viewing a curve over $K$ as the generic fiber of a surface over $\mathbb{F}_q$. We embed $A$ in the Jacobian of such a curve and use a correspondence on the surface to recover the leading coefficient for $A$ (Section 13).

### 1.3. Sketch of the proof

Our proof uses *arithmetic tensor geometry* [58, §1]. Starting from an arithmetic object that should not exist, we construct a linear algorithm. A lower bound from computational complexity shows that this algorithm is too efficient to exist. For the Tate conjecture the argument has four steps.

1. *Isolate the obstruction to algebraicity.* From a hypothetical nonalgebraic Tate class we obtain Brauer classes of arbitrarily large order.

2. *Turn the obstruction into a saving in linear algebra.* A nonzero Brauer class forces certain spaces of sections to vanish. This lowers the rank of a differential in a complex computing cohomology.

3. *Amplify the saving.* Ranks multiply under tensor products. By a variant of the tensor power trick, a modest drop in rank gives a kernel occupying almost the whole space.

4. *Construct an efficient algorithm.* We could then exchange two messages with so little communication as to contradict a lower bound from computational complexity.

<!-- page 3 -->

We know of no earlier approach to the Tate conjecture that uses a communication lower bound in this way. Philosophically, computational complexity can be viewed as a refinement of the pigeonhole principle. The ordinary pigeonhole principle says you cannot inject a larger set into a smaller one. Complexity theory gives you much subtler ways of saying that one mathematical object cannot be obtained from another with insufficient resources.

This point of view connects seemingly unrelated arithmetic problems. In the direct proof of the $abc$ conjecture [57, §1.6], too many exceptional triples at widely separated heights would let us mark one of $m$ tensor factors at bounded extra cost, in violation of a lower bound growing like $\log m$. In the proof of Schanuel's conjecture [63, §§1.2, 6], arithmetic tensor geometry enters through estimates for periods that bound the mean truncated order of vanishing of a basis of polynomials.

We now sketch in a little more detail how we carry out these four steps in the proof of the Tate conjecture.

**Step 1. From a Tate class to Brauer classes.** For simplicity, we assume in this sketch that the surface $S$ in Theorem 1.1 is geometrically connected. Let $k$ be an algebraic closure of its finite ground field $k_0$.

Suppose a Frobenius-fixed class lies outside the span of divisors on $S$. It also lies outside the span of divisors on $S_k$, since otherwise we could average over their Galois conjugates. Clearing denominators gives a class $\gamma\in H^2_{\mathrm{\acute et}}(S_k,\mathbb{Z}_\ell(1))$ outside the $\mathbb{Q}_\ell$-span of divisors. For $n=\ell^t$ the Kummer sequence $1\to\mu_n\to\mathbb{G}_m\xrightarrow{n}\mathbb{G}_m\to1$ gives

$$
\operatorname{Pic}(S_k)\xrightarrow{n}\operatorname{Pic}(S_k)\xrightarrow{c_1}
 H^2_{\mathrm{\acute et}}(S_k,\mu_n)\longrightarrow\operatorname{Br}(S_k)\xrightarrow{n}\operatorname{Br}(S_k),
$$

where $\operatorname{Br}(S_k)=H^2_{\mathrm{\acute et}}(S_k,\mathbb{G}_m)_{\rm tors}$. Let $b_t$ be the image of $\gamma\bmod\ell^t$ in $\operatorname{Br}(S_k)$. If all $b_t$ vanished, exactness would give compatible preimages in $\operatorname{Pic}(S_k)/\ell^t$, unique at each level. Then $\gamma$ would come from $\varprojlim_t\operatorname{Pic}(S_k)/\ell^t=\operatorname{NS}(S_k)\otimes\mathbb{Z}_\ell$, since $\operatorname{Pic}^0(S_k)$ is $\ell$-divisible. The Néron–Severi group is generated by divisor classes, so the rational image of $\gamma$ would lie in their $\mathbb{Q}_\ell$-span. This contradicts our choice of $\gamma$. Thus $b_t\ne0$ for some $t$.

Let $i$ be the first index with $b_i\ne0$. The map $\mu_{\ell^{t+1}}\to\mu_{\ell^t}$ raises roots to the $\ell$th power, so $\ell b_{t+1}=b_t$. With $b_0=0$ we have $\ell b_i=b_{i-1}=0$. Hence

$$
\ell^{t-i}b_t=b_i\ne0,\qquad \ell^{t-i+1}b_t=0,\qquad
 \operatorname{ord}(b_t)=\ell^{t-i+1}\quad(t\ge i).
$$

In particular, the orders of the $b_t$ tend to infinity.

**Step 2. From a Brauer class to a drop in rank.** We shall detect the vanishing of a Brauer class by studying sections along two curves. For the construction in step 4 we first pass to a smooth projective surface $V$ with a dominant generically finite rational map $V\dashrightarrow S_k$.

Choose two smooth curves on $V$ meeting transversely and blow up all their intersections except one, denoted by $z$. Blow up one further point on each curve away from $z$. On the resulting surface $X$ the strict transforms $H_1,H_2$ meet only at $z$ (Figure 1.1).

![Figure 1.1](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-1.1.png)

**Figure 1.1.** The vertical curve on $X$ contracts to the second crossing on $V$. Its two marked points record the tangent directions there. We omit the other exceptional curves. The dashed arrow is rational.

<!-- page 4 -->

For the blowups $X\to V$ we use a consequence of birational invariance of the Brauer group. Pullback preserves the order of every class in $\operatorname{Br}(V)$, since $\operatorname{Br}(V)$ and $\operatorname{Br}(X)$ both inject into the Brauer group of their common function field [13, Theorem 3.5.4].

Passing from $k(S_k)$ to $k(V)$ can decrease the order of $b_t$, but only by a bounded factor. For the separable part, restriction followed by corestriction multiplies by the degree. The purely inseparable part preserves $\ell$-primary torsion.

By Lemma 3.1 we may choose $\gamma$ orthogonal to all divisor classes. A fixed nonzero multiple of $b_t$ then pulls back over $k(X)$ to a class $\beta_t\in\operatorname{Br}(X)[\ell^t]$ (see (9.2)). Hence by step 1 its order $m_t$ satisfies $c\ell^t\le m_t\le\ell^t$ for some $c>0$ independent of $t$. For $0\le x<m_t$, we call $x$ the *label* of the multiple $x\beta_t$. A *guess* for $x$ is a proposed value $j$ in the same range. By the definition of order,

$$
x=j\quad\Longleftrightarrow\quad (x-j)\beta_t=0.
$$

A divisor class would have zero Brauer image, so every difference would give zero. This is the key point at which we use the fact that we started with a nonalgebraic Tate class.

We use a nonzero Brauer class as an obstruction to gluing a line bundle. Recall that the transition matrices of a vector bundle satisfy $g_{uv}g_{vw}g_{wu}=I$ on triple overlaps. If a Brauer class $\theta$ is represented by a scalar cocycle $(\alpha_{uvw})$, a *$\theta$-twisted vector bundle* has the modified gluing law

$$
g_{uv}g_{vw}g_{wu}=\alpha_{uvw}I .
$$

A *twisted line bundle* is such a bundle of rank one. In this case the $g_{uv}$ are scalars, so the equation exhibits $\alpha$ as a coboundary. In particular, a twisted line bundle can exist on $X$ only if $\theta=0$.

Suppose $j\ne x$. We construct bundles $L_+$ and $L_-$ on $X$ with opposite twists $\theta$ and $-\theta$, where $\theta=a(x-j)\beta_t$ for some $a$ prime to $\ell$. The twist is nonzero on $X$ but becomes trivial on a thickening $D$ of $H_1\cup H_2$. With our choice of trivialization (Definition 3.3), $L_+|_D$ and $L_-|_D$ are ordinary vector bundles. A section on $D$ consists of sections on the two thickened curves that agree on their intersection (Figure 1.2).

![Figure 1.2](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-1.2.png)

**Figure 1.2.** The curves $H_1$ and $H_2$ meet at $z$. In local parameters $u,v$ at $z$ their equations are $v=0$ and $u=0$. Here $D$ is the union of the two shaded first-order neighborhoods. Its equation is $u^2v^2=0$. On the dark overlap, sections must agree modulo $(u^2,v^2)$, so even the coefficient of $uv$ must agree.

For $D$ sufficiently thick, these two restrictions cannot both have nonzero sections. Indeed, suppose $s_+$ and $s_-$ were such sections. The twists cancel in the tensor product, so we obtain a section of an ordinary bundle,

$$
s_+\otimes s_-\in H^0\bigl(D,(L_+\otimes L_-)|_D\bigr).
$$

The key geometric step (Lemma 5.5) is to show that this tensor product is nonzero on $D$ and extends to a map $L_-^\vee\to L_+$ of generic rank one on $X$. Since $X$ is a smooth surface, the double dual of the image would be a line bundle with the nonzero twist $\theta$ of $L_+$. This contradicts the gluing equation in rank one. Hence at least one of $H^0(D,L_+|_D)$ and $H^0(D,L_-|_D)$ vanishes.

<!-- page 5 -->

We turn this loss of sections into a drop in matrix rank. The gluing conditions on the overlap enter the differentials of a complex computing cohomology. To see the sign, consider a complex beginning $C^0\xrightarrow{d^0}C^1\xrightarrow{d^1}C^2$. Writing $h^i=\dim H^i$, we have

$$
\operatorname{rk} d^0=\dim C^0-h^0,\qquad
 \operatorname{rk} d^1=\dim C^1-\dim C^0+h^0-h^1 .
$$

At fixed dimensions a drop in $h^0$ enlarges the image of $d^0$, which $d^1$ must kill. We control $h^1$ so that $h^0-h^1$ drops. To compare a label $x$ with a guess $j$, we extract from $d^1$ a square matrix $T(x,j)$. Its *rank fraction* $\rho(T(x,j))$ is its rank divided by its number of columns. For large $t$ this fraction is at least $1-t^{-10}$ if $j=x$ and at most $1-\delta$ if $j\ne x$, for a fixed $0<\delta<1$.

**Step 3. The tensor power trick.** To derive a contradiction we shall construct an algorithm that exchanges messages with less communication than the lower bound allows. Its basic operation is to add one party's label $x$ to the other's label $y$. On a basis $(f_y)$ indexed by the labels, let $S_j f_y=f_{y+j}$, with addition modulo $m_t$. We can write the desired shift as a sum over all guesses $j$ for $x$,

$$
S_x = \sum_{j=0}^{m_t-1} \mathbf{1}_{\{j=x\}} S_j .
$$

The indicator function singles out the correct guess. We shall weight the shifts by matrices whose *rank fractions* approximate this indicator function. For $j=x$ we need nearly full rank. For $j\ne x$ we need the *sum* of the rank fractions to be small. The bound $(m_t-1)(1-\delta)$ from step 2 grows with $t$.

For each $x,j$ we construct $r$ matrices $T_1,\ldots,T_r$ as in step 2 on disjoint sets of data (Section 2.3) and put $P_j(x)=T_1\otimes\cdots\otimes T_r$. Since ranks and dimensions multiply under tensor products, so do rank fractions. The two bounds of step 2 therefore give

$$
\rho(P_j(x))=\prod_{i=1}^r\rho(T_i)
 \ \begin{cases}
   \ge (1-t^{-10})^r\ge 1-rt^{-10}&\text{if }j=x,\\
   \le (1-\delta)^r&\text{if }j\ne x.
 \end{cases}
$$

Take $r$ of order $t^2$. Then $\rho(P_x(x))$ tends to one, while the sum of the rank fractions for $j\ne x$ is at most $\ell^t(1-\delta)^r$, which tends to zero. Figure 1.3 illustrates this amplification for five possible shifts.

![Figure 1.3](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-1.3.png)

**Figure 1.3.** Adding $3$ modulo five. The bars show the rank fractions of the matrices weighting the five shifts. In this example each factor has full rank for $y\mapsto y+3$ and rank fraction $1/2$ otherwise. The sum for the other four shifts drops from $2$ to $4\cdot(1/2)^5=1/8$.

<!-- page 6 -->

**Step 4. An algorithm for exchanging messages.** With the matrices $P_j(x)$ in place of the scalar coefficients, we get

$$
\sum_{j=0}^{m_t-1} P_j(x)\otimes S_j
      = P_x(x)\otimes S_x+\sum_{j\ne x}P_j(x)\otimes S_j .
$$

Since each $S_j$ is invertible, $\rho(P_j(x)\otimes S_j)=\rho(P_j(x))$. By subadditivity of rank, the rank fraction of the last sum is at most $\sum_{j\ne x}\rho(P_j(x))$, which tends to zero by step 3. We can make $P_x(x)$ invertible by adding a matrix of rank $\dim\ker P_x(x)$. Applying the inverse on the first factor gives $(x,y)\mapsto(x,y+x)$ up to an error of small rank fraction. Three such additions, interspersed with changes of basis, give an approximate exchange of the labels. In Section 2.3 we carry out these operations on whole messages, each consisting of $s^2$ labels with $s$ of order $t^2$.

To explain the efficiency of the algorithm we return to the choice of $V$. We compare $S_k$ with a *Hermitian surface* in $\mathbb{P}^3$, given by $\sum_{i=0}^3 u_i^{a+1}=0$ for a power $a$ of $p$. The name comes from the identity $u^{a+1}=u\bar u$ for the conjugation $\bar u=u^a$ of $\mathbb{F}_{a^2}/\mathbb{F}_a$. These surfaces are smooth and their degrees are unbounded. We can therefore join one by a pencil to a birational projection of $S_k$ with planes added to match the degrees (Figure 1.4).

![Figure 1.4](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-1.4.png)

**Figure 1.4.** Corresponding fibers of the pencil and its alteration. On the left we obtain $X$ by blowing up points on a component $V$ over the projection of $S_k$. The dashed arrow is rational. On the right, $f$ pulls back a line bundle $\mathcal L$ from the Hermitian surface.

The crucial property of the Hermitian surface $W_r$ at the right end of the pencil is that every class in $H^2_{\mathrm{\acute et}}(W_r,\mu_{\ell^t})$ comes from a divisor. Indeed, a purely inseparable parametrization by the plane gives $\operatorname{Br}(W_r)[\ell^t]=0$ (Section 8.1).

After a finite base change we follow our cohomology class modulo $\ell^t$ from one end to the other. On $X$ its Brauer image is $\beta_t$. At the other end the class is pulled back from $W_r$, so its Brauer image vanishes by the Kummer sequence. There we can approximate the gluing matrices by direct sums of small blocks from a short list. Interpolation carries this approximation back to $X$, where we have the drop in rank.

Here the large order of $\beta_t$ is essential. Each label carries $\log_2 m_t=t\log_2\ell+O(1)$ bits. Both the number of different blocks on the list and their sizes grow at most polynomially in $t$. So $O(\log t)$ bits suffice to specify a block and a position in it.

<!-- page 7 -->

For a message of $s^2$ labels the same discrepancy persists. The message carries $s^2\log_2 m_t$ bits, while a block of the combined operator and a position in it take only $o(s^2t)$ bits to specify (Section 2.3). By Lemma 2.12, a bounded number of such operations cannot exchange the messages, even up to an error of small rank fraction. This contradicts our construction and rules out the nonalgebraic Tate class of step 1.

To prove the lower bound for exchanging messages, we use Strassen's theory of the asymptotic spectrum of tensors [66]. This theory allows one to bound the computational complexity of algorithms in linear algebra. Remarkably, related geometric methods [59] give lower bounds for matrix multiplication [62, §1.3] and finite Fourier transforms [60, §2.1], as well as a conditional lower bound for integer multiplication on multitape Turing machines [61, Theorem 1.2 and §7.1].

**Organization of the paper.** Part I proves the lower bound for exchanging messages and constructs the matrices of step 2 from the gluing equations on the two curves. Part II constructs the family of surfaces and uses the comparison with the Hermitian surface to approximate the gluing matrices by small blocks. This completes the proof of the Tate conjecture for surfaces over finite fields. Part III deduces the Birch and Swinnerton-Dyer formula and the Main Theorem.

## Contents

- 1. Introduction (p. 1)

- Part I. Testing sums by matrix rank (p. 8)

- 2. Detecting a sum by matrix rank (p. 8)

- 3. Transition matrices at the intersection of two curves (p. 17)

- 4. Uniform estimates for twisted bundles (p. 22)

- 5. Sections of opposite charge on the cross (p. 25)

- 6. Restriction to Frobenius graphs (p. 29)

- 7. Constructing the square matrix for the rank test (p. 35)

- Part II. The geometric construction and the proof for surfaces (p. 40)

- 8. A semistable model of a pencil of surfaces (p. 40)

- 9. Two curves with ample sum on a component of the special fiber (p. 45)

- 10. Transport of the pointed class and its bundles (p. 48)

- 11. Recovering frames from branch sections (p. 52)

- 12. Interpolation and rounding of divisor coefficients (p. 56)

- Part III. The Birch and Swinnerton-Dyer formula and the Main Theorem (p. 62)

- 13. From divisors to the Birch and Swinnerton-Dyer formula (p. 62)

- 14. Proof of the main theorem and the case of one-cycles (p. 74)

<!-- page 8 -->

## Part I. Testing sums by matrix rank

We first show that simultaneous approximation by small blocks precludes the rank gap of step 2 (Theorem 2.7). We then turn to the gluing equations on the two curves. Assuming the geometric input of Theorem 3.11(i)–(iii), we construct the required rank gap from these equations (Theorem 5.1).

## 2. Detecting a sum by matrix rank

Step 3 of Section 1.3 requires many comparisons of the same label $x$ with the same guess $j$ on disjoint tensor factors. We obtain them by writing the difference of their representatives as a sum in several ways. Each summand determines a tuple of matrices. We use these tuples to build a matrix whose rank distinguishes zero sums from sums outside a prescribed subgroup.

### 2.1. Matrix tuples and rank tests

All vector spaces in this section are finite dimensional over $k=\overline{\mathbb{F}}_p$.

**Definition 2.1 (Rank fraction and rank distance).** For a nonzero finite-dimensional vector space $V$ and $D,D'\in\operatorname{End}(V)$, the *rank fraction* of $D$ is $\rho(D)=\operatorname{rk} D/\dim V$ and its *corank fraction* is $1-\rho(D)$. The *rank distance* between $D$ and $D'$ is $\rho(D-D')$.

Rank fractions multiply under tensor products. For products under composition we have

$$
\rho\Bigl(\prod_i D_i-\prod_i D'_i\Bigr)\le
 \sum_i\rho(D_i-D'_i),\qquad
 1-\rho\Bigl(\prod_iD_i\Bigr)\le\sum_i(1-\rho(D_i)).
$$

The first inequality follows by telescoping and the second by the kernel bound for a composite.

Fix a prime $\ell\ne p$. At level $t$ put $n=\ell^t$ and let $t\to\infty$. A positive size is *small* if it is $\exp(o(t))$.

**Definition 2.2 (Symbols and matrix tuples).** At level $t$ a *symbol* is an element $a\in\mathbb{Z}/n$. Fix a nonzero space $M_t$, called the *memory*. To each symbol $a$ assign a tuple of endomorphisms $u_1(a),\ldots,u_D(a)$ of $M_t$, called its *letters*. Set $u_0(a)=\operatorname{id}_{M_t}$.

All bounds are uniform in the symbols.

**Definition 2.3 (Simultaneous approximation).** The letters *admit simultaneous approximation* if $D$ grows at most polynomially in $t$, $\dim M_t\le\exp(O(t))$, and the following condition holds. At each level there is one list of *templates*, each a tuple of $D$ endomorphisms of a nonzero space. The list length and the maximum dimension on the list are small. For each symbol the tuple of letters lies in the Zariski closure of tuples obtained by

(i) taking a direct sum of templates, with repetitions allowed,

(ii) identifying the sum of their spaces with $M_t$ by a single isomorphism for the whole tuple,

(iii) adding errors $\mathcal R_j$ with $\operatorname{codim}(\bigcap_{j=1}^D\ker \mathcal R_j)\le\eta_t\dim M_t$, where $\eta_t\le t^{-10}$.

The closure is taken in $\operatorname{End}(M_t)^D$ with these bounds fixed.

The codimension in (iii) is the rank of the single map $v\mapsto(\mathcal R_1v,\ldots,\mathcal R_Dv)$.

**Example 2.4 (Rounding two blocks).** Let $\pi_j=\operatorname{diag}(I_j,0_{128-j})$ on $k^{128}$. Rounding $37/128$ and $38/128$ to the nearest sixteenth gives $40/128$ in both cases. The corresponding replacement

$$
\begin{pmatrix}\pi_{37}&0\\0&\pi_{38}\end{pmatrix}
 \quad\longrightarrow\quad I_2\otimes\pi_{40}
$$

uses two copies of a single block. The difference has rank $3+2=5$ in dimension $256$. In Section 12 we round the coefficients of a divisor to limit the number of distinct blocks needed for the transition matrices.

<!-- page 9 -->

**Definition 2.5 (Rank test).** A *test* has $h$ rows, with prescribed signs $\epsilon_i\in\{1,-1\}$ for $0\le i<h$, and $s+1$ columns. Write $I$ for the set of cells. Given symbols $\mathbf a=(a_e)_{e\in I}$, the test is a square matrix on $M_t^{\otimes I}\otimes W$ of the form

$$
T(\mathbf a)=\sum_\nu
       \left(\bigotimes_{e\in I}u_{\alpha(\nu,e)}(a_e)\right)
             \otimes D_\nu . \tag{2.1}
$$

The nonzero auxiliary space $W$, called the *workspace*, the finite sum, the indices $\alpha(\nu,e)\in\{0,\ldots,D\}$ and the operators $D_\nu\in\operatorname{End}(W)$ are independent of $\mathbf a$. They can all vary with $t$.

Thus a summand reads each cell at most once, however large the sum or the workspace.

**Definition 2.6 (Inputs to the test).** Fix a subgroup $H_t\subset\mathbb{Z}/n$ of bounded order. Write $\bar\xi$ for the image of $\xi$ in $Q=Q_t=(\mathbb{Z}/n)/H_t$. We consider arrays whose row sums satisfy $\sum_{j=1}^{s+1}a_{ij}=\epsilon_i\xi$ for a common $\xi\in\mathbb{Z}/n$. Call such an array a *zero-sum* input if $\xi=0$ and a *charged* input if $\bar\xi\ne0$.

**Theorem 2.7 (Rank tests and simultaneous approximation).** Let $h\ge1$ and the signs be fixed, and let $s\asymp t^2$ be a prime power. If the letters admit simultaneous approximation there is no sequence of tests (2.1) with $\log\dim W=o(st)$, even along an unbounded subsequence of levels, with the following gap for a fixed $\delta>0$,

$$
\begin{aligned}
 \rho(T(\mathbf a))&\ge 1-t^{-10} &&\text{on every zero-sum input},\\
 \rho(T(\mathbf a))&\le 1-\delta &&\text{on every charged input}.
 \end{aligned}
$$

**Definition 2.8 (Labels and guesses).** A *label* is an element $x\in Q$. A *guess* for $x$ is an element $j\in Q$, *correct* if $j=x$. Choose one representative $\sigma(x)\in\mathbb{Z}/n$ for each label $x$.

In the geometric application $H_t=\ker(a\mapsto a\beta_t)$, so $Q$ indexes the distinct multiples of $\beta_t$. For example, if $n=25$ and $\beta_t$ has order five, then $3\beta_t=8\beta_t$. Taking $0,1,2,3,4$ as representatives, we use $3$ for both.

In general, to compare $x$ with $j$ in a row of sign $\epsilon$, choose the first $s$ entries with sum $\epsilon\sigma(x)$ and put $-\epsilon\sigma(j)$ in the last cell. Then $\xi=\sigma(x)-\sigma(j)$ is zero for a correct guess and lies outside $H_t$ for a wrong guess. Thus we need no rank estimate for $0\ne\xi\in H_t$.

Thus the rank gap in Theorem 2.7 would allow us to compare a label with a guess. Combining these comparisons as in steps 3 and 4 of Section 1.3 would give an approximate exchange of messages. We next describe how the common list of templates constrains this exchange. Corollary 2.14 removes the bound on the auxiliary space.

### 2.2. Exchanging two tensor factors

Consider a sequence of pairs of nonzero spaces $A,B$, called *registers*, indexed by sizes $m\to\infty$. Use binary logarithms. Only $\log_2\dim A$ will be bounded in terms of $m$.

**Definition 2.9 (Block operations).** A *block operator* on $A\otimes B$ is given by a list $U_j\in\operatorname{End}(V_j\otimes B)$ of length $2^{o(m)}$ with $\max_j\dim V_j=2^{o(m)}$. The $V_j$ are nonzero. Choose a decomposition of $A$ into copies of the $V_j$. On each copy tensored with $B$ use the corresponding $U_j$. A *local* operator acts on just one register, with the identity on the other.

**Example 2.10 (Addition modulo five).** Let $A$ and $B$ have bases $(e_x)$ and $(f_y)$ indexed by $\mathbb{Z}/5$ and let $Sf_y=f_{y+1}$. In Figure 2.1 we decompose $A$ into the lines $ke_x$. On the left only two operators occur on $B$, namely $I$ and $S$. On the right, addition sends $e_x\otimes f_y$ to $e_x\otimes S^x f_y$ and uses all five powers of $S$. In the block for $x=3$, the left matrix sends $f_0$ to $f_1$ and the right one sends it to $f_3$.

<!-- page 10 -->

![Figure 2.1](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-2.1.png)

**Figure 2.1.** Two operators on the 25 pairs $(x,y)$ of residues modulo five. Each upper square is a $25\times25$ matrix in blocks. The lower square expands the block for $x=3$. In its shaded column the second input is zero. The output there is $1$ on the left and $3$ on the right. Blanks denote zeros.

**Definition 2.11 (Block approximation).** A sequence of operators *admits block approximation* if, at each size, its term belongs to the Zariski closure in $\operatorname{End}(A\otimes B)$ of sums $P+\mathcal R$. Here $P$ is a product of a bounded number of block operators and local operators, and $\rho(\mathcal R)=o(1)$. We fix bounds for the number of factors, list lengths, block dimensions and relative rank of $\mathcal R$ before taking closure. Each factor may use its own decomposition.

A block operator may act arbitrarily on $B$. Its dependence on $A$ must be through a short list of small summands. We will obtain that list by choosing one template from Definition 2.3 at each stored cell.

**Lemma 2.12 (Obstruction to exchange).** Suppose $A$ and $B$ each have a distinguished tensor factor $k^N$, where $m=\log_2 N\to\infty$ and $\log_2\dim A=O(m)$. The operator exchanging these two factors and fixing all others does not admit block approximation.

We prove the lemma in Sections 2.5–2.6. A growing product of sums of block operators need not itself be a block operator. We will give one decomposition that works for the entire product.

<!-- page 11 -->

### 2.3. Repeating a test along lines in a finite plane

**Definition 2.13 (Messages, addition and exchange).** A *message* is an element $x=(x_v)_{v\in\Pi}$ of $G=Q^\Pi$, where $\Pi=\mathbb{F}_s^2$. On $k[G]\otimes k[G]$ the maps *addition* and *exchange* permute the basis by $(x,y)\mapsto(x,y+x)$ and $(x,y)\mapsto(y,x)$, respectively. They fix all auxiliary factors.

*Proof of Theorem 2.7.* Assume the tests exist and take $0<\delta<1$, decreasing it if needed. We use the construction of Fazeli, Vardy and Yaakobi [21, Lemma 7 and Theorem 8] for affine lines. Each line through a point allows us to recover the entry there from the line sum and the entries at the other points of the line. These sets of data are disjoint. We take sums in $\mathbb{Z}/n$ and store both signs. All auxiliary factors stay in the first register so that one local correction after the product will suffice.

**Encoding the message.** Put $m=\log_2|G|=s^2\log_2|Q|$. Register $A$ has a message factor $k[G]$ with basis indexed by $x\in G$. On the summand indexed by $x$ store the letters of the following symbols, each with its own copy of $M_t$,

$$
\pm \sigma(x_z)\quad(z\in\Pi),\qquad
 \pm\sum_{z\in L}\sigma(x_z)\quad(L\text{ an affine line}).
$$

In other words, on this summand each memory factor uses the tuple for the indicated symbol. The number of memory factors is $C=2(s^2+s(s+1))$. Also put in $A$ one copy of $W$ per simultaneous test and one guess memory per row of these tests. Put $a=\lfloor(s+1)/h\rfloor$. This is the number of factors denoted by $r$ in step 3 of Section 1.3. For $a$ simultaneous tests the extra factors together have dimension $Z$ satisfying

$$
\log_2 Z=a\log_2\dim W+ha\log_2\dim M_t=o(m).
$$

Thus $\log_2\dim A=m+O(Ct)+o(m)=O(m)$. Take $B=k[G]$.

Fix a position $v$ and a guess $j\in Q$ for $x_v$. A line $L$ through $v$ gives a row of sign $\epsilon$ with sum

$$
\underbrace{\epsilon\sum_{z\in L}\sigma(x_z)
       -\epsilon\sum_{z\in L\setminus\{v\}}\sigma(x_z)}_
       {\text{one line cell and }s-1\text{ point cells}}
       \ \underbrace{-\epsilon \sigma(j)}_{\text{guess cell}}
   =\epsilon\bigl(\sigma(x_v)-\sigma(j)\bigr).
$$

The point cell at $v$ is omitted. Hence the $s+1$ lines through $v$ give disjoint sets of stored cells. The sum is zero for a correct guess and has nonzero image in $Q$ for any wrong guess, regardless of the choice of representatives. Figure 2.2 illustrates this for $\mathbb{F}_3^2$. In the notation of the figure, the row $(S_1,-a,-b,-j)$ has sum $x-j$ since $S_1=x+a+b$.

<!-- page 12 -->

![Figure 2.2](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-2.2.png)

**Figure 2.2.** Incidence for a comparison at the center of $\mathbb{F}_3^2$. The labels $x,a,\ldots,h,j$ denote the chosen representatives in $\mathbb{Z}/n$. Each row uses a different stored line sum and two different point cells. None reads the center. There is a fresh guess cell for each row. For a negative row use the opposite signs.

Allocate $ha$ distinct lines to the $ha$ rows. Fix the assignment and order of their cells independently of the message and guess. Tensor the $a$ tests, extending by the identity on unused factors. This gives a comparison $P_{v,j}$ on $A$, preserving each message summand. We may reuse all spaces when varying the guess or position. Write $|_x$ for restriction to the summand with message $x$. Disjointness within a single comparison gives

$$
\rho(P_{v,x_v}|_x)\ge 1-a t^{-10},\qquad
 \rho(P_{v,j}|_x)\le (1-\delta)^a\quad (j\ne x_v).
$$

**Adding the message.** Let $S_{v,j}$ translate the $B$ message by $j$ at $v$. Form

$$
\Psi=\prod_{v\in\Pi}\Big(\sum_{j\in Q}P_{v,j}\otimes S_{v,j}\Big),
 \qquad
 D|_x=\prod_{v\in\Pi} P_{v,x_v}|_x
$$

in the same fixed order. Keeping only correct terms in $\Psi$ gives $(D\otimes I)\mathrm{Add}$, where $\mathrm{Add}$ sends $(x,y)$ to $(x,y+x)$ and fixes all other factors. For fixed $x$ the wrong terms at one position have total rank fraction at most $(|Q|-1)(1-\delta)^a$. Telescoping over positions on each summand and averaging over the equal-dimensional summands gives

$$
\rho(\Psi-(D\otimes I)\mathrm{Add})\le s^2 |Q|(1-\delta)^a,\qquad
 1-\rho(D)\le s^2 a t^{-10}.
$$

Complete $D$ to an invertible $D'$ by mapping its kernel isomorphically to a complement of its image. Hence

$$
\rho\bigl((D'^{-1}\otimes I)\Psi-\mathrm{Add}\bigr)
 \le s^2 |Q|(1-\delta)^a+s^2 a t^{-10}=o(1).
$$

This is where keeping all the auxiliary factors in $A$ helps. The inverse is a single local operation, independent of how we subsequently approximate the letters.

**One decomposition for the whole product.** Replace the letters in the $C$ stored cells by direct sums of templates, leaving the guess letters unchanged. Distribute tensor products over these sums. A choice of one template per stored cell specifies the action of $\Psi$ on the resulting block tensored with $B$, even across different messages. Indeed all dependence on $x$ is through those $C$ tuples. If there are $L$ templates of dimension at most $D_0$, this gives at most $L^C$ types, each of dimension at most $Z D_0^C$. Both logarithms are $o(m)$. Simultaneous conjugation in a cell just transports this decomposition.

Now allow the perturbations of Definition 2.3(iii). For each message, tensor the common kernels over the $C$ cells. The codimension fraction is at most $C\eta_t$. On this subspace tensored with all remaining factors, the sum at any one position is unchanged. Every term reads each stored cell at most once, and the same subspace works for *all* guesses. It need not be invariant. Telescoping bounds the relative rank of the error by $s^2C\eta_t=O(t^{-2})$.

Finally $\Psi$ depends polynomially on the finitely many stored tuples at this level. Products of dense subsets are dense in the product of the closures, by testing polynomials one variable at a time. Thus $\Psi$ lies in the closure of the perturbed block operators just obtained. Apply the fixed local inverse and add the fixed error $\mathrm{Add}-(D'^{-1}\otimes I)\Psi$ to these approximants. This gives block approximation to addition with total error fraction at most $\lambda=s^2 C\eta_t+s^2 |Q|(1-\delta)^a+s^2 a t^{-10}=o(1)$.

**From addition to exchange.** The order of $G$ is prime to $p$, so a symmetric perfect bicharacter $\chi:G\times G\to k^\times$ exists by cyclic decomposition. The vectors

$$
b_{u,v}=\sum_{x,y\in G}\chi(u,x)\chi(v,y)e_x\otimes f_y
$$

form a basis by character orthogonality. Replacing $y$ by $y'-x$ gives $\mathrm{Add}\, b_{u,v}=b_{u-v,v}$. The basis change is a product of local Fourier transforms, so we also have block approximation for $(x,y)\mapsto(x-y,y)$. The two shears give

$$
(x,y)\longmapsto(x,y+x)\longmapsto(-y,y+x)\longmapsto(-y,x).
$$

<!-- page 13 -->

A local negation completes the exchange. Compare the two additions used for a weighted exchange in [60, §2.3]. Since the basis changes and negation are local, telescoping bounds the error fraction by $3\lambda$. Composition is polynomial, so this also holds with closure taken after the product. This contradicts Lemma 2.12. ∎

### 2.4. Tests with an auxiliary space of arbitrary dimension

The surface argument uses only Theorem 2.7. If the workspace is arbitrarily large we can put it in $B$, where there is no dimension bound. The correct guesses may then act on both registers. To undo their action we shall need a second product.

**Corollary 2.14 (Quantitative form).** Fix $p$ and $B_0>0$. Take symbols in any abelian group with a finite quotient $Q$ of order $q_0\ge2$. As before, charged inputs have signed row sum $\xi$ with nonzero image in $Q$, and zero-sum inputs have $\xi=0$ in the symbol group. Let $s$ be a prime power and $a=\lfloor(s+1)/h\rfloor$. Use the approximation of Definition 2.3 with $D$ letters on a memory $M$, list length $L$, maximum template dimension $D_0$ and perturbation bound $\eta$ on the relative codimension of the common kernel. Use the operations in that definition with the following finite bounds in place of its asymptotic bounds. Allow any positive finite dimension for $W$.

There are constants $c>0$ and $m_0$ depending only on $p,B_0$ such that if $s^2\log q_0\ge m_0$ and $\dim M\le q_0^{B_0}$, no test (2.1) has zero-sum corank fraction at most $f$ and charged rank fraction at most $1-\delta$, with $0<\delta<1$, under the bounds

$$
\max(L,D_0)\le q_0^c,\qquad
  s^4\eta+s^2af+s^2q_0(1-\delta)^a\le c .
$$

In particular, as $s^2\log q_0\to\infty$, it suffices that $L,D_0=q_0^{o(1)}$ and the displayed sum be $o(1)$, even with varying $h,f,\delta$. With individual error fractions at most $\eta$ the same assertions hold with $D\eta$ in place of $\eta$, by intersecting the kernels.

In the setting of Theorem 2.7, $f=o(t^{-6})$ suffices at $s\asymp t^2$. Even $f=o(t^{-3})$ suffices at $C_1t\le s\le 2C_1t$ for a sufficiently large constant $C_1$.

*Proof.* Suppose there are counterexamples with $c=1/i$ and $m_0=i$ as $i\to\infty$. Choose $r\in\{q_0,q_0+1\}$ prime to $p$ and an injection of sets $\iota:\mathbb{Z}/r\hookrightarrow Q^2$. Use messages in $G=(\mathbb{Z}/r)^\Pi$, with $\Pi=\mathbb{F}_s^2$, and lift each coordinate of $\iota(x_v)$ by a set section of the quotient. Store the signed point and line symbols separately for these two coordinates. With $C=2(s^2+s(s+1))$, take

$$
A=k[G]\otimes M^{\otimes 2C},\qquad
 B=k[G]\otimes\bigotimes_{v\in\Pi}
       \bigotimes_{b=1}^2 (W\otimes M^{\otimes h})^{\otimes a}.
$$

The extra factors of $B$ give each simultaneous test at each position and coordinate its own workspace and one guess memory per row. We reuse them for different guesses and in both products below. For $m=\log_2|G|=s^2\log_2 r\to\infty$ we have $\log_2\dim A=O_{B_0}(m)$.

For $j\in\mathbb{Z}/r$ compare the two coordinates of $\iota(j)$ with those at $v$ by tensoring the two sets of $a$ tests. The resulting $P_{v,j}$ on $A\otimes B$ preserves the first message and acts trivially on the second message factor. On the summand for $x$ the correct guess has corank fraction at most $2af$. A wrong guess fails in at least one coordinate and has rank fraction at most $(1-\delta)^a$. With $S_{v,j}$ translation by $j$ at $v$ on the second message, take the same order in

$$
\Phi=\prod_v\Big(\sum_j P_{v,j}\Big),\qquad
 \Psi=\prod_v\Big(\sum_j S_{v,j} P_{v,j}\Big).
$$

Retaining just the correct terms on each summand gives $\Phi_0,\Psi_0$ with $\Psi_0=\mathrm{Add}\,\Phi_0$. The two deletion errors have rank fraction at most $s^2r(1-\delta)^a$. Complete $\Phi_0$ to an invertible $P$ with $\rho(P-\Phi_0)\le 2s^2af$. Thus $P-\Phi$, $\Psi_0-\Psi$ and $\mathrm{Add}-\Psi_0P^{-1}$ all have rank fraction $o(1)$.

For direct sums of templates in the $2C$ stored cells the two products are block operators for the *same* decomposition. A choice of one template per cell determines both operators on that summand tensored with the entire $B$, including all guess factors. The number of types and their first-register dimensions are at most $L^{2C}$ and $D_0^{2C}$, respectively, both $2^{o(m)}$. For each product the common kernel bounds the error fraction by $2s^2C\eta=o(1)$, independently of $B$. Taking joint closure and adding the fixed corrections $P-\Phi$ and $\Psi_0-\Psi$ puts $(P,\Psi_0)$ in the closure of pairs $(U+\mathcal R,V+\mathcal R')$ with this common block description for $U,V$ and both error fractions $o(1)$.

<!-- page 14 -->

Restrict to the open set where $U+\mathcal R$ is invertible, which still has $(P,\Psi_0)$ in its closure. Complete $U$ identically on repeated copies of each type to an invertible $\widetilde U$ with $\rho(\widetilde U-U)=1-\rho(U)\le\rho(\mathcal R)$. The inverses of $\widetilde U$ and $U+\mathcal R$ differ by rank fraction at most $2\rho(\mathcal R)$, by multiplication on both sides by invertible operators. Hence $(V+\mathcal R')(U+\mathcal R)^{-1}$ differs from the single block operator $V\widetilde U^{-1}$ by rank fraction at most $2\rho(\mathcal R)+\rho(\mathcal R')$. Inversion is regular on this open set. Passing to closure and adding $\mathrm{Add}-\Psi_0P^{-1}$ proves block approximation to addition. The same three shears contradict Lemma 2.12.

For the last assertions $a\asymp s$ and $s^4\eta_t=o(1)$. The stated bounds on $f$ give $s^2af=o(1)$. Since $q_0\le\ell^t$, the remaining term $s^2q_0(1-\delta)^a$ tends to zero for $s\asymp t^2$, and also for $C_1t\le s\le 2C_1t$ if $-C_1\log(1-\delta)>h\log\ell$. Thus in both ranges the sum in the hypothesis tends to zero. ∎

### 2.5. Tensors at points of the plane

We turn to Lemma 2.12. For exact exchange there is a simple dimension argument. In Figure 2.1, fix the second input $f_0$ and vary $x$. The second outputs on the left span $kf_0+kf_1$. On the right they span all of $B$, as they would for exchange.

In general, fix a nonzero vector in $B$ and vary the input in $A$. At each stage contract the outputs by all covectors on $A$ and take the span in $B$. Its initial dimension is one, and local operators cannot increase it. Expanding a block operator in matrix units on the $V_j$ gives at most $\sum_j(\dim V_j)^2$ operators on $B$, regardless of the number of copies of each block. The new span is contained in the sum of their images of the old span. Thus a bounded number of block operations can reach dimension at most $2^{o(m)}=N^{o(1)}$. Exchange reaches dimension $N$ if we fix a basis vector in the distinguished factor of $B$ and a nonzero pure tensor in its remaining factors. Thus no bounded product of block and local operators can exchange the two factors exactly for large $N$.

An error of rank fraction $1/N$ can cancel exchange on the entire subspace with that basis vector fixed. This erases every input used in the dimension argument. We need a bound that survives both a small error in rank and passage to Zariski closure. In this and the next subsection all logarithms are binary.

**Definition 2.15 (Tensor restriction).** Assign the factors of a tensor over $k$ to points of a finite set $S$. We call this a *placement*. Group all factors at each $z\in S$ into one space $V_z$, using $k$ at unused points. A tensor $X\in\bigotimes_z W_z$ is a *restriction* of $Y\in\bigotimes_z V_z$ if there are linear maps $f_z:V_z\to W_z$ with $X=(\bigotimes_z f_z)Y$. *Products* group the factors point by point. The *direct sum* has spaces $V_z\oplus W_z$ and the two tensors in their respective diagonal blocks.

**Definition 2.16 (Wire).** A *wire* of dimension $r$ is $\sum_{i=1}^r e_i\otimes e_i$ in bases at its two ends. It is *binary* if $r=2$.

**Definition 2.17 (Tensor network).** A *tensor network* consists of a finite graph with vertices placed at points of $S$ and a tensor at each vertex. Each internal edge carries a common index at its two ends. The tensor at a vertex is a table in the incident indices and any external indices there. Each index ranges over a finite set. To obtain the *output tensor*, multiply the entries and sum over the internal indices, leaving the external indices free.

Equivalently, start with a product of wires and apply the vertex tables as linear maps to the external spaces, using a linear functional at a vertex without external indices. This is a restriction. Multiple vertices at one point use the tensor product of their maps. Composition of operators is such a contraction, with a dual basis on the input of each operator.

<!-- page 15 -->

**Definition 2.18 (Spectral point [66]).** On a fixed finite set $S$ of at least two points a *spectral point* $F$ takes nonnegative real values on tensors of all finite formats. It takes zero to zero and the scalar unit to one, is additive on direct sums and multiplicative on tensor products, and satisfies $F(X)\le F(Y)$ if $X$ is a restriction of $Y$. A *spectral functional* of *scale* $a>0$ on this placement is $H=a\log_2 F$. At scale zero put $H(X)=0$ for $X\ne0$, and at every scale put $H(0)=-\infty$.

Selecting a nonzero coefficient gives $F(X)\ge1$ for $X\ne0$. The diagonal $\Delta_S(r)=\sum_{j=1}^r\bigotimes_{z\in S} e_j$ is the direct sum of $r$ units, so $F(\Delta_S(r))=r$ and $\delta(S):=H(\Delta_S(2))$ is the scale. At a single point the functional vanishes on nonzero tensors.

**Definition 2.19 (Geometric tensor functional [58, §§1.2, 3.1–3.2]).** A *geometric tensor functional* assigns a spectral functional on complex tensors to each finite set of points in the Euclidean plane. Its values are unchanged by adjoining unused points. A binary wire has value equal to its length, and dilating the placement by a factor $r>0$ multiplies the value of every nonzero tensor by $r$.

Here we need a spectral functional for just one finite set at a time, over $k=\overline{\mathbb{F}}_p$.

**Theorem 2.20 (A spectral functional for a finite set of points [59, Theorem 1.2 and §§2.1–2.2]).** For any finite set $S$ in the Euclidean plane of positive diameter there is a spectral functional $H=\delta(S)\log_2 F_S$ over $k$ giving every binary wire on $S$ the distance between its endpoints.

Use one $H$ on the set $S$ of all points in the comparison. Since the diagonal supplies every binary wire by restriction, $\delta(S)\ge\operatorname{diam}(S)>0$. For a wire $W$ of dimension $r$ and length $d$ we have $H(W)=d\log r$. Indeed, projecting at both ends places $W^{\otimes n}$ between binary wire powers of exponents $\lfloor n\log r\rfloor$ and $\lceil n\log r\rceil$ under restriction. Divide by $n$ and pass to the limit.

Let the wire $W_e$ on edge $e$ have length $d_e$ and dimension $r_e$. By restriction and additivity of $H$ on tensor products, the network output $X$ satisfies

$$
H(X)\le H\Bigl(\bigotimes_e W_e\Bigr)=\sum_e d_e\log_2 r_e .
$$

**Lemma 2.21 (Sums and closure).** Let $S$ be a fixed finite set of points on the two horizontal sides of a rectangle of width $1$ and height $\epsilon>0$, including the four corners. Suppose $X$ belongs to the Zariski closure of sums $Y_1+Y_2$ of tensors with fixed external spaces at the corners. If each $Y_i$ is given by a network on $S$ with $\sum_e d_e\log_2 r_e\le C_i$, then

$$
H(X)\le\max(C_1,C_2)+2+\epsilon .
$$

*Proof.* We may suppose $X\ne0$. The two horizontal sides and one vertical side, subdivided at the points, form a tree of length $2+\epsilon$. Send a binary index along each edge, requiring equality of all incident indices at each vertex and retaining a copy there. This gives the diagonal $\Delta_S(2)$. Thus $F_S(\Delta_S(2))=2$, while restriction from the tree gives $H(\Delta_S(2))=\delta(S)\le 2+\epsilon$. For this tree bound see [59, (2.1)] and Zhou [77, Lemma 3.1]. Bryant and Tupper [10, Theorems 3–4] prove the analogous bound in metric geometry.

Folding the two copies of each external space by $(v,w)\mapsto v+w$, even at points carrying just $k$, gives $Y=Y_1+Y_2$ from the direct sum. Thus $F_S(Y)\le F_S(Y_1)+F_S(Y_2)$. Taking the scaled logarithm gives $H(Y)\le\max(C_1,C_2)+\delta(S)=:C$.

For the closure step we use the polynomial argument of Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam [12, Lemma 2.3 and Corollary 2.4] in the form of [59, (2.3) and Lemma 2.1]. For each $n$ the tensor $X^{\otimes n}$ belongs to the span of the $Y^{\otimes n}$, since the power map is polynomial and the span is closed. For ambient dimension $D$ this span has dimension at most $\binom{n+D-1}{D-1}$ by grouping coordinate monomials, also in positive characteristic. Use a basis from these powers, absorbing scalar coefficients into local maps. Folding again gives

$$
nH(X)\le nC+\delta(S)\log\binom{n+D-1}{D-1}.
$$

<!-- page 16 -->

Divide by $n$ and let $n\to\infty$ with the points and spaces fixed, before varying the message length. The binomial coefficient grows polynomially in $n$, so its logarithm divided by $n$ tends to zero. Hence $H(X)\le C\le\max(C_1,C_2)+2+\epsilon$. ∎

### 2.6. Bounding the tensor value of exchange

We compute $H$ on the exchange and bound it on products of block operators and on errors of small relative rank.

*Proof of Lemma 2.12.* Let $m=\log N$. Put $v=(1,0)$ and $h=(0,\epsilon)$ with $\epsilon^2=4/m+4/m^2$. For a transverse displacement $z$ write $\Delta_v(z)=\|v+z\|+\|v-z\|-2$. The extra length for a pair of diagonals satisfies

$$
\Delta_v(h)=4/m,\qquad
 \Delta_v(ch)\le c^2\epsilon^2=O_c(1/m) \tag{2.2}
$$

for each fixed $c$, by the square root formula.

Suppose the exchange admitted block approximation as in Definition 2.11. Write $a=\dim A$, $b=\dim B$. We first realize every block operator *exactly*, moving only one small factor of the first register to the second. We may change the dimension inside an operation, keeping the external spaces fixed.

Choose an integer $S_0=2^{o(m)}$ bounding the sum of the listed block dimensions for every operation before closure. Take

$$
J=\lceil mS_0\rceil,\qquad r=\lfloor a/J\rfloor,\qquad
 w=\lceil a/r+S_0\rceil.
$$

Since $a\ge 2^m$, eventually $a/(2J)\le r\le a/J$. In particular $w=2^{o(m)}$. For a decomposition with block dimensions $d_i$ and multiplicities $u_i$, build $r$ identical rows. Each contains $\lceil u_i/r\rceil$ whole copies of type $i$, so its width is

$$
\sum_i d_i\lceil u_i/r\rceil\le a/r+S_0\le w .
$$

Pad to width $w$ and use the same joint operation on each row tensored with $B$, with identity on the padding. Every type occurs at least $u_i$ times in all. Embed $A$ by whole copies into $k^r\otimes k^w$ and project back onto these copies after the operation. Both maps are local to the first register. They may vary with the operation. The enlarged dimensions are fixed and

$$
1\le rw/a\le 1+(S_0+1)/J=1+o(1).
$$

The embedding and projection introduce no error. Let $R\ge1$ be a uniform integer bound for the rank of the original perturbation, with $R=o(ab)$.

Represent a linear operator as a tensor with two input and two output legs. Place the ends of $B$ at $0,v$ and those of $A$ at $h,v+h$. Straight transport has value $C_0=\log a+\log b$. The exchange is itself a product of wires. Replacing the two straight message wires of dimension $2^m$ by diagonals gives $H(\text{exchange})=C_0+m\Delta_v(h)=C_0+4$.

<!-- page 17 -->

![Figure 2.3](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-2.3.png)

**Figure 2.3.** The dashed lines mark the two levels. At left only the two message wires are drawn. They cross without interacting. The remaining factors travel straight. The middle panel shows one time interval enlarged to the panel width. A factor of dimension $w$ meets $B$ halfway through one operation. The straight upper wire carries the row index of dimension $r$. At right both registers pass through a common index of dimension $R$ over the middle third.

The proposed approximation before taking closure gives a sum of two networks as in Figure 2.3. Place the registers at $tv+h,tv$ at time $t$ between zero and one.

**Product.** Use a fixed number of equal time intervals, padding by identities to the bound on the number of factors. Absorb local operations into the maps at the ends of the intervals. In every interval, even for an identity, use the same graph. For an interval of length $u$, send the factor of dimension $w$ to meet $B$ at the midpoint time, apply the joint operator there and send it back to $A$ at the end of the interval. All other indices travel straight. The sum of the wire values in this interval exceeds $uC_0$ by

$$
u\log(rw/a)+\frac u2\Delta_v(2h/u)\log w=o(1)
$$

by (2.2). By restriction the product $P$ of operators satisfies $H(P)\le C_0+o(1)$.

**Error.** We factor the entire error through the middle third. For a related construction for local corrections see [58, §17.2, p. 89]. At time $1/3$ gather both registers at $v/3$. Factor the error through an index of dimension $R$ carried from $v/3$ to $2v/3$, then send the two outputs to their prescribed ends. The sum of the wire values is

$$
C_0+\tfrac13\Delta_v(3h)\log a-\tfrac13\log(ab/R).
$$

The middle term is bounded since $\log a=O(m)$. As $R=o(ab)$, the sum is eventually below $C_0$, so $H(\mathcal R)\le C_0$ for the error $\mathcal R$, regardless of the size of $B$.

For each $m$ both networks use a fixed set of points on the horizontal sides, including all four corners. By Lemma 2.21 we would have $C_0+4\le C_0+2+\epsilon+o(1)$, a contradiction as $m\to\infty$. ∎

**Corollary 2.22.** Fix $p$, a bound on the number of factors, and a bound on $(\log\dim A)/m$. There is a constant $c>0$ such that for all sufficiently large $m$ the exchange of Lemma 2.12 lies outside the closure in Definition 2.11 even with list lengths and block dimensions at most $2^{cm}$ and perturbation of rank fraction at most $c$.

*Proof.* Otherwise choose examples at strictly increasing sizes with $c=1/i$ for successive integers $i$. This gives block approximation, contrary to Lemma 2.12. ∎

## 3. Transition matrices at the intersection of two curves

The obstruction in Theorem 2.7 concerns matrices indexed by $\mathbb{Z}/n$. We now specify the matrices that a failure of the divisor conjecture would produce. A symbol $a$ plays two roles. It is the charge of a twisted bundle on a surface, and it selects a change of frame on a zero-dimensional subscheme. Tensor products add the charges. The change of frame lets us detect this addition by a matrix calculation. From now on $k=\overline{\mathbb{F}}_p$.

<!-- page 18 -->

### 3.1. A Frobenius invariant outside the span of divisor classes

We may change the prime and allow a bounded loss in the order of the Brauer class.

**Lemma 3.1.** If the cycle map in Theorem 1.1 fails, we can take $\ell\ne p$ to be an arbitrarily large odd prime. There is a smooth projective connected surface $X_0/k$ with a finite field of definition and a class

$$
\gamma\in H^2(X_0,\mathbb{Z}_\ell(1))
$$

fixed by Frobenius over that field, orthogonal to all geometric divisors, and with nonzero image in $T_\ell\operatorname{Br}(X_0)$.

*Proof.* Pass to a finite extension over which the geometric components are defined. If the given fixed vector were a sum of divisor classes on those components, the norm of such a representation would pull back to the sum of the conjugates, hence to the extension degree times the vector. Dividing by the degree would give the required classes over the ground field. Choose a component on which the assertion fails and call it $X_0$.

For a prime $\ell\ne p$, Kummer theory [75, Tag 03PK] gives

$$
0\longrightarrow \operatorname{NS}(X_0)\otimes\mathbb{Z}_\ell
 \xrightarrow{c_1} H^2(X_0,\mathbb{Z}_\ell(1))
 \longrightarrow T_\ell\operatorname{Br}(X_0)\longrightarrow 0 . \tag{3.1}
$$

Indeed $\operatorname{Pic}^0_{X_0/k}(k)$ is $\ell$-divisible and the quotients of $\operatorname{Pic}(X_0)$ modulo $\ell^t$ have surjective transition maps. On the right we take the inverse limit of the $\ell^t$-torsion under multiplication by $\ell$.

Let $N_\ell=\operatorname{NS}(X_0)\otimes\mathbb{Q}_\ell$ inside rational twisted cohomology. The intersection pairing on $N_\ell$ is nondegenerate by the Hodge index theorem [32, Chapter V, Section 1] and the equality of numerical and algebraic equivalence up to torsion for divisors [43, Theorem 6.3]. Indeed a class in the radical pairs trivially with every curve. To recall the sign, let $H$ be a smooth very ample curve and let $K_{X_0}$ be a canonical divisor. For an integral divisor $D$ orthogonal to $H$, $h^0(nD)\le1$ and $h^0(K_{X_0}-nD)$ is bounded independently of $n$. For the latter, subtract $H$ repeatedly until the intersection with $H$ is negative. The successive restrictions have degrees independent of $n$. Riemann–Roch and duality give $D^2\le0$. Thus after passing to rational classes the form is negative definite on $H^\perp$, since a null vector there would lie in the radical. The Frobenius action on $N_\ell$ factors through a finite group since a finite set of generators is defined over a finite extension. Its invariant part is precisely the span of ground-field divisors, by orbit sums, and its dimension is independent of $\ell$. In the orthogonal decomposition

$$
H^2(X_0,\mathbb{Q}_\ell(1))=N_\ell\oplus N_\ell^\perp
$$

both summands are Frobenius stable. Failure is equivalent to the algebraic multiplicity of $1$ on the left exceeding that invariant dimension. Indeed, the action on $N_\ell$ is semisimple, and a nonzero generalized $1$-eigenspace on the complement contains a fixed vector. The multiplicity on the left is independent of $\ell$ by the Weil conjectures [19, Theorem 1.6]. This proves the assertion about primes.

Choose a nonzero fixed vector in $N_\ell^\perp$. Multiply it by a power of $\ell$ to lift it to integral cohomology and then kill the finite torsion in the difference between this lift and its Frobenius translate by a further power of $\ell$. The resulting $\gamma$ is fixed by Frobenius. Its rational image is nonzero in $N_\ell^\perp$, hence lies outside $N_\ell$. Exactness of (3.1) therefore gives a nonzero image in $T_\ell\operatorname{Br}(X_0)$. ∎

For later use, if a compatible sequence of Brauer classes first has a nonzero term at index $j$, its term at index $t\ge j$ has order at least $\ell^{t-j+1}$. Thus a fixed nonzero multiple of the sequence still gives orders bounded below by a positive constant times $n=\ell^t$ for all large $t$.

<!-- page 19 -->

### 3.2. Trivializations of gerbes and charges of twisted bundles

Let $Y$ be a scheme over $k$ and $n$ prime to $p$.

**Definition 3.2 (Banded gerbe).** A *$\mu_n$-gerbe* $\mathcal G$ over $Y$ is an étale stack in groupoids, locally nonempty, in which any two objects are locally isomorphic. The *band* identifies each automorphism sheaf with $\mu_n$, compatibly with all isomorphisms.

Such gerbes up to banded equivalence represent the elements of $H^2_{\mathrm{\acute et}}(Y,\mu_n)$ [26, IV, Theorem 3.4.2], [47, Proposition 2.2.1.4].

**Definition 3.3 (Pointing).** A *pointing* on a closed subscheme $Z$ is a section of the gerbe over $Z$. We call the gerbe with this section a *pointed gerbe*. The *pointed restriction* of a bundle, also called its *pointed evaluation*, is its pullback along the section. It is an ordinary bundle on $Z$.

A pointed gerbe determines a *pointed class* in $H^2(Y,Z;\mu_n)$, computed by the cone of restriction shifted by $-1$. Its image in $H^2(Y,\mu_n)$ is the *absolute class*, obtained by forgetting the pointing. The relative group classifies pointed gerbes up to equivalence. Indeed in the cocycle description one adds a degree-one cochain trivializing the restricted two-cocycle, with changes of trivialization given by relative coboundaries. We may use étale hypercovers here. The pointing extends across nilpotent thickenings up to equivalence by invariance of the étale site [75, Tag 04DY].

**Definition 3.4 (Charge).** A twisted bundle of *charge* $a\in\mathbb{Z}/n$ is a bundle on $\mathcal G$ on which band inertia acts by $\zeta\mapsto\zeta^a$ on each fiber. A bundle on a product of gerbes is *neutral* if its charge on each factor is zero.

In terms of a cocycle $(\alpha_{ijk})$ for the gerbe, the transition matrices of a bundle of charge $a$ satisfy $g_{ij}g_{jk}g_{ki}=\alpha_{ijk}^a I$ [47, Definition 3.1.1.6]. Thus tensor products add charges. Charge zero gives an ordinary bundle by descent [47, Lemma 3.1.1.7]. Changing band by the $a$th power multiplies the class by $a$, and pullback along the resulting map of gerbes multiplies charges by $a$. In particular we get charge $a$ by pulling back a charge-one bundle, even for $a=0$. This map need not be an equivalence. We use identifications respecting the pointings whenever we evaluate twisted bundles as ordinary bundles along $Z$ or its thickenings.

### 3.3. Two frames and one transition

The surface $X$ used for the matrices will arise from an alteration and may differ from $X_0$.

**Definition 3.5 (Cross and corner).** On $X$ we use an ample divisor $H=H_1+H_2$ consisting of two smooth connected curves of self-intersection zero meeting transversely in one point $z$. We call this configuration a *cross*. The two branches play symmetric roles. Choose parameters $x,y$ at $z$ with $H_1=(y)$ and $H_2=(x)$. For a positive integer $d$, the two thickenings $dH_i$ have scheme-theoretic intersection

$$
Z_d=\operatorname{Spec}\bigl(k[x,y]/(x^d,y^d)\bigr),
$$

called the *corner*. The union is $dH$.

**Definition 3.6 (Frames and transition coefficients).** Suppose a bundle $U_a$ becomes an ordinary bundle along $dH$ by a pointing. Fix an effective divisor $D_0$ on $X$ avoiding $z$, and a $k$-space $M_t$ of dimension $\operatorname{rk} U_a$. A *frame* with poles bounded by $D_0$ on branch $i$ is a map on the whole thickened branch

$$
e_{a,i}\colon M_t\otimes\mathcal{O}_{dH_i}(-D_0)
       \longrightarrow U_a|_{dH_i}
$$

which is an isomorphism near $z$. On $Z_d$ the pole twist is canonically trivial. The *letters* of $a$ are the $d^2$ endomorphisms $u_{a,i,j}$ of $M_t$ given by

$$
e_{a,2}^{-1}e_{a,1}
   =\sum_{0\le i,j<d}u_{a,i,j}x^iy^j . \tag{3.2}
$$

<!-- page 20 -->

In the notation of Definition 2.5, enumerate the pairs $(i,j)$ in a fixed order to obtain $u_1(a),\ldots,u_{d^2}(a)$. The additional letter $u_0(a)$ is the identity.

Thus two local sections with respective frame coordinates $v_1,v_2$ agree at the corner exactly when $v_2=(e_{a,2}^{-1}e_{a,1})v_1$ there. For instance, take $d=2$ as in Figure 1.2. On $Z_2$ the transition can be the identity modulo $x$ and modulo $y$ and still change the gluing condition. For example,

$$
\begin{pmatrix}1&xy\\0&1\end{pmatrix}\binom{0}{1}
       =\binom{xy}{1}\ne\binom{0}{1}.
$$

Here the coefficient of $xy$ sends the second basis vector to the first. For a tensor product of transitions, each term in a given coefficient uses one letter from each factor (Figure 3.1). The restriction in the second frame uses only the identity. This gives precisely the form of (2.1).

![Figure 3.1](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-3.1.png)

**Figure 3.1.** The bands depict nilpotent thickenings. At their intersection, the monomials $x^iy^j$ index the coefficients of the transition from the first frame to the second, illustrated for $d=5$. Each square of the grid contains an endomorphism of $M_t$. The lower left square gives the constant coefficient.

### 3.4. Roots and bundles with finite étale monodromy

To bound sections uniformly in the charge, we will use bundles that acquire a simple filtration after allowing roots along a fixed divisor. Let $Y$ be a fixed smooth projective curve or surface over $k$, with a norm on its space $N^1(Y)_\mathbb{R}$ of numerical divisor classes. We call the gerbes on $Y$ that specify the charges of our bundles the *twisting gerbes*.

**Definition 3.7 (Roots along a divisor).** Fix a reduced simple normal crossings divisor $D=\sum D_i$ on $Y$. The *root stack* for indices $e_i$ prime to $p$ parametrizes an $e_i$th root of each pair $(\mathcal{O}_Y(D_i),s_{D_i})$, where $s_{D_i}$ is the canonical section. We also allow *gerbes of roots* of line bundles on $Y$ with no prescribed section, of orders prime to $p$.

For $r$ local branches the root stack has charts

$$
\left[\operatorname{Spec}\bigl(B[u_1,\ldots,u_r]/(u_i^{e_i}-x_i)_{1\le i\le r}\bigr)\ \Big/\ \prod_i\mu_{e_i}\right],
$$

where the $x_i$ cut out the branches of $D$ in an étale neighborhood $\operatorname{Spec} B$ and each group scales its own parameter [8, Propositions 4.18–4.19]. Indeed, trivializing each root line leaves a scalar ambiguity $\mu_{e_i}$, with section coordinate $u_i$ satisfying the indicated equation. The extra gerbes of roots of lines play a different role from the twisting gerbes. We take invariants on the former and keep track of the charges on the latter. Write $\rho$ for the projection forgetting these roots and extra gerbes while retaining the twisting gerbes. Its pushforward is exact, commutes with base change and sends bundles to bundles. Locally it takes invariants for a finite diagonalizable group after restriction of scalars along a finite free algebra. More explicitly, lift an eigenbasis at a geometric point equivariantly. Each basis vector of trivial extra-gerbe character contributes one invariant generator after multiplication by a monomial $\prod u_i^{a_i}$ with $0\le a_i<e_i$. Other extra-gerbe characters contribute nothing.

<!-- page 21 -->

**Definition 3.8 (Numerical class of a line bundle).** Let $L$ be a line bundle on any of these stacks over $Y$. If $L^{\otimes m}$ descends to a line bundle $M$ on $Y$ for $m>0$, the *numerical class* of $L$ on $Y$ is $\frac{1}{m}c_1(M)\in N^1(Y)_\mathbb{Q}$.

Some positive power descends since one can kill all inertia characters.

**Definition 3.9 (Finite étale monodromy).** A bundle has *finite étale monodromy* if it is obtained by extending scalars from an étale local system of vector spaces over a finite subfield of $k$.

Such a bundle becomes trivial on a finite étale cover.

**Definition 3.10 (Source bundle).** A *source bundle* on the product of the twisting gerbes over $Y$ has a specified charge on each twisting band and admits a filtration by subbundles with graded pieces

$$
\rho_*(V\otimes L),
$$

where $V$ has finite étale monodromy and $L$ is a line of bounded numerical class on the stack with roots and extra gerbes. The bound is uniform in the family under consideration. Root orders and extra gerbes may vary between pieces.

### 3.5. The geometric construction

The next theorem states all the geometric input for the rank test. Its proof occupies Sections 8–12. In particular, the field size $q$ below is fixed before we let $t$ grow. For a power $P$ of $q$, $F_P$ denotes the base change of $P$-power Frobenius of the chosen $\mathbb{F}_q$-model, and also its pointed lift described below. Pullback by this lift multiplies charges by $P$ and pushforward divides them by $P$. Section 4 supplies uniform estimates for the source bundles in (ii).

**Theorem 3.11 (Transition matrices from a Frobenius invariant).** Suppose the cycle map in Theorem 1.1 is not surjective. For a choice of $\ell$ as in Lemma 3.1, there exist a smooth connected projective surface $X/k$, a cross $H$ with parameters as above, a simple normal crossings boundary transverse to the branches, and a pole bound $D_0$ as above. These data, including the individual components of the boundary, admit a common model over a finite field $\mathbb{F}_q$. There is a class

$$
\alpha\in H^2(X,H;\mathbb{Z}_\ell(1))^{\operatorname{Gal}(k/\mathbb{F}_q)} .
$$

For any prescribed positive integral thickness $d=d(t)$ growing at most polynomially in $t$, the following hold for all sufficiently large $t$, with $n=\ell^t$.

(i) The Brauer image $\beta_t\in\operatorname{Br}(X)$ of the absolute class of $\alpha\bmod n$ has order at least $cn$ for a fixed $c>0$. Thus

$$
H_t=\ker\bigl(\mathbb{Z}/n\longrightarrow\operatorname{Br}(X),\quad a\longmapsto a\beta_t\bigr)
 \quad\text{has order at most } c^{-1}.
$$

(ii) On the pointed gerbe representing $\alpha\bmod n$, there are source bundles $T_a$ of charge $a$ for all $a\in\mathbb{Z}/n$, of the same positive rank. They use the fixed boundary. The pointed restrictions to the reduced branches are also source bundles. All the numerical bounds in Definition 3.10 are uniform in $a,t$. For a common power $P$ of $q$ with $P\asymp t^{12}d^3$, put

$$
U_a=F_{P,*}T_a .
$$

Its charge is $a/P$ in $\mathbb{Z}/n$.

(iii) The pointed restrictions of $U_a$ to $dH_i$ have frames $e_{a,i}$ with poles bounded by $D_0$, for $i=1,2$. Their common memory $M_t$ has dimension $P^2\operatorname{rk} T_a$.

(iv) The letters (3.2) admit simultaneous approximation as in Definition 2.3. In particular, one list of templates serves all symbols at the given level. Its length and the dimensions of its entries are bounded by polynomials in $t$ and $d$.

<!-- page 22 -->

#### 3.5.1. Frobenius and the pointing

We explain the convention in Theorem 3.11(ii). Let $\Phi$ denote geometric Galois Frobenius. On twisted cohomology $H^2(X,H;\mu_n)$ we have

$$
F_q^*=q\Phi ,
$$

where $F_q$ is the $k$-morphism obtained by base change from $q$-power Frobenius of the finite-field model. Indeed absolute $q$-power Frobenius on $X$ acts by $q$ on this cohomology. It induces the identity on the étale site up to natural isomorphism and raises roots of unity to the $q$th power, compatibly with restriction to $H$. It factors as $F_q$ and the automorphism acting by $q$th power on constants, whose pullback is arithmetic Frobenius $\Phi^{-1}$. Thus $F_q^*$ multiplies our invariant pointed class by $q$.

Only the fixed geometric data and the class must be defined over $\mathbb{F}_q$ or invariant as above. The following equivalences, the bundles and their frames may be chosen over $k$. At each level choose an equivalence of the pointed pullback gerbe with the pointed gerbe obtained by changing the band by the $q$th power. This gives a lift of $F_q$ to the gerbe. Its square with the projection to $X$ is cartesian since the band map is an isomorphism. Use its iterates for all $F_M$ with $M$ a power of $q$. The lifts are finite flat of degree $M^2$, and pullback multiplies charges by $M$. Pushforward therefore divides charges by $M$. By compatibility of the pointing and base change for a finite morphism, these operations on the cross are the ordinary ones in pointed evaluation. For pushforward one must take the full inverse image, for example $MdH_i$ over $dH_i$. At the corner the downstairs parameters act upstairs as $x^M,y^M$.

#### 3.5.2. Using and proving the theorem

Sections 5–7 use Theorem 3.11(i)–(iii) to build a test with one positive row and $q$ negative rows. For the sums in (5.1) it distinguishes $\xi=0$ from $\xi\notin H_t$. Unit factors from the Frobenius maps preserve $H_t$. In Section 12.4 we combine the test with (iv) to contradict Theorem 2.7.

For the proof of Theorem 3.11, we start with $X_0$ and $\gamma$. Sections 8 and 9 place the cross in a family connecting two surfaces. Section 10 compares pointed bundles along the family. Sections 11 and 12 turn this comparison into a common list of small templates by extracting the changes of frame at both ends and simplifying the bundles at the Hermitian end.

## 4. Uniform estimates for twisted bundles

The bundles in Theorem 3.11 have ranks that may grow exponentially in $t$. To detect a fixed loss of sections per unit rank we need a vanishing threshold independent of these ranks. For instance, when the charges of $s$ source bundles sum to zero, we shall obtain the surface vanishings for their tensor product after a negative twist of size $O(1+s)$. We need the same control on the curves and after Frobenius pullback. Our source bundles will arise by restriction from a family with normal crossings. Restriction introduces filtrations whose lengths, like the ramification indices, need not be bounded. The main estimate is Lemma 4.4.

### 4.1. Measuring ordinary bundles

Let $Y$ be a fixed smooth projective curve or surface over $k=\overline{\mathbb{F}}_p$. We work componentwise. Fix a very ample $\mathcal{O}_Y(1)$ and a norm on the space $N^1(Y)_\mathbb{R}$ of numerical divisor classes.

**Definition 4.1 (Size of a bundle).** For a family of pairs $(\mathcal{V},N)$ with $\mathcal{V}$ a vector bundle on $Y$ and $N\ge1$, say $\mathcal{V}$ has *size* $O(N)$ if the Castelnuovo–Mumford regularities of $\mathcal{V}$ and $\mathcal{V}^\vee$ are at most $CN$ for one constant $C$ throughout the family. *Regularity at most $m$* means $H^i(Y,\mathcal{V}(m-i))=0$ for $i>0$. We call size $O(1)$ *bounded*. All constants are independent of ranks.

We use $F_M$ for the $k$-morphism induced by $M$-power Frobenius on a fixed finite-field model, where $M$ is a power of the field order.

<!-- page 23 -->

**Lemma 4.2.** For an ordinary bundle $\mathcal{V}$ of size $O(N)$ on $Y$ of dimension $b$,

$$
h^i(Y,\mathcal{V})=O(N^b)\operatorname{rk} \mathcal{V},\qquad
 H^i(Y,\mathcal{V}(j))=0\quad
 \begin{cases}
 i>0 &\text{if }j>CN,\\
 i<b &\text{if }j<-CN .
 \end{cases}
$$

In these vanishing bounds one may use any fixed ample twist. Size bounds add under tensor products, are preserved in order by fixed pullbacks between such varieties, and pass from graded pieces to extensions with the same common bound. A line of numerical norm $O(N)$ has size $O(N)$. The respective bounds for $F_M^*\mathcal{V}$ and $F_{M,*}\mathcal{V}$ are $O(MN)$ and $O(1+N/M)$.

*Proof.* For an $m$-regular bundle take all sections at twist $m$. They give a surjection from a sum of $\mathcal{O}_Y(-m)$ whose kernel is $(m+c)$-regular for a fixed $c$. Indeed the degree-one vanishing for the kernel follows from surjectivity of multiplication by homogeneous polynomials, and the higher vanishings follow from regularity of $\mathcal{V}$ and of $\mathcal{O}_Y$ [75, Tag 089X]. Iterating gives a resolution to any fixed depth by sums of lines $\mathcal{O}_Y(-m-O(1))$. It is locally split at each step. Tensoring with a second bundle and taking the resolution through the dimension of $Y$ bounds regularity by the sum of the two regularities plus a fixed constant, also for the dual. The assertion on filtrations follows from the long exact sequence and its dual-bundle counterpart.

Numerically trivial lines form a bounded family [43, proof of Proposition 6.12], so semicontinuity bounds their regularity uniformly. Express a numerical class in a lattice basis and apply the tensor estimate to chosen representatives and their inverses. This gives the line bound. Apply it to the terms of the pulled-back resolution. For $F_M$ the numerical classes scale by $M$ up to the finite Galois action on the numerical lattice. This proves the pullback estimates, including change of polarization by the identity map.

Positive vanishing follows from regularity and negative vanishing from Serre duality, with the fixed canonical twist absorbed in the bound. For an ample line take a very ample power and treat the finitely many residues separately. Choose the polarization defined over the model when estimating $F_{M,*}\mathcal{V}$. The map is finite flat and the projection formula replaces a twist $j$ by $Mj$. Applying both vanishings gives the asserted size bound, using Serre duality on the target for the dual (the fixed canonical factor pulls back with size $O(M)$).

Finally restrict to a fixed smooth hyperplane section. For $|j|\le CN+1$ the restrictions of $\mathcal{V}(j)$ have size $O(N)$. By induction starting with points, each change of twist by one changes $h^i$ by at most $O(N^{b-1})\operatorname{rk} \mathcal{V}$. Starting at the vanishing end for that $i$ gives the claim. ∎

### 4.2. Restriction and duality

**Lemma 4.3.** Source bundles are preserved by duality, change of twisting gerbes over the base, evaluation in a pointing over the current base, restriction to a fixed smooth subvariety transverse to every stratum of $D$, and restriction to a component of $D$. In the last case use the divisor induced by the other components. The restriction descriptions hold also on strata of a simple normal crossings divisor in a regular ambient scheme, with the numerical bounds measured on the final projective stratum.

*Proof.* Base change gives the assertions for twisting gerbes, pointings and transverse restrictions. Along $D_i$ first restrict to the full inverse image $u_i^{e_i}=0$ and filter by the powers of $(u_i)$. The reduced root divisor contributes the extra gerbe of $e_i$th roots of the normal line. Its layer $a$ adds the $a$th power of the conormal root, of class $-a[D_i]|_{D_i}/e_i$ for $0\le a<e_i$. This costs at most one fixed normal class. Iteration proves the assertion for strata.

For duality write $\mathcal D_i$ for the root divisor $u_i=0$. The dual of $\rho_*W$ is the pushforward of $W^\vee(\sum_i(e_i-1)\mathcal D_i)$. The pairing uses $\rho_*\mathcal{O}(\sum_i(e_i-1)\mathcal D_i)=\mathcal{O}$ and is perfect, since the factor $u_i^{a_i}$ in an invariant generator pairs with $u_i^{e_i-1-a_i}u_i^{-(e_i-1)}$. Taking the weight-zero part for each extra gerbe commutes with duality. The correction adds a bounded numerical class, as required. ∎

<!-- page 24 -->

### 4.3. Regularity of tensor products of total charge zero

Taking invariants and tensoring need not commute. At one root $u^e=x$, invariant generators $u^av$ and $u^{e-a}w$ with $0<a<e$ multiply to $x(v\otimes w)$, while $v\otimes w$ itself is invariant. The discrepancy costs one copy of the divisor, uniformly in $e$. This calculation permits a vanishing argument on a common root stack even though the bundles of interest are formed downstairs.

**Lemma 4.4 (Uniform regularity).** Let $T_j$ be source bundles on twisting gerbes over $Y$ with a common fixed boundary $D$ and a uniform numerical bound in Definition 3.10. Use a finite-field model defining the components of $D$. Pull each $F_{M_j}^*T_j$ to common twisting gerbes over $Y$ by maps to the pulled-back gerbes. Allow $M_j=1$. If

$$
\mathcal{V}=L_0\otimes\bigotimes_j F_{M_j}^*T_j
$$

is neutral, where $L_0$ is a possibly twisted line, then as an ordinary bundle $\mathcal{V}$ has size

$$
O(N),\qquad N=1+\|[L_0]\|+\sum_j M_j .
$$

The constant is independent of the ranks, root and band orders, and lengths of the filtrations.

*Proof.* We first prove negative vanishing before taking root invariants. Let $\pi\colon\mathcal Y\to Y$ be the projection from a root stack with twisting and extra gerbes as above. For $V$ with finite étale monodromy and a line $L$ on $\mathcal Y$ of numerical norm $O(N)$ put $W=V\otimes L(-m)$, with twists pulled back from $Y$. We claim that

$$
H^i(\mathcal Y,W)=0\quad(i<\dim Y,\ m>CN).
$$

For $C$ large the line $L(-m)$ has an antiample descended power by openness of the ample cone. On a connected finite étale cover trivializing $V$, a nonzero section of the line would give a nonzero norm section of a positive power downstairs on $\mathcal Y$. Raising to a further power would give a section of an antiample line on $Y$. This proves the claim in degree zero.

For a surface we use Szpiro's Frobenius criterion for vector bundles [70, §2.1, pp. 178–179] and the iteration in Langer's proof of [46, Theorem 9.1 and Lemma 9.2]. Let $F$ be absolute Frobenius on $\mathcal Y$. It is representable and finite, as one sees on smooth étale charts with the $p$th power automorphism on the tame stabilizers. On these charts the kernel of differentiation consists of $p$th powers, giving an injection

$$
F_*\mathcal{O}_{\mathcal Y}/\mathcal{O}_{\mathcal Y}
      \hookrightarrow F_*\Omega^1_{\mathcal Y/k}.
$$

Moreover $\Omega^1_{\mathcal Y/k}$ embeds into $\pi^*\Omega^1_{Y/k}(\log D)$ by $du_i=(u_i/e_i)d\log x_i$, and hence into a sum of copies of a fixed positive twist. Thus $H^0(\mathcal Y,F^*W\otimes\Omega^1_{\mathcal Y/k})=0$ by the same degree-zero argument, increasing $C$ once. Tensoring the injection by $W$ and using the projection formula shows that $H^1(W)\to H^1(F^*W)$ is injective. This works at every iterate, since the negative class is multiplied by $p$ each time.

For each individual bundle $W$ these groups eventually vanish. Only the initial twist must be uniform. The number of iterations may depend on $W$. The iterated pullbacks of $V$ run through finitely many isomorphism classes since their transition matrices are powered over a finite field. Divide $p^a$ by an exponent $e$ for which $L(-m)^e$ descends to an antiample line. The remainders and factors with finite étale monodromy leave only finitely many bundles to push down by $\pi$. By exactness of pushforward and the projection formula we obtain on $Y$ these fixed bundles tensored by ever higher powers of the antiample line. Their $H^1$ vanishes by Serre duality and Serre vanishing. This proves the claim.

Now pass to the graded pieces in Definition 3.10, which suffices by exactness and Lemma 4.2. Take common divisible root orders on each $D_i$ and a separate pulled-back copy of the extra gerbes for each factor. There are maps to the original roots over $F_{M_j}$, since $F_{M_j}^*D_i=M_jD_i$. Pull back the bundles $V_j\otimes L_j$ defining the pieces along these maps, tensor them together with $L_0$, and push down to $Y$ to obtain $\mathcal{V}'$. The product upstairs is the tensor product of a bundle with finite étale monodromy and a line of numerical norm $O(N)$. Thus $\mathcal{V}'(-m)$ has the vanishings just proved.

<!-- page 25 -->

By adjunction there is a map $\mathcal{V}\to \mathcal{V}'$ which off $D$ is an isomorphism. Indeed the extra gerbe factors are independent, so taking their invariants commutes with this tensor product, and the remaining twisting characters cancel. As both bundles are locally free, we have inclusions

$$
\mathcal{V}\subset \mathcal{V}'\subset \mathcal{V}(aD),
               \qquad a=\sum_j M_j .
$$

For the second inclusion work at the generic point of each $D_i$. For this fixed component write $e_j$ for the root order in the $j$th factor. Its invariant generator costs an exponent $r_j/e_j$ in units of the base parameter, with $0\le r_j<e_j$. In common root coordinates the product of the pulled-back generators differs from the minimal invariant monomial by an integral power of the parameter with exponent $\lfloor\sum_j M_jr_j/e_j\rfloor\le\sum_j M_j$. This gives the claimed bound in codimension one, which suffices by normality.

The first inclusion proves vanishing of $H^0(\mathcal{V}(-m))$. For surfaces, filter $\mathcal{V}(aD)/\mathcal{V}$ by adding one component at a time. Each quotient is a restriction of $\mathcal{V}$ tensored by a line of degree $O(N)$ on that component. By Lemma 4.3, and since Frobenius restricts to Frobenius there, the curve case of the degree-zero argument applies to each quotient. Hence $(\mathcal{V}'/\mathcal{V})(-m)$ has no sections for $m>CN$, after increasing $C$ by a fixed amount. This gives $H^1(\mathcal{V}(-m))\hookrightarrow H^1(\mathcal{V}'(-m))=0$.

The same argument applies to the dual product by Lemma 4.3, and permits an additional fixed canonical twist on either product. Serre duality gives the positive vanishings for both $\mathcal{V}$ and $\mathcal{V}^\vee$. Thus both regularities are $O(N)$, which gives the asserted bound on the size of $\mathcal{V}$. ∎

## 5. Sections of opposite charge on the cross

We now turn the transition matrices at the crossing into a test for addition. Use $h=q+1$ rows with signs $\epsilon_0=1$ and $\epsilon_i=-1$ for $1\le i\le q$. For an array of symbols $\mathbf a=(a_{ij})$, the inputs of interest satisfy

$$
\sum_{j=1}^{s+1} a_{ij}=\epsilon_i\xi
       \quad(0\le i\le q),\qquad \xi\in\mathbb{Z}/n\mathbb{Z}. \tag{5.1}
$$

Write $\bar\xi$ for the image of $\xi$ in $Q_t=(\mathbb{Z}/n)/H_t$, where $H_t=\ker(a\mapsto a\beta_t)$ and $\beta_t$ is the Brauer class of Theorem 3.11. The order of $\beta_t$ is at least $cn$, so $\#H_t\le 1/c$.

**Theorem 5.1.** Assume the geometric data and bounds of Theorem 3.11(i)–(iii), allowing $P$ to be any power of $q$ common to all symbols at each level. The constants below are independent of $P$. There are constants $A\in\mathbb{Z}_{>0}$, $C>0$ and $\delta>0$ depending only on the fixed geometry and the uniform bounds with the following property. Let $s\to\infty$ and let $R$ run through powers of $q$ with $s/R\to0$. If the frames have thickness $d\ge qAR$, then for all sufficiently large $t$ there is a test of the form (2.1) using the letters (3.2). The workspace has dimension $O(R^{2(q+1)})$. Each summand uses nonidentity letters in at most one row. On arrays satisfying (5.1) the rank fraction of the test satisfies

$$
\begin{aligned}
  \rho(T(\mathbf a))&\ge 1-Cs/R &&\text{if }\xi=0,\\
  \rho(T(\mathbf a))&\le 1-\delta &&\text{if }\bar\xi\ne0 .
 \end{aligned}
$$

In Section 12.4 we take $d=t^{14}$, $R\asymp t^{13}$ and $s\asymp t^2$. Thus $qAR\le d$ and $Cs/R\le t^{-10}$ both hold eventually.

<!-- page 26 -->

The two cases in Theorem 5.1 are the zero-sum and charged inputs of Definition 2.6, respectively. The first requires zero sums in the original symbol group. We need no estimate when $0\ne\xi\in H_t$.

The proof occupies this section and Sections 6 and 7. Tensoring the bundles in each row adds their charges. On a thickening of the cross, rows of opposite nonzero Brauer class cannot both have nonzero sections. For comparison we use the same bundle in every row. It need not come from an array. We choose it to have many sections whose evaluation in every fiber is injective. In Section 6 we use this property to detect cohomology classes on diagonals and a Frobenius graph. Section 7 transfers the bound for this bundle to all zero-sum inputs.

### 5.1. Row bundles and comparison of section counts

**Definition 5.2 (Row bundles and reference bundle).** Fix a sufficiently large power $R_0$ of $q$. For a power $R\ge R_0$ of $q$, put $r=R/R_0$. Given an array $\mathbf a$ as in (5.1), use the bundles $U_a=F_{P,*}T_a$ of Theorem 3.11 to define the *row product* $\mathcal{V}_i$ and the *row bundle* $L_i$ by

$$
\mathcal{V}_i=\bigotimes_{j=1}^{s+1} U_{a_{ij}},\qquad
 L_i=F_{R,*}\bigl(\mathcal{V}_i(rH)\bigr).
$$

For the *reference bundle* substitute $\mathcal{O}_X(BH)$ for every $\mathcal{V}_i$, where $B>0$ is an integer of size $O(s)$ to be chosen. Thus in every row we use

$$
L=F_{R,*}\mathcal{O}_X((r+B)H).
$$

Recall $H\cdot H_i=1$ and $H_i^2=0$. The common power $P$ for all symbols ensures that the charge of $L_i$ is $\epsilon_i\xi/(PR)$ modulo $n$. Both $P$ and $R$ are units modulo $n$.

The ratio $(r+B)/R$ tends to $1/R_0$. Keeping this limit positive provides many sections, while making it small ensures their fiberwise independence.

We use the size convention of Section 4, which controls a bundle and its dual. A product is *neutral* if its total charge is zero modulo $n$, so it descends to $X$.

**Lemma 5.3.** Consider tensor products of a bounded positive number of row factors, allowing repetitions and a pullback by $F_q$ on at most one factor, with at least one factor left unpulled.

(i) On $X$, neutral products of the $\mathcal{V}_i$ have size $O(s)$. Neutral products of the $L_i$ are bounded. On each reduced branch, the individual $\mathcal{V}_i,L_i$ satisfy the respective bounds under the pointing, without a charge condition.

(ii) Let $J$ be such a neutral product of the $L_i$, and let $J_{\rm ref}$ be the same product with each $L_i$ replaced by $L$. For each sufficiently large fixed $G$,

$$
\left|\frac{h^0(X,J(GH))}{\operatorname{rk} J}-
 \frac{h^0(X,J_{\rm ref}(GH))}{\operatorname{rk} J_{\rm ref}}\right|=O(s/R).
$$

*Proof.* On the smooth surface, $F_M^*F_{M,*}W$ has a filtration with pieces $W\otimes C$ for ordinary bundles $C$ of size $O(M)$ independent of $W$. For one step $M=q$, filter by powers of the diagonal ideal in $X\times_{F_q,X,F_q}X$. In smooth coordinates this is the augmentation ideal of $\mathcal{O}_X[u,v]/(u^q,v^q)$. Its graded pieces are fixed bundles on the diagonal, where the two pullbacks of $W$ agree. This is the diagonal filtration of [67, Theorem 3.7] for a prime step. The calculation also applies on the gerbe, by the cartesian Frobenius square. For $M=qM'$, peel off the outer $F_q$ and pull the filtration back by $F_{M'}$. This leaves $F_{M'}^*F_{M',*}W$ tensored on each piece with the pullback of a fixed bundle. The size costs add to $O(1+q+\cdots+M/q)=O(M)$ by Lemma 4.2.

For the assertion about the $\mathcal{V}_i$, extract one unpulled $F_{P,*}T_a$ by the projection formula. For example,

$$
U_a\otimes F_q^*U_b
   = F_{P,*}\bigl(T_a\otimes F_q^*(F_P^*F_{P,*}T_b)\bigr).
$$

<!-- page 27 -->

Thus the second factor inside has pieces $F_q^*T_b$ tensored with ordinary diagonal pieces pulled back by $F_q$. In general the other factors inside $F_{P,*}$ are of the form $F_P^*F_{P,*}T_b$, possibly pulled back by $F_q$, since the chosen Frobenius lifts are powers of one map. Each filtered piece inside the pushforward is a neutral tensor of $O(s)$ sources, with possible $F_q$-pullbacks, times $O(s)$ ordinary factors of size $O(P)$. The neutrality follows by multiplying the original total charge by $P$. Lemmas 4.4 and 4.2 give size $O(sP)$ inside and hence $O(s)$ after pushforward. Applying the same argument to the outer Frobenius gives a filtration of $J$ with pieces

$$
F_{R,*}(\mathcal{V}\otimes W_R),
$$

where $\mathcal{V}$ is the corresponding neutral product of the $\mathcal{V}_i$ and $W_R$ is independent of the array, of size $O(R)$ including the $rH$ twists. Each piece is bounded since $s=o(R)$.

On a branch $H_b$, the restriction of a pushforward is the pushforward from $MH_b$ by finite base change, using the pointing. Filtering that thickening gives pushforwards from $H_b$ of the restricted input twisted by powers of the conormal line. All these powers have degree zero. The pointed sources on $H_b$ are bounded by Lemma 4.4. The curve estimates of Lemma 4.2 applied first with $M=P$ and then with $M=R$ give the individual bounds.

For the comparison take $G$ large enough that every pushed piece, including its reference analogue, has vanishing higher cohomology after twisting by $GH$. Write $N=\operatorname{rk} \mathcal{V}$, and choose a smooth very ample divisor $C_0$ on $X$. Generation after twisting $\mathcal{V}$ and $\mathcal{V}^\vee$ by $mC_0$, for some $m=O(s)$, gives injections

$$
\mathcal{O}_X(-mC_0)^{\oplus N}\longrightarrow \mathcal{V}
       \longrightarrow\mathcal{O}_X(mC_0)^{\oplus N}
$$

by choosing sections independent at one point. Tensor through by $W_R(RGH)$. On moving from $-mC_0$ to $mC_0$, each step changes the number of sections per unit rank by $O(R)$, by restriction to $C_0$ and Lemma 4.2. Thus replacing $\mathcal{V}$ by a trivial bundle changes the section count per unit rank by $O(sR)$ before pushforward, or $O(s/R)$ afterwards, as $\deg F_R=R^2$. The same argument applies to the reference product of lines of size $O(s)$. The resulting estimates average over the filtration with identical rank proportions on both sides, since those proportions depend only on the diagonal filtration. This proves the comparison. ∎

Fix $B=O(s)$ large enough that $\mathcal{V}_i^\vee(BH)$ is generated for all zero-sum rows. This is possible by Lemma 5.3 and regularity for a very ample multiple of $H$. For each such row, sections forming a basis at the crossing give an injection

$$
\mathcal{V}_i\longrightarrow \mathcal{O}_X(BH)^{\oplus\operatorname{rk} \mathcal{V}_i} \tag{5.2}
$$

which is an isomorphism near the crossing.

### 5.2. Fiberwise independence for the reference bundle

**Lemma 5.4.** For $R_0$ sufficiently large and fixed, $L$ has no higher cohomology for large $t$. With $V=H^0(X,L)$ we have

$$
\frac{\dim V}{R^2}\longrightarrow
                     \frac{H\cdot H}{2R_0^2}>0 .
$$

Evaluation gives a short exact sequence of vector bundles

$$
0\longrightarrow V\otimes\mathcal{O}_X\longrightarrow L
                \longrightarrow Q\longrightarrow 0 \tag{5.3}
$$

with bounded $Q$.

*Proof.* The cohomology assertions follow from Serre vanishing and Riemann–Roch for $\mathcal{O}_X((r+B)H)$. Factor $F_R=F_{R_0}\circ F_r$. For $B\le r$, the bundle $F_{r,*}\mathcal{O}_X((r+B)H)$ is bounded independently of $R_0$ by Lemma 4.2. This inequality holds eventually for each fixed $R_0$. By dual generation, the bundle embeds as a subbundle of copies of a fixed line bundle $N_0$ chosen independently of $R_0$.

<!-- page 28 -->

A nonzero section of $N_0$ has uniformly bounded order of vanishing at any point. Indeed, over $k=\overline{\mathbb{F}}_p$, restrict to a smooth curve through that point of fixed very ample degree which is not contained in the zero divisor. Take $R_0$ larger than the bound. Then $S=F_{R_0,*}N_0$ has fiberwise injective evaluation. Vanishing on a fiber of $F_{R_0}$ would force membership at its supporting point in the ideal $(u^{R_0},v^{R_0})\subseteq\mathfrak m^{R_0}$ for local parameters $u,v$. Since $L$ is a subbundle of some $S^{\oplus b}$ by finite flat pushforward, it inherits fiberwise injectivity.

The evaluation sequence bounds the regularity of $Q$. For $Q^\vee$, the only additional point is surjectivity on sections of the dual evaluation $L^\vee\to V^\vee\otimes\mathcal{O}_X$ after all sufficiently high twists. Lift such sections first into $(H^0(X,S)^\vee)^{\oplus b}\otimes\mathcal{O}_X$ with the same twist, using a linear splitting, and then into the corresponding twist of $(S^\vee)^{\oplus b}$ by Serre vanishing for the kernel of dual evaluation for the fixed $S$. Restriction to $L$ gives the required lifts with a bound independent of $b$. ∎

### 5.3. The obstruction from opposite charges

Put $D=AH$ and $\Delta=qD$. We choose constants in this order. First fix the bound for $B=O(s)$ and the sufficiently large power $R_0$ for the reference evaluation. Then choose the fixed twist $G$ of Section 6 for the neutral products. Finally take the integer $A$ large enough for the vanishings here and there. All restrictions to these thickenings use the pointing.

**Lemma 5.5.** For a charged input, two rows of opposite signs cannot both have nonzero sections on $D$. In particular

$$
H^0\left(D^h,\ \mathop{\boxtimes}\limits_{i=0}^q
                                  (L_i|_D)\right)=0.
$$

For all inputs, including the reference bundle, $H^0(D,L_i(-wD))=0$ for $w\ge1$. For the reference bundle, $V$ restricts isomorphically to sections on $D$ and on $\Delta$, and for $1\le w<q$ the map

$$
V\otimes H^1(D,\mathcal{O}_D(-wD))
            \longrightarrow H^1(D,L(-wD)) \tag{5.4}
$$

is injective.

*Proof.* One part of one branch detects every section. Indeed, Lemma 5.3 and generation of the dual give a fixed $c\ge0$ such that each row bundle, including the reference bundle, embeds on either reduced branch into a sum of copies of $\mathcal{O}(cH)$. Thus a twist of degree less than $-c$ kills its sections there. The same holds on a multiple of that branch, by filtering in the normal direction. The conormal line has degree zero.

Take $m=c+1$ with $c$ integral, and $A\ge 2m-1$. We claim that

$$
H^0(D,L_i)\longrightarrow H^0(mH_1,L_i)
                 \quad\text{is injective}.
$$

For $D=C+C'$ the kernel sheaf on restricting to $C$ is $L_i|_{C'}(-C)$ by the Cartier equations, even if the two divisors share a component. A section in our kernel therefore lives on $(A-m)H_1+AH_2$ with twist $-mH_1$. On $AH_2$ it vanishes by the degree $-m$ bound. What remains lives on $(A-m)H_1$ with twist $-mH_1-AH_2$, of degree $-A$ on $H_1$. It too vanishes.

A nonzero section on $mH_1$ has a first nonzero normal coefficient of order at most $m-1$. It is nonzero at the generic point of $H_1$, since the coefficient is a section of a bundle on that integral curve. Two such leading coefficients have nonzero tensor product there on $AH_1$, of order at most $2m-2<A$. Hence two nonzero sections on $D$ have nonzero tensor product.

For opposite signs their tensor is a section on $D$ of the neutral bundle $J=L_i\otimes L_j$. By Lemmas 5.3 and 4.2, $H^0(X,J(-D))=H^1(X,J(-D))=0$, so the tensor extends uniquely to a nonzero section $\sigma$ on $X$. Its square $\sigma\otimes\sigma$ is invariant on $D$ under interchanging the two $L_j$ factors. It remains invariant on $X$ since $H^0(X,J^{\otimes2}(-D))=0$. This equality says that all the two-by-two minors vanish, in every characteristic.

<!-- page 29 -->

On the gerbe the resulting map $L_j^\vee\to L_i$ therefore has generic rank one. Its image has a double dual which is a line bundle, as can be checked on regular surface charts [75, Tag 0B3N]. This line has the charge of $L_i$. A line of charge $b$ trivializes the multiplicative cocycle representing $b\beta_t$, by its transition functions. Here $b=\epsilon_i\xi/(PR)$ has nonzero Brauer image, a contradiction. The external product assertion follows by the Künneth formula.

For $w\ge1$ the twist $-wD$ has degree $-wA$ on each branch. Both restrictions to $AH_1$ and $AH_2$ therefore have no sections, and the branches together detect all sections on their union. For the reference bundle the restriction isomorphisms follow from negative vanishing on $X$ for the bounded $L$. Likewise $H^0(D,Q(-wD))=0$ by the restriction sequence with twists $-(w+1)D$ and $-wD$, since $Q$ is bounded. Restrict (5.3) to $D$ and twist by $-wD$. The kernel of (5.4) is the image of $H^0(D,Q(-wD))$, so (5.4) is injective. ∎

## 6. Restriction to Frobenius graphs

Let $Y=\Delta^h$, where $h=q+1$. We call the factor corresponding to row $i$ *slot $i$*. Slot zero is positive and slots $1,\ldots,q$ are negative. Put

$$
\mathcal L=\mathop{\boxtimes}\limits_{i=0}^q(L_i|_\Delta).
$$

All restrictions here use the pointing. For the reference bundle each factor is $L|_\Delta$, with section space $V$. By Lemma 5.5 the charged input loses all the sections on $D^h$. At fixed cochain dimensions, losing sections increases the rank of the map whose kernel they form. To obtain a decrease in rank we use the next differential $d^1:C^1\to C^2$. In a bounded complex of finite-dimensional spaces with $H^{<0}=0$ and $h^j=\dim H^j$, cancellation of the ranks of the earlier differentials gives

$$
\operatorname{rk} d^1=\sum_{j\le1}(-1)^{1-j}\dim C^j+h^0-h^1 . \tag{6.1}
$$

A drop in $h^0$ can be canceled by an equal drop in $h^1$. For instance, consider

$$
0\longrightarrow k\xrightarrow{d^0}k^2\xrightarrow{d^1}k^2,
 \qquad d^1(x,y)=(0,y).
$$

Changing $d^0$ from zero to $u\mapsto(u,0)$ makes both $h^0$ and $h^1$ fall from one to zero, with no change in $d^1$. We must therefore show that $h^0-h^1$ drops. Section 7 constructs the spaces $C^j$ and controls their dimensions.

We shall construct a fixed complex $\mathcal K=[\mathcal A\to\mathcal W]$ in degrees zero and one on $Y$ (Definition 6.5). Write $h^j$ for the dimension of the hypercohomology of $\mathcal K\otimes\mathcal L$. The long exact sequence gives

$$
h^0-h^1=h^0(Y,\mathcal A\otimes\mathcal L)
   -h^0(Y,\mathcal W\otimes\mathcal L)
   -\dim\ker\big[H^1(Y,\mathcal A\otimes\mathcal L)
                \to H^1(Y,\mathcal W\otimes\mathcal L)\big]. \tag{6.2}
$$

We preserve the advantage of the reference bundle in the first term, make the second term nearly independent of the input per unit rank, and make the last term vanish for the reference bundle. This last assertion concerns the kernel on sheaf $H^1$. The cokernel on $H^0$ can still contribute to first hypercohomology.

We use the subbundle of Lemma 5.4 to compute the kernel on $H^1$ of restriction to the graphs below. We then remove it using a single family of line bundles.

<!-- page 30 -->

### 6.1. Restrictions to graphs in the product

**Definition 6.1 (Pair graphs and Frobenius graph).** Let $z=H_1\cap H_2$ be the crossing point. For $\Delta=qD$ and $Y=\Delta^{q+1}$ define closed immersions $\iota:\Delta\to Y$ by their coordinates.

$$
\begin{array}{c|ccc}
  & 0 & j & i\in\{1,\dots,q\}\setminus\{j\} \\ \hline
 \iota_j\quad (1\le j\le q)& \operatorname{id} & \operatorname{id} & z\\
 \iota_F & F_q & \operatorname{id} & \operatorname{id}
\end{array}
$$

We call the images of the $\iota_j$ the *pair graphs* and the image of $\iota_F$ the *Frobenius graph*. In the first row $z$ denotes the constant map.

On the Frobenius graph all $q$ negative slots move by the identity, while $F_q$ on $\Delta$ factors through $D$, since $F_q^{-1}(D)=qD=\Delta$. Each graph has an identity coordinate. For arrays with the prescribed signed row sums (5.1), the two moving charges on a pair graph cancel. On the Frobenius graph the charge $b=\xi/(PR)$ of the positive row pulls back to $qb$. The total charge is $qb+q(-b)=0$ in $\mathbb{Z}/n\mathbb{Z}$. Thus $\iota^*\mathcal L$ extends to an ordinary bundle $M_\iota$ on $X$. For $\iota_j$ take $L_0\otimes L_j$ tensored with the fixed fibers of the other factors at $z$. For $\iota_F$ take $F_q^*L_0\otimes\bigotimes_{j=1}^q L_j$. The pointed Frobenius identification gives the indicated restriction even on the thickening.

Choose a fixed $G$ sufficiently large for Lemma 5.3 on these neutral products, with $\mathcal O_X(GH)$ globally generated. As agreed in Section 5, take $A$ sufficiently large *after* this choice, so that the negative twists used below have vanishing $H^0$ and $H^1$ on the surface.

**Definition 6.2 (Ordinary restriction to the graphs).** Let $\mathcal S$ be a basis of $H^0(X,\mathcal O_X(GH))$. For the $q+1$ maps $\iota$ of Definition 6.1, put

$$
\mathcal W=\bigoplus_{\iota}\bigoplus_{\sigma\in\mathcal S}
          \iota_*\mathcal O_\Delta(GH),
 \qquad
 \rho:\mathcal O_Y\longrightarrow\mathcal W,\qquad
 f\longmapsto(\sigma\cdot\iota^* f)_{\iota,\sigma}.
$$

We call $\rho$ *ordinary restriction*, including the multiplication by the chosen sections $\sigma$.

The uniform bounds on $M_\iota$ give vanishing in degrees zero and one after twisting by $GH-\Delta$. Thus restriction identifies the section spaces on $X$ and $\Delta$, giving

$$
\frac{h^0(Y,\mathcal W\otimes\mathcal L)}{\operatorname{rk}\mathcal L}
  =|\mathcal S|\sum_{\iota}
       \frac{h^0(X,M_\iota(GH))}{\operatorname{rk} M_\iota}.
$$

By Lemma 5.3 these values differ by $O(s/R)$ between a charged array and the reference bundle.

### 6.2. The kernel of ordinary restriction on first cohomology

Let $I$ be the ideal of $D$ in $\Delta$. For the reference bundle, classes in the kernel arise from $H^1(\Delta,I)$. Write $\pi_i:Y\to\Delta$ for the projections. For $\zeta\in H^1(\Delta,I)$, use its image in $H^1(\Delta,\mathcal O_\Delta)$ to form

$$
\eta(\zeta)=\sum_{i=0}^q\epsilon_i\pi_i^*\zeta
       \in H^1(Y,\mathcal O_Y),\qquad
       \epsilon_0=1,\quad \epsilon_j=-1\quad(j>0).
$$

On a pair graph the moving terms cancel and the other terms vanish. On $\iota_F$ the positive term vanishes by restriction through $D$. Here the remaining sum is $-q\zeta=0$ because we are adding cohomology classes over $k$, where $q=0$.

**Lemma 6.3.** For the reference bundle, the kernel of

$$
H^1(Y,\mathcal L)\xrightarrow{\rho}
 H^1(Y,\mathcal W\otimes\mathcal L)
$$

is spanned by $\eta(\zeta)\,v$ for $\zeta\in H^1(\Delta,I)$ and $v\in V^{\otimes h}$.

<!-- page 31 -->

*Proof.* The preceding calculation gives one inclusion. For the converse use Künneth and the restriction boundary

$$
\partial_L:H^1(\Delta,L|_\Delta)\xrightarrow{\sim}
                 H^2(X,L(-\Delta)),
$$

an isomorphism since $H^1(X,L)=H^2(X,L)=0$. Thus a kernel element has one entry per slot,

$$
a_i\in H^2(X,L(-\Delta))\otimes\bigotimes_{b\ne i}V_b,
 \qquad V_b=V.
$$

The subscript on $V_b$ records which evaluation is still to be made.

For use with these coordinates, write $\operatorname{ev}_b$ for evaluation $V_b\otimes\mathcal O_X\hookrightarrow L$ in slot $b$, also on cohomology. Tensoring any of our evaluations with the other factors, twisting by $-\Delta$ and taking $H^2$ preserves injectivity. Indeed the evaluation quotient is bounded by Lemma 5.4, so the resulting quotient has vanishing $H^1$. The same argument applies to the pullback evaluation with target $F_q^*L$ and to multiplication by all $\sigma$ together, using the fixed subbundle $\mathcal O_X\hookrightarrow\mathcal O_X(GH)^{\oplus|\mathcal S|}$. Only boundedly many factors occur. In particular we may discard these joint multiplications *after* taking the restriction boundary.

On $\iota_j$ a degree-one term in a constant slot vanishes. Evaluation of sections in each constant slot is injective even at $z$. Applying the boundary on this graph and using its naturality under multiplication by the sections in the other slots gives

$$
\operatorname{ev}_j(a_0)+\operatorname{ev}_0(a_j)=0
    \quad\text{in }H^2(X,(L\otimes L)(-\Delta))
                          \otimes\bigotimes_{b\ne 0,j}V_b .
$$

Put $U=V\otimes\mathcal{O}_X$ and $Q=L/U$. Project the equality to $H^2(X,(Q\otimes L)(-\Delta))$ in slot zero, suppressing unchanged section factors. The second term dies. The first is the evaluation in slot $j$ of the projection of $a_0$. This evaluation is injective, since its cokernel bundle before twisting is $Q\otimes Q$ and $H^1(X,(Q\otimes Q)(-\Delta))=0$. Thus $a_0$ projects to zero. By the evaluation sequence and $H^1(X,Q(-\Delta))=0$ it has a unique lift

$$
\lambda\in H^2(X,\mathcal O_X(-\Delta))\otimes V^{\otimes h},
 \qquad a_0=\operatorname{ev}_0(\lambda).
$$

Substitute this in every pair identity. Injectivity of evaluation in slot zero with the other factor $L$ gives $a_j=-\operatorname{ev}_j(\lambda)$ for each $j>0$.

After taking the restriction boundary on $\iota_F$, the negative entries all contribute the same evaluation of $-\lambda$, with the sections in slot zero pulled back by $F_q$. Their sum vanishes. For the positive entry, the factorization $\Delta\xrightarrow{F_q|_\Delta}D\hookrightarrow\Delta$ gives the following diagram. Vertical arrows are the restriction boundaries, and we suppress the factors of $V$ in the other slots.

![Diagram on page 31](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/diagram-1.png)

The left square uses restriction, and the right square uses flat pullback of the sequence for $D$. Apply the lower composite to $a_0=\operatorname{ev}_0(\lambda)$. By naturality for evaluation this amounts to applying the same two arrows with scalar coefficients to the first factor of $\lambda$ and then evaluating the pulled-back sections in slot zero. Thus the argument takes boundaries of the *entries* and does not require $\lambda$ itself to lift from $H^1(\Delta,\mathcal O_\Delta)$.

After evaluation in the remaining slots the result vanishes, so the transformed $\lambda$ is zero by injectivity of the evaluations. The last lower arrow of (6.3) with scalar coefficients is injective. In fact the unit $\mathcal O_X\to F_{q,*}\mathcal O_X$ has fixed locally free cokernel by the local monomial basis for Frobenius on a smooth surface. Twist by $-D$ and apply negative vanishing and the projection formula. Consequently $\lambda$ comes from $H^1(\Delta,I)\otimes V^{\otimes h}$ by the boundary of

$$
0\to\mathcal O_X(-\Delta)\to\mathcal O_X(-D)\to I\to0.
$$

<!-- page 32 -->

Multiplying by sections commutes with these boundaries, so the entries $a_i$ are precisely those of a sum of the asserted signed classes. ∎

### 6.3. Eliminating the kernel with a family of line bundles

To make a class $\eta(\zeta)v$ a coboundary, choose a Čech representative $\theta$ of $\eta(\zeta)$ and consider the first-order transition

$$
e_0\longmapsto e_0,\qquad
       e_1\longmapsto e_1+\theta e_0 .
$$

Local sections $e_1v$ then have differences $\theta e_0v$ up to sign. But the extra generator can introduce new first cohomology. We use higher orders to eliminate the new classes, with a cutoff determined by the thickness of $\Delta$.

For each $1\le w<q$ choose a basis of

$$
H^1(\Delta,I^w/I^{w+1})=H^1(D,\mathcal O_D(-wD)).
$$

Index the union of these bases by $x$, writing $w_x$ for the corresponding weight. Cover $\Delta$ by two affine opens, for example the complements of two disjoint hyperplane sections. On the affine overlap lift each basis cocycle to a section $\zeta_x$ of $I^{w_x}$. These are Čech cocycles because there are only two opens. Their classes span $H^1(\Delta,I)$ by the filtration by powers of $I$. In variables $s_x$ of weight $w_x$ the unit

$$
g=1+\sum_x s_x\zeta_x
$$

defines a line bundle with parameters on $\Delta$, since $I^q=0$. Take the external product over the common parameter space, using this line in slot zero and its inverse in every negative slot.

**Definition 6.4 (Distributions of bounded weight).** For a multi-index $\alpha=(\alpha_x)_x$ let $e_\alpha$ be the *distribution* extracting the coefficient of $s^\alpha=\prod_x s_x^{\alpha_x}$ in a polynomial. The action $(s_xe_\alpha)(f)=e_\alpha(s_xf)$ gives $s_xe_\alpha=e_{\alpha-\mathbf u_x}$, where $\mathbf u_x$ is the unit multi-index and a negative index gives zero. This is the divided power convention, with no multiplicity factor in any characteristic. Let $w(\alpha)$ denote the *distribution weight* and $J$ the ideal of $D^h$. Thus

$$
w(\alpha)=\sum_x w_x\alpha_x,\qquad
 J=\sum_{i=0}^q\pi_i^*I\cdot\mathcal O_Y.
$$

On product charts define $\mathcal A$ by the finite sum

$$
\bigoplus_{w(\alpha)<q}
       \big(\mathcal O_Y/J^{q-w(\alpha)}\big)e_\alpha .
$$

If the signed product transition is $\sum_\gamma g_\gamma s^\gamma$, glue by

$$
e_\alpha\longmapsto
             \sum_{\gamma\le\alpha}g_\gamma e_{\alpha-\gamma}.
$$

Indeed $g_\gamma\in J^{w(\gamma)}$, so coefficients in $J^{q-w(\alpha)}$ map into $J^{q-w(\alpha-\gamma)}$ in the indicated summand. Composition is convolution of the coefficients, which gives the cocycle law. The same calculation preserves the filtration by *total weight at least $b$*, given by the images of $J^{\max(0,b-w(\alpha))}e_\alpha$ for all $\alpha$. The step $b=q$ is zero. The constant distribution gives a map $\mathcal O_Y\to\mathcal A$.

On a pair graph use identical charts in the two moving slots and fixed charts at $z$ elsewhere. The transition on distributions is the identity because the two moving factors cancel. On the Frobenius graph use identical charts in the negative slots. Their transition is $g^{-q}=1$ since $I^q=0$, and the positive transition is trivial on $D$. Projection to the coefficient of $e_0$ in these frames therefore gives a map to $\mathcal O_\Delta$ on each graph. It respects the quotient since the discarded coefficient of $e_0$ lies in $J^q$, whose image in $\mathcal{O}_\Delta$ is zero on each graph.

<!-- page 33 -->

**Definition 6.5 (The *complex of restrictions*).** For $\mathcal A$ as in Definition 6.4, let $\widetilde\rho:\mathcal A\to\mathcal W$ have components given by projecting to the coefficient of $e_0$ on each graph and multiplying by $\sigma$, as in Definition 6.2. The complex $\mathcal K$ is $[\mathcal A\xrightarrow{\widetilde\rho}\mathcal W]$ in degrees zero and one.

Thus we have

$$
\mathcal O_Y\xrightarrow{e_0}\mathcal A
            \xrightarrow{\widetilde\rho}\mathcal W,
 \qquad \widetilde\rho\,e_0=\rho .
$$

**Proposition 6.6.** For the reference coefficient $\mathcal L=(L|_\Delta)^{\boxtimes h}$, the maps above induce an isomorphism followed by an injection,

$$
\frac{H^1(Y,\mathcal L)}
      {\operatorname{span}\{\eta(\zeta)v:\zeta\in H^1(\Delta,I),\ v\in V^{\otimes h}\}}
  \xrightarrow[\sim]{e_0}
 H^1(Y,\mathcal A\otimes\mathcal L)
  \xrightarrow{\widetilde\rho}
 H^1(Y,\mathcal W\otimes\mathcal L).
$$

*Proof.* The map induced by $e_0$ kills all classes of Lemma 6.3. Indeed, for $v\in V^{\otimes h}$ the local sections $e_{\mathbf u_x}v$ have differences $\eta(\zeta_x)e_0v$ up to a common sign, by the linear terms in the transitions. It suffices to prove that

$$
H^1(Y,\mathcal L)\xrightarrow{e_0}H^1(Y,\mathcal A\otimes\mathcal L)
$$

is surjective. Indeed $\widetilde\rho\,e_0=\rho$, so Lemma 6.3 bounds the kernel of $e_0$ by the span just shown to vanish under $e_0$. Surjectivity then gives both assertions.

**Two filtrations.** We first fix the total weight $b$ and then filter by distribution order $a$. The differential we need preserves $b$ and lowers $a$ by one. A linear term in $s_x$ lowers the *distribution order* $|\alpha|=\sum_x\alpha_x$ by one and increases the ideal order by at least $w_x$. Passing first to a fixed total weight $b<q$ retains exactly the leading normal layer of this term. On this graded piece of $\mathcal A\otimes\mathcal L$ let $F_a$ denote the subsheaf of distribution order at most $a$, with $F_{-1}=0$. Write $w_i$ for the order along $D$ in slot $i$. Then $G_a=F_a/F_{a-1}$ is the sum of

$$
e_\alpha\mathop{\boxtimes}\limits_{i=0}^q (L(-w_iD)|_D),
 \qquad |\alpha|=a,\quad w(\alpha)+\sum_i w_i=b,\quad w_i\ge0 . \tag{6.4}
$$

Indeed the graded pieces for the powers of $J$ are external products of those for $I$, by tensoring filtered spaces over $k$. The diagonal part of the distribution transition is the identity.

In computing $H^*(G_a)$, Künneth gives the following choices in each slot,

$$
\begin{array}{ll}
 \text{degree zero:}& V\ \text{at weight zero only},\\
 \text{degree one:}& H^1(D,L(-wD)|_D)\ \text{at weight }0\le w<q .
 \end{array}
$$

This uses Lemma 5.5 and the tensor product of affine Čech complexes over $k$. Use the connecting map followed by projection,

$$
d:H^j(G_a)\xrightarrow{\partial}H^{j+1}(F_{a-1})
                      \longrightarrow H^{j+1}(G_{a-1}).
$$

Only the linear terms of the transition can lower order by exactly one. Thus $d$ is the sum over $i,x$ of replacing $e_\alpha$ by $e_{\alpha-\mathbf u_x}$ and cupping in slot $i$ by $\epsilon_i[\zeta_x\bmod I^{w_x+1}]$, with the tensor complex sign. We show that for $a>0$ the sequence

$$
H^0(G_{a+1})\xrightarrow{d}H^1(G_a)\xrightarrow{d}H^2(G_{a-1})
$$

is exact. The composite is zero by the long exact sequence for $F_a$.

<!-- page 34 -->

**Cancellation in positive order.** In slot $i$ call the image of $V$ under cup product with $\epsilon_i[\zeta_x\bmod I^{w_x+1}]$ the *copy indexed by $x$*. By (5.4) these copies of $V$ are independent at each weight $w_x$. Split off a complement at each weight, including the whole degree-one space at weight zero. For a degree-one cycle of order $a>0$, every complement component vanishes. In fact, for a coefficient at $e_\alpha$ in the complement in slot $i$, choose $x$ with $\alpha_x>0$ and $j\ne i$. In the two-slot component with this complement at $i$ and copy $x$ at $j$, the coefficient at $e_{\alpha-\mathbf u_x}$ reads exactly the original coefficient up to sign.

Group the remaining terms at $e_\alpha$ in copy $x$ by $\beta=\alpha+\mathbf u_x$, so $|\beta|=a+1\ge2$ and $w(\beta)=b$. For each $\beta$ we obtain the augmented cochains of a graph with coefficients $W=V^{\otimes h}$,

$$
W\longrightarrow W^{\{\mathrm{vertices}\}}\longrightarrow
 W^{\{\mathrm{edges}\}},\qquad
 v\longmapsto(v)_{i,x},\quad Z\longmapsto(Z_{j,y}-Z_{i,x}) . \tag{6.5}
$$

A vertex $(i,x)$ records the signed cup copy $x$ in slot $i$ at $e_{\beta-\mathbf u_x}$. Here $x$ ranges over the support of $\beta$ and $i$ over all $h$ slots. The first arrow cups $e_\beta v$ in every slot. Join $(i,x)$ to $(j,y)$ for $i<j$ if $\beta\ge\mathbf u_x+\mathbf u_y$, allowing $x=y$.

Indeed coherent $H^2$ on one curve vanishes. Project in the two degree-one slots $i,j$ onto copies $x,y$ at $e_{\beta-\mathbf u_x-\mathbf u_y}$. This summand determines the edge and $\beta$. Only its two ends contribute. Cupping at $i$ before an occupied $j$ gives a plus, at $j$ after an occupied $i$ a minus. No complement can occur in the image of the retained summands, and even for $x=y$ the coefficient is one up to sign, since $s_x e_{2\mathbf u_x}=e_{\mathbf u_x}$.

For $\beta=2\mathbf u_x$ with $2w_x<q$, every pair of slots gives an edge. Its value is a difference even in characteristic two. Figure 6.1 shows the case $q=3$, $w_x=1$. Compare this with $\beta=\mathbf u_x+\mathbf u_y$ for a second index $y$ of weight one. Now the vertices $(0,x)$ and $(0,y)$ have no edge between them, but the path

$$
(0,x)\longrightarrow(1,y)\longrightarrow(2,x)\longrightarrow(0,y)
$$

forces their values to agree.

![Figure 6.1](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-6.1.png)

**Figure 6.1.** The graph in (6.5) for four slots. In (a) every two vertices are adjacent. In (b) an edge must change both the slot and the index. The highlighted path shows how to change the index and return to the original slot.

In general the graph is connected. For each $x$ in the support choose $y$ with $\beta\ge\mathbf u_x+\mathbf u_y$. A third slot $j$ joins $(i,x)$ and $(i',x)$ through $(j,y)$. Vertices with distinct indices in different slots are adjacent. Hence the cycles are the constant functions, also in characteristic two. These are precisely the image of the first arrow in (6.5). This proves exactness at $H^1(G_a)$ for $a>0$.

**Lifting from the graded pieces.** At fixed total weight $b$, consider a class in $H^1(F_a)$ with $a>0$. Its image in $H^1(G_a)$ is killed by $d$, so equals $d u$ for some $u\in H^0(G_{a+1})$. Subtract $\partial u$ in $H^1(F_a)$. This does not change the class in $H^1(F_{a+1})$, and the difference comes from $H^1(F_{a-1})$. Descending from the largest order proves that $H^1(F_0)$ surjects onto first cohomology at weight $b$.

<!-- page 35 -->

It remains to lift through the total weight filtration. A generator of $H^1(F_0)$ has one slot in $H^1(D,L(-bD)|_D)$ and section factors $V$ elsewhere. The degree-one factor lifts to $H^1(\Delta,I^b L|_\Delta)$ because $H^2(\Delta,I^{b+1}L|_\Delta)=0$. The sections already lift to $\Delta$. Their external product times $e_0$ therefore lifts the generator to the step of total weight at least $b$. Its image in the whole sheaf comes from $H^1(Y,\mathcal L)$. Subtracting these lifts successively for $b=0,\ldots,q-1$ gives surjectivity, as required. ∎

**Corollary 6.7.** There is a constant $\eta>0$ such that for every sufficiently large $t$ and every charged array,

$$
\left(\frac{h^0-h^1}{\operatorname{rk}\mathcal L}\right)_{\rm ref}
 \ \ge\
 \left(\frac{h^0-h^1}{\operatorname{rk}\mathcal L}\right)_{\rm charged}+\eta .
$$

Here $h^j=\dim\mathbb H^j(Y,\mathcal K\otimes\mathcal L)$.

*Proof.* In the charged case the filtration (6.4), now with $L_i$ in slot $i$, gives $H^0(Y,\mathcal A\otimes\mathcal L)=0$. A positive $w_i$ precludes sections in that slot, and if all $w_i=0$ the opposite charges preclude simultaneous sections by Lemma 5.5. For the reference bundle the $e_0$ image of $V^{\otimes h}$ survives already at total weight zero, giving at least $(\dim V)^h$ sections. As $\operatorname{rk} L=R^2$ and $\dim V\asymp R^2$, their contribution per unit rank is bounded below by a positive constant. The graph section counts per unit rank differ by $O(s/R)=o(1)$. In (6.2) the kernel term vanishes for the reference bundle by Proposition 6.6 and can only decrease the charged value. Thus if $c>0$ is the lower bound above, the difference per unit rank is at least $c-O(s/R)$. We may therefore take $\eta=c/2$ for all sufficiently large $t$. ∎

## 7. Constructing the square matrix for the rank test

Corollary 6.7 compares cohomology. A test in the sense of Section 2 must compare ranks of square matrices, using a fixed recipe in the transition coefficients of the frames. First we find a differential whose rank increases with $h^0-h^1$. We then express a restriction of that differential in frame coordinates. The choice of a square submatrix will be made entirely in the reference complex, before any symbols are specified. We pad by zeros for indices absent in frame coordinates.

### 7.1. A differential on the two branches

Recall that $\mathcal K=[\mathcal A\to\mathcal W]$ is fixed on $\Delta^h$, whereas $\mathcal L=\boxtimes_{i=0}^q (L_i|_\Delta)$ varies with the array. Set

$$
d_* = RqA\le d,\qquad
 f=F_R|_{d_*H}\colon d_*H\longrightarrow\Delta,\qquad
 \pi=f^{\times h}.
$$

Restrict the frames to $d_*H_i$. At the corner this drops all multiples of $x^{d_*}$ or $y^{d_*}$ since $d_*\le d$. As $F_R^{-1}(\Delta)=d_*H$ scheme-theoretically, $f$ is finite flat of degree $R^2$ by base change. In the pointing, $L_i|_\Delta=f_*(\mathcal{V}_i(rH)|_{d_*H})$. Finite pushforward on a product commutes with external products, as one sees on affine opens. The projection formula therefore identifies the hypercohomology of $\mathcal K\otimes\mathcal L$ on $\Delta^h$ with the hypercohomology on $(d_*H)^h$ of

$$
\pi^*\mathcal K\otimes\boxtimes_{i=0}^q
             \bigl(\mathcal{V}_i(rH)|_{d_*H}\bigr).
$$

To compute by ordinary sections on the branches, we first replace $\mathcal K$ by a complex of sums of positive powers of the ample line $\mathcal H=\boxtimes_{i=0}^q\mathcal O_\Delta(H)$. The graph sheaves need not have finite locally free resolutions. We use that $\Delta^h$ is a projective local complete intersection in $X^h$, cut out by the Cartier equations in the separate factors. It is Gorenstein, so $\mathbb D=\mathbf R\mathcal H\!om(-,\mathcal O_{\Delta^h})$ gives biduality on bounded coherent complexes [75, Tags 0BVA, 0FVV, 0BFQ and 0A89].

<!-- page 36 -->

Represent $\mathbb D\mathcal K$ by a bounded complex $T^\bullet$ of coherent sheaves [75, Tag 0FDB]. Construct a resolution $\phi:Q^\bullet\to T^\bullet$ from above by sums of negative powers of $\mathcal H$. Take $Q^j=0$ above the last term of $T^\bullet$. Descending in $j$, choose a finite sum $Q^j$ of this form mapping onto

$$
\{(a,b)\in T^j\oplus Q^{j+1} :
              d_T a=\phi^{j+1}b,\ d_Q b=0\}.
$$

This is possible by generation after ample twist. The projections give $\phi^j$ and $d_Q^j$, and the surjections say that every cycle of the cone of $\phi$ is locally a boundary. Dualizing $Q^\bullet$ termwise computes the derived dual, as may be checked on affines. The resulting bounded-below complex represents $\mathcal K$. Retain its terms through degree two, calling the quotient $\mathcal P^\bullet$. The discarded subcomplex begins in degree three, so even after flat pullback and tensoring by our bundles this preserves hypercohomology in degrees at most one.

Write $Y_j=d_*H_j$ for $j=1,2$ and $Z=Z_{d_*}=Y_1\cap Y_2=\operatorname{Spec} k[x,y]/(x^{d_*},y^{d_*})$. Each summand $\mathcal H^e$ in $\mathcal P^\bullet$ now gives one bundle per slot,

$$
B_{i,e}=\mathcal{V}_i((r+Re)H)|_{d_*H}.
$$

For these bundles use the exact sequence

$$
0\to B_{i,e}\to B_{i,e}|_{Y_1}\oplus B_{i,e}|_{Y_2}
   \xrightarrow{\ \partial\ } B_{i,e}|_Z\to 0,
 \qquad \partial(u,v)=u|_Z-v|_Z. \tag{7.1}
$$

Exactness follows from $(x^{d_*})\cap(y^{d_*})=(x^{d_*}y^{d_*})$ at the crossing. Take the last two terms in degrees zero and one, form external products over the slots, and totalize over the slot degrees and the degree of the summand in $\mathcal P^\bullet$ with the usual tensor signs. The differential from $\mathcal P^\bullet$ acts by the same line bundle maps restricted to each piece. Write $\mathcal{V}=(\mathcal{V}_0,\ldots,\mathcal{V}_q)$ for the list of row products and $C^\bullet(\mathcal{V})$ for the complex obtained after taking global sections.

Put $b_i=\operatorname{rk} \mathcal{V}_i$ and $\mu_{ij}=\deg(\mathcal{V}_i|_{H_j})/b_i$. Both $\mathcal{V}_i|_{H_j}$ and its dual are generated after a twist by $O(s)H$ by Lemma 5.3, so $|\mu_{ij}|=O(s)$. The layers on $Y_j$ of $B_{i,e}$ are

$$
\mathcal{V}_i|_{H_j}\otimes\mathcal O_{H_j}((r+Re)H-vH_j),
 \qquad 0\le v<d_* .
$$

Since $H\cdot H_j=1$, $H_j^2=0$ and $s=o(R)$, each is a quotient of a sum of lines of degree greater than $2g(H_j)-2$ for large $t$. Thus higher cohomology vanishes. The corner is finite, and Künneth now shows that $C^\bullet(\mathcal{V})$ computes the required hypercohomology through degree one. Riemann–Roch gives

$$
\frac{h^0(Y_j,B_{i,e}|_{Y_j})}{b_i}
    =d_*\bigl(r+Re+1-g(H_j)+\mu_{ij}\bigr),\qquad
 \frac{h^0(Z,B_{i,e}|_Z)}{b_i}=d_*^2 .
$$

For the reference bundle we have $b_i=1$ and $\mu_{ij}=B=O(s)$. After division by $R^2$ these expressions are bounded and vary by $O(s/R)$. Taking products and summing over the fixed finite list of summands, the same holds for every term dimension normalized by

$$
U(\mathcal{V})=\operatorname{rk}\mathcal L=R^{2h}\prod_i b_i.
$$

Let $\Phi_{\mathcal{V}}$ be the differential $C^1(\mathcal{V})\to C^2(\mathcal{V})$, let $\Phi$ be its reference counterpart and put $N_{\rm ref}=\operatorname{rk}\Phi$. The complex $C^\bullet(\mathcal{V})$ has no negative cohomology since $\mathcal K$ starts in degree zero. Thus (6.1), Corollary 6.7 and the dimension estimates give fixed $\eta,C>0$ such that for every charged array and all large $t$,

$$
\frac{\operatorname{rk}\Phi_{\mathcal{V}}}{U(\mathcal{V})}+\eta
       \ \le\ \frac{N_{\rm ref}}{R^{2h}}\ \le\ C . \tag{7.2}
$$

In particular $N_{\rm ref}\ge\eta R^{2h}$, since the growing Brauer order ensures the existence of charged arrays. In the frame coordinates below, $M$ is the tensor product of the cell memories. Thus $U(\mathcal{V})=R^{2h}\dim M$ normalizes the full complex, whereas the desired square matrix has side $N_{\rm ref}\dim M$.

<!-- page 37 -->

### 7.2. Inserting the frames

**Definition 7.1 (Framed complex).** For an array $\mathbf a$, write $M_i=M_t^{\otimes(s+1)}$ for the tensor product of the memories in row $i$ and $M=\bigotimes_i M_i$. To form the *framed complex* from $C^\bullet(\mathcal{V})$, in each slot of (7.1) replace $\mathcal{V}_i|_{Y_j}$ on the branch by

$$
M_i\otimes\mathcal O_{Y_j}(-(s+1)D_0).
$$

On $Z$ use the second frame as a basis. We subtract the second restriction from the first, both expressed in that frame. For row $i$ the difference map is

$$
(u,v)\longmapsto
  \left(\bigotimes_{l=1}^{s+1}
     (e_{a_{il},2}^{-1}e_{a_{il},1})|_Z\right) u|_Z-v|_Z .
$$

Keep the fixed line bundle maps. Write $\Psi$ for the differential in degree one.

We have $\dim M_i=b_i$. The replacement on $Y_j$ maps into $\mathcal{V}_i|_{Y_j}$ by the tensor product of the frames of Theorem 3.11. This map is injective since it is invertible at the crossing and $Y_j$ has just one associated point, the generic point of $H_j$. Indeed it is a Cartier divisor with irreducible support on a smooth surface. The restricted coefficients are exactly those of (3.2) with both exponents below $d_*$. The formula uses only the forward transition. These maps and the fixed line bundle maps give a subcomplex of $C^\bullet(\mathcal{V})$ by left exactness of sections and exactness of tensor products over $k$.

The term of the framed complex in degree $j$ is $C_{\rm fr}^j\otimes M$ for a fixed scalar space $C_{\rm fr}^j$. Write $C_{\rm ref}^j$ for the corresponding reference term. After division by $R^{2h}$ the scalar dimensions satisfy the same comparison with the reference dimensions. Indeed the frame domain adds a twist $-(s+1)D_0$ of degree $O(s)$ on each reduced branch before the common twists. The differential $\Psi$ has rank at most $\operatorname{rk}\Phi_{\mathcal{V}}$. For example, write $\sigma$ for scalar restriction from the first branch and $m_f$ for multiplication by $f$ on $Z$. Up to the sign in the total complex, slot $i$ contributes

$$
\sum_{\substack{\alpha_l,\gamma_l\ge0\\
          \sum_l\alpha_l<d_*,\ \sum_l\gamma_l<d_*}}
  \left(\bigotimes_{l=1}^{s+1}u_{a_{il},\alpha_l,\gamma_l}\right)
       \otimes\left(m_{x^{\sum_l\alpha_l}y^{\sum_l\gamma_l}}\circ\sigma\right)
$$

with identities on the other memories. The second restriction uses the identity on every memory. All the remaining maps act on scalar coordinates. Thus $\Psi$ has the form (2.1) with rectangular scalar matrices independent of the symbols.

### 7.3. A fixed choice of rows and columns

For zero row sums in $\mathbb{Z}/n\mathbb{Z}$ the bundles $\mathcal{V}_i$ descend to $X$, but even the all-zero array need not give the reference lines. We compare them by expansions at the crossing. Restrict the map (5.2) to both branches and their intersection. It is invertible at the crossing, hence injective on each piece. For each zero-sum array $\mathbf a$, composing the frames with these restrictions gives the commutative square

![Diagram on page 37](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/diagram-2.png)

Each scalar basis vector gives a block, a copy of $M$. The vertical maps depend on the symbols. We shall order the bases so that every vertical map preserves the index of the first nonzero block. This will let us choose columns using $\ker\Phi$ and rows using $\operatorname{im}\Phi$ once for all arrays.

<!-- page 38 -->

Choose fixed local trivializations of the scalar lines at the crossing. Order the surviving monomials in the completed branch and corner rings by total degree, breaking ties lexicographically. Expansion there detects a section, since completion is faithful on the stalk and every associated point of the piece specializes to the crossing. Choose echelon bases of the scalar section spaces indexed by the first monomials of their expansions. On any piece, multiplication by a matrix of series with invertible constant coefficient leaves the first monomial of a nonzero vector unchanged. The embeddings above therefore preserve the first nonzero block index, where the block carries the memory. This property passes to tensor products with lexicographically ordered indices, by triangularity with invertible diagonal blocks, and to direct sums in fixed summand order.

Consequently the scalar indices in degrees one and two of the framed complex are subsets $I'\subset I$ and $J'\subset J$ of the corresponding reference indices. This inclusion follows already by considering the all-zero array. The spaces $C^j_{\rm fr}$ depend only on the common frame domains, so the same indices $I',J'$ work for every array. For a subspace $S$ write $\operatorname{in}(S)$ for the set of first nonzero indices of its nonzero vectors. Put

$$
I_0=I\setminus\operatorname{in}(\ker\Phi),\qquad
 J_0=\operatorname{in}(\operatorname{im}\Phi).
$$

Both have cardinality $N_{\rm ref}$ by elimination. For instance, with the row matrix $[\,1\ \ 1\,]$ ordered from left to right, the kernel starts in column one. Although either column would give rank one here, an invertible lower triangular change can erase the first column,

$$
[\,1\ \ 1\,]\begin{pmatrix}1&0\\-1&1\end{pmatrix}=[\,0\ \ 1\,].
$$

We keep column two. In general use the $I_0$ block columns and $J_0$ block rows of $\Psi$, inserting zero blocks for missing indices. This gives a square test on $k^{N_{\rm ref}}\otimes M$ with the same restriction on how it reads each cell. Here $\dim W=N_{\rm ref}=O(R^{2h})$ by the reference dimension bound.

*Conclusion of the proof of Theorem 5.1.* For zero row sums, commutativity of (7.3) gives

$$
\iota^1_{\mathbf a}(\ker\Psi)\subseteq(\ker\Phi)\otimes M,\qquad
 \iota^2_{\mathbf a}(\operatorname{im}\Psi)\subseteq(\operatorname{im}\Phi)\otimes M .
$$

The first block indices of $S\otimes M$ are those of $S$, as one sees by applying a linear functional nonzero on the leading block and, conversely, by using pure tensors. Hence no kernel vector can start in $I_0$, and every nonzero image vector starts in $J_0$. Restriction to the present selected columns is injective, and projection to the selected rows is injective on the image. The resulting rank is exactly $|I_0\cap I'|\dim M$. Its fractional loss is bounded by

$$
\frac{|I\setminus I'|}{N_{\rm ref}}
   =\frac{O(R^{2h}s/R)}{N_{\rm ref}}=O(s/R).
$$

For charged arrays the test has rank at most $\operatorname{rk}\Phi_{\mathcal{V}}$. Since $U(\mathcal{V})=R^{2h}\dim M$, Equation (7.2) bounds its rank fraction by $1-\eta/C$. This proves both assertions. ∎

The uniform threshold of Corollary 2.14 allows a smaller thickness than we shall need in the proof of the surface theorem.

**Corollary 7.2.** Fix the geometry and uniform bounds of Theorem 3.11(i)–(iii) and an upper bound for $t^{-1}\log\dim M_t$. In (ii) allow any power $P$ of $q$ common to the symbols at each level. There is a constant $C_*>0$ such that for any polynomially bounded sequence of thicknesses $d\ge C_*t^4$, conditions (i)–(iv) of Theorem 3.11 with this choice of $P$ cannot hold simultaneously. It suffices in (iv) to have subexponential list length and block dimensions, provided the coefficient errors for each symbol vanish on a common subspace of relative codimension at most $\eta_t\le t^{-10}$ as in Definition 2.3(iii). In particular one can allow individual coefficient errors smaller than every inverse power of $t$, uniformly in all coefficients and symbols.

<!-- page 39 -->

*Proof.* In the individual error version, intersect the $d^2$ kernels before closure. Since $d$ is polynomially bounded, the resulting codimension fraction is at most $t^{-10}$ eventually. Recall that $Q=(\mathbb{Z}/n)/H_t$. Since $c\ell^t\le |Q|\le\ell^t$, the ratio $\log\dim M_t/\log|Q|$ has a fixed upper bound for large $t$. Let $\varepsilon>0$ be the uniform threshold of Corollary 2.14 for this bound and our characteristic. The logarithms of the list length and maximum template dimension, divided by $\log|Q|$, tend to zero by Definition 2.3.

Take $R$ the largest power of $q$ with $qAR\le d$, so $R>d/(q^2A)$. Choose $s$ a power of two between $C_1t$ and $2C_1t$ and put $a=\lfloor(s+1)/h\rfloor$. Theorem 5.1 gives a charged loss $\delta\in(0,1)$ independent of $C_1$ and $C_*$. Fix $C_1$ large enough that $-C_1\log(1-\delta)>h\log\ell$. Then $s^2|Q|(1-\delta)^a\to0$. The perturbation term $s^4\eta_t$ is $O(t^{-6})$ by the common kernel bound. For the zero-sum corank fraction $f=O(s/R)$ we have

$$
s^2 a f=O(s^4/R)=O(C_1^4/C_*),
$$

with constants independent of $C_*$. Choose $C_*$ so large that this term is less than $\varepsilon/2$ for all large $t$. The sum of the three terms is then below $\varepsilon$, contrary to Corollary 2.14. ∎

<!-- page 40 -->

## Part II. The geometric construction and the proof for surfaces

We now prove Theorem 3.11. To obtain the rank gap we need a surface carrying a Brauer class of large order. To approximate the matrices we need a surface on which the class vanishes. We construct both in one family and compare the changes of frame on the two fibers. Section 12.4 concludes the proof of Theorem 1.1.

## 8. A semistable model of a pencil of surfaces

We start with the surface $X_0/k$ of Lemma 3.1 and its integral Frobenius-fixed class $\gamma$. In the geometrically connected case of Section 1.3 we have $X_0=S_k$. The rational image of $\gamma$ is nonzero and orthogonal to all geometric divisors. We deform a projection of $X_0$ with added planes (Figure 1.4). At the left endpoint $l$ we need a Brauer class of large order on one component. At the right endpoint $r$ we need the transported absolute class to come from a divisor, which we pull back from a Hermitian surface. Both properties survive a generically finite change of the family. This lets us build a tower of curves before choosing the left component.

### 8.1. The two endpoints

**Definition 8.1 (Hermitian surface).** Let $a=p^e$ with $e\ge1$ and write $\bar u=u^a$ for conjugation in $\mathbb{F}_{a^2}/\mathbb{F}_a$. A *Hermitian surface* in $\mathbb{P}^3_k$ is the base change of the zero locus of a nondegenerate Hermitian form over $\mathbb{F}_{a^2}$. Its equation is

$$
\sum_{i,j=0}^3 h_{ij}u_i^a u_j=0,\qquad
 h_{ij}\in\mathbb{F}_{a^2},\quad h_{ji}=\overline{h_{ij}},\quad
 \det(h_{ij})\ne0.
$$

In an orthogonal basis we can scale each vector to have norm one since the norm $\mathbb{F}_{a^2}^\times\to\mathbb{F}_a^\times$ is surjective. The equation becomes $\sum_{i=0}^3 u_i^{a+1}=0$. The partial derivatives $u_i^a$ have no common projective zero, so the surface is smooth.

Project a high embedding of $X_0$ finitely and birationally to a surface in $\mathbb{P}^3$. Indeed a general center misses $X_0$, and the projection is finite since it pulls back the hyperplane class to an ample class. For a fixed general point it misses even the closed union of the secants through that point, of dimension at most three, and its tangent plane. This gives a singleton reduced fiber and hence generic degree one. Multiply the equation of the image by distinct general linear forms to reach degree $a+1$ with $a$ a sufficiently large power of $p$. Let $W$ be the pencil joining this reduced surface at $l$ to the smooth Hermitian surface at $r$ given in affine coordinates by

$$
z^a-z=x^a y-x y^a .
$$

In homogeneous coordinates the form $z^a w-zw^a-x^a y+xy^a$ becomes a nonsingular Hermitian form over $\mathbb{F}_{a^2}$ after multiplication by a nonzero scalar of trace zero to $\mathbb{F}_a$. Thus this model is isomorphic over $\mathbb{F}_{a^2}$ to the diagonal surface of Section 1.3. Choose $a$ large enough to add at least one plane, so the two equations are linearly independent. The family is flat and is smooth with geometrically connected fibers near $r$.

For unirationality see Shioda and Katsura [65, proof of Theorem 4.1, pp. 112–113], who trace the odd characteristic construction to Shioda. We use the substitution in Katsura [40, proof of Corollary 5.3]. It gives a purely inseparable parametrization also in characteristic two. In the chart $w=1$ take

$$
x=u^a,\qquad y=(v^a-v)/(u^{a^2}-u),\qquad z=v-uy.
$$

Indeed $z^a-z=v^a-v-u^ay^a+uy=u^{a^2}y-u^ay^a=x^ay-xy^a$. Adjoining the $a$th root $u$ to the image field recovers $v$, so this field has transcendence degree two. In particular

$$
\operatorname{Br}(W_r)[n]=0\qquad(n=\ell^t). \tag{8.1}
$$

<!-- page 41 -->

Pullback to $k(u,v)$ is injective on this group by Brauer injectivity on the regular surface, Kummer theory and invariance under purely inseparable extensions [13, Theorem 3.5.4], [75, Tag 03SI]. The pullback is unramified at every prime divisor of $\mathbb{P}^2$ by properness of $W_r$, so belongs by purity [13, Corollary 3.7.3, (3.13)] to $\operatorname{Br}(\mathbb{P}^2)[n]=0$ by the projective bundle formula. Injectivity now gives $\operatorname{Br}(W_r)[n]=0$. By the Kummer sequence every class in $H^2(W_r,\mu_n)$ therefore comes from a divisor.

This explains the choice of the Hermitian surface. The pencil requires a smooth member in $\mathbb{P}^3$ of sufficiently high degree. The only further property of this member used in the proof is that the classes transported to it come from divisors modulo $n$ (Lemma 10.3).

We allow finite changes of the parameter curve, writing $T$ for the new smooth projective connected base, $W$ for the base change and $l,r$ for chosen points above the original endpoints. Write $T_{(l)}$ for the spectrum of the strict henselization at $l$ and use the same subscript for base change to this trait.

**Definition 8.2 (Full level $\ell$).** A *full level $\ell$* on a smooth proper family of curves $f\colon C\to S$ is a trivialization of its degree-one étale cohomology local system $R^1f_*\mathbb{F}_\ell$.

**Proposition 8.3.** After a finite change of base there is a regular projective threefold $Y$ over $T$ with the following properties.

(i) $Y/T$ is strictly semistable, with smooth geometrically connected generic fiber, and is smooth near $r$. A rational map $\rho\colon Y\dashrightarrow W$ over $T$ is a morphism near $r$, dominant and generically finite on the fibers there.

(ii) Over an open $T^+\subset T\setminus\{l\}$ containing $r$ there is a tower $Y^\circ\to S^\circ\to T^+$ of smooth affine curves with geometrically connected fibers. We call the fibers of $Y^\circ\to S^\circ$ the *upper curves* and those of $S^\circ\to T^+$ the *lower curves*. Each step has a section and a smooth proper compactification with disjoint labeled puncture sections and full level $\ell$. The complement of $Y^\circ$ in $Y_{T^+}$ is a relative simple normal crossings divisor. Its closure together with the reduced fibers outside $T^+$ has simple normal crossings on $Y$.

(iii) There are Frobenius-fixed classes $\omega\in H^2(W_{(l)},\mathbb{Z}_\ell(1))$ and $\eta\in H^2(Y_{(l)},\mathbb{Z}_\ell(1))$ after a finite extension of the field of definition. The class $\omega$ has degree zero on every curve in $W_l$, and $\eta=\rho^*\omega$ wherever $\rho$ is defined. For some component $V$ of $Y_l$ the reduction of $\eta|_V$ modulo $n=\ell^t$ has Brauer image of order at least $c n$ for a fixed $c>0$, also after point blowups of $V$.

In Figure 8.1 the left fiber $W_l$ contains the image of $X_0$ and the extra planes. A valuation over that image will select $V$ in the new fiber. At the right the morphism $Y_r\to W_r$ will pull back the divisor class.

![Figure 8.1](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-8.1.png)

**Figure 8.1.** The dashed arrows are rational maps. The map $\rho$ is a morphism near the right fiber, where the arrow is solid. At the left we detect the class on $V$ by a valuation over the generic point of the image of $X_0$. At the right the vertical map pulls divisor classes back from $W_r$.

<!-- page 42 -->

### 8.2. A tower with level near the Hermitian surface

Three features of the tower will matter in Section 10. The sections split the Leray calculation. The levels and labeled punctures give the $\ell$-group monodromy needed to split a gerbe on a cover of controlled degree. The normal crossings boundary lets us extend the resulting bundles using roots of its components.

**Lemma 8.4.** On a smooth connected projective surface a general pencil in a sufficiently high multiple of a very ample class has transverse base locus and integral members of arithmetic genus at least two, each smooth or with just one ordinary node.

*Proof.* High multiples separate two-jets and pairs of first jets at distinct points, uniformly by the Hilbert scheme of bounded length subschemes. At a specified point singularity imposes three conditions and degeneracy of the quadratic term imposes one more. In characteristic two the latter condition is vanishing of the mixed coefficient. Two distinct singular points impose six conditions. Allowing the points to vary gives codimension at least two in either case. A general line avoids these loci, and two general generators meet transversely by Bertini.

Write $A$ for the total class. If a member decomposes as $D+D'$ with both parts nonzero, they have no common component by the singularity bound. Choose $D$ with $A\cdot D\le A^2/2$. The index theorem gives

$$
D\cdot D'\ge A\cdot D-(A\cdot D)^2/A^2\ge A\cdot D/2>1
$$

for a high multiple, impossible with at most one node. Adjunction gives the genus bound. ∎

Apply the lemma to $W_r$ with sections from the ambient space, using the same generators on nearby fibers. After shrinking $T^+$ around $r$, the incidence family over $\mathbb{P}^1_{T^+}$ is the blowup of the transverse base locus, and its critical points are finite étale over $T^+$. Indeed the three equations for a singular point are the equation of a member and its two spatial derivatives. Their Jacobian is invertible by the nonzero derivative in the pencil parameter off the base locus and the invertible Hessian at a node. The critical values are distinct. Split these and the base points by finite base change. Mark three distinct base points, possible since their number is the square of the high polarization. The three sections avoid the nodes.

Over the complement of the critical values in $\mathbb{P}^1_{T^+}$ take a component of the finite étale cover of full levels $\ell$ of these curves. Normalize the parameter line in this cover. The resulting surface $S$ is smooth over $T^+$, as we now check. At a critical divisor the specialization map on geometric fundamental groups is surjective [75, Tag 0C0P]. Hence the $H^1$ of the nodal curve injects into that of the nearby smooth curve, with image fixed by inertia. By the normalization sequence this image has codimension one. The determinant of inertia is one by the symplectic pairing, so inertia acts by unipotent shears. Its image is an $\ell$-group. Thus the cover is tame along the disjoint critical sections. By Abhyankar's lemma and Zariski–Nagata purity [28, Exposé X, Theorem 3.1 and Exposé XIII, 5.3.0], locally at each such section in the strict henselian topology the cover is a union of Kummer charts $v^e=u$ for a transverse parameter $u$, with $p\nmid e$. Indeed a Kummer extension kills the divisorial ramification, and the remaining étale cover splits. These charts are smooth over $T^+$.

By Stein factorization and further finite base change take a geometrically connected component on the fibers, split the preimages of critical values, add three disjoint markings above good parameter values and trivialize the level of $S/T^+$. These operations use finite étale covers near $r$. For $S^\circ$ delete the critical preimages and one extra marking, retaining a section. On the pulled-back pencil over $S^\circ$ delete the first marked section and retain the second. The third is needed only for compactification. Both steps are now affine curve fibrations as required.

<!-- page 43 -->

### 8.3. Extending the tower and resolving its boundary

Three markings let us use the compactified level scheme even in low genus. For $\ell\ge3$ invertible in $k$, de Jong's compactified level scheme [18, §2.24] is projective, finite over the stack of stable three-pointed curves of the genus of the upper curves, and carries the universal curve pulled back from the stack. The classifying map from $S$ over $T^+$ lifts there. Indeed the level on $H^1$ trivializes Jacobian $\ell$-torsion by Kummer after choosing $\mu_\ell\simeq\mathbb{F}_\ell$, giving a lift on the smooth locus, which extends by finiteness and normality.

With this map and all their markings, the compactified lower curves define stable maps, even in genus zero. By properness [1, Theorem 2.8] they extend over $T$ after finite base change. One may embed the target in projective space and use schematic density for the closed target condition. Take a common finite normal extension containing the extensions in the valuative criterion at the finitely many missing points. Use the conjugate models at the places above each point, spread out and glue by their generic identifications. The source is projective by the stable map polarization. Ramify further at bad points and resolve the resulting $xy=t^e$, $e\ge2$, over each base parameter $t$, thus separating self-nodes. We have a regular strictly semistable $S/T$ with the same map. The deleted markings and the fibers outside $T^+$ form a simple normal crossings divisor $\Delta$.

Pull back the universal three-pointed stable curve to $S$ by this map. Its total space may be singular. We use the blowups of de Jong [18, Lemma 3.2 and proof of Proposition 3.6]. The proposition assumes split semistability. Here we must allow nonsplit components over a generic boundary point. Pull back first along the relative Frobenius $S^{(-1)}\to S$ from the inverse scalar twist over $k$. Use $S^{(-1)}/T^{(-1)}$ as the lower family and base change $W$ by $T^{(-1)}\to T$. This preserves the levels and the map to $W$ near $r$. On each compactified lower curve over $T^+$ the map to the parameter line of the pencil of curves on the corresponding surface remains finite and surjective. At a node the étale local equation now has the form

$$
xy=t_1^{e_1}t_2^{e_2}
$$

up to a unit absorbed in $y$. Indeed the smoothing parameter is supported on $\Delta$, with local equations $t_i$ for the branches present, and Frobenius makes each positive exponent at least two. Absent factors are omitted.

For a boundary component $t_1=0$ with $e_1\ge2$ blow up the curve $x=y=t_1=0$. Globally use the reduced union of the curves of singularities of the total space dominating that component. The node charts show these centers are locally copies of the component, also at a crossing with $t_2=0$. In the $t_1$-chart the exponent drops by two. In the $x$-chart we have $t_1=xv$ and $y=x^{e_1-1}v^{e_1}t_2^{e_2}$, a regular chart nodal over the base, and likewise in the $y$-chart. Repetition leaves only exponents zero or one. At each original generic node this inserts a nonempty chain of exceptional curves.

We claim that adjacent components at the generic point of a boundary divisor are now distinct even modulo residue field conjugacy. Old components are separated by the new chains. Two adjacent exceptional components could be conjugate only by reversal of a chain stabilizing the original node. A separating node has a distinguished side containing the first marking. At a nonseparating node, the cochain of the oriented edge in the dual graph has nonzero class, by evaluation on a circuit through it. Reversal negates this class. The graph cohomology injects into $H^1$ of the geometric nodal curve with coefficients in $\mathbb{F}_\ell$ by normalization. This $H^1$ itself injects equivariantly into generic $H^1$ by specialization, as above. Full level means this generic $H^1$ has trivial action. Since $\ell$ was chosen odd (Lemma 3.1), reversal is impossible.

The only remaining singularities have equation $xy=t_1t_2$. In this chart the node locus $x=y=t_1=0$ is étale over the boundary component $t_1=0$. Thus the two branches generalize to the two branches of the same node over its generic point. By the claim they belong to distinct global divisors. Blow up one such divisor, locally $(x,t_1)$. The two charts are

$$
t_1=xv,\quad y=vt_2
          \qquad\text{and}\qquad
          x=t_1w,\quad t_2=wy .
$$

<!-- page 44 -->

Both are regular and the boundary is a union of coordinate planes. This blowup is an isomorphism at regular points since the divisor is Cartier there. Repeating resolves the finitely many singularities.

Call the result $Y$. The charts and the distinctness of branches show that the inverse image of $\Delta$ together with the deleted upper marking has simple normal crossings. A parameter at a bad point of $T$ pulls back on $S$ to a product of distinct boundary parameters and hence on $Y$ to a product of distinct coordinates. Near $r$ all the boundary parameters on $S$ are horizontal, so $Y/T$ is smooth there with relative simple normal crossings boundary. The blowups leave the Frobenius pullback of the open tower unchanged. The map to $W$ near $r$ is obtained by composing with the pencil incidence map and blowing down its base points. This proves (i) and (ii) of Proposition 8.3.

### 8.4. Detecting the class on a component

All these schemes and maps descend to a common finite field. We must first lift $\gamma$ from the normalization to the whole left fiber of the pencil. Then we must find a component on which its pullback still has large Brauer order. The first step uses weights, the second a valuation.

**Lemma 8.5.** Let a Frobenius-equivariant linear map of finite-dimensional $\mathbb{Q}_\ell$-spaces have kernel of strictly negative weights. Every fixed vector in its image has a unique fixed lift. In the presence of compatible integral lattices a fixed multiple of the vector has an integral fixed lift.

*Proof.* If $v$ is any lift and $F$ is Frobenius, solve $(1-F)u=(F-1)v$ in the kernel. There $1-F$ is invertible, so $v+u$ is the unique fixed lift. Clear denominators and, for finitely generated integral modules, kill any remaining torsion discrepancies by a fixed multiplier. ∎

Normalize $W_l$ by $\nu\colon \widetilde W_l\to W_l$. The normalization consists of $X_0$ and the added planes. Write $C$ for the reduced nonnormal locus and $C'$ for its reduced inverse image. Proper base change [4, XII, §5] gives the exact sequence with $\mathbb{Q}_\ell(1)$ coefficients

$$
H^1(C')\longrightarrow H^2(W_l)
 \longrightarrow H^2(\widetilde W_l)\oplus H^2(C)
 \longrightarrow H^2(C').
$$

Indeed the corresponding square of cochain complexes is a homotopy pullback, as can be checked on stalks of the proper pushforwards. Use $\gamma$ on $X_0$ and zero on the other components and on $C$. These classes agree on $C'$ since $H^2$ on a proper curve records the degrees on its components, and $\gamma$ is orthogonal to all curves. The ambiguity of a lift has strictly negative weights by the weight bound on twisted $H^1$ of proper curves [20, Theorem 3.3.1]. Lemma 8.5 and proper base change over $T_{(l)}$ give an integral fixed class $\omega$ whose pullback to $X_0$ is $M\gamma$ for a fixed integer $M>0$. It has degree zero on every curve in $W_l$, by restriction to $C$ or to a curve in the normalization.

Pull $\omega$ back on the domain of $\rho$ over $T_{(l)}$. Its complement has codimension at least two by the valuative criterion of properness. On the regular source Gabber's absolute purity theorem [22], [13, Theorem 2.3.1] gives a unique extension $\eta$ in degree two. Indeed the support cohomology in degrees at most three vanishes by stratifying the complement into regular pieces. Uniqueness preserves Frobenius invariance.

Over the same strict trait prolong the valuation at the generic point of the projected component of $W_l$ to the function field of $Y_{(l)}$. The local ring downstairs is a DVR since its maximal ideal is generated by the base parameter by generic reducedness of the fiber. The prolonged valuation has residue field $L$ finite over $k(X_0)$ and a center on $Y_{(l)}$ by properness. The two Brauer classes from $\omega$ and $\eta$ agree on its DVR at every level by generic agreement and Brauer injectivity [13, Theorem 3.5.4]. Thus they agree on $L$.

<!-- page 45 -->

The compatible images of our multiple of $\gamma$ are nonzero in $T_\ell\operatorname{Br}(X_0)=\varprojlim_t\operatorname{Br}(X_0)[\ell^t]$ by Kummer theory, since the kernel is the $\ell$-adic completion of the divisor classes. This remains true over $k(X_0)$ by the same injectivity theorem and over $L$ by restriction and corestriction. Indeed a purely inseparable extension preserves prime-to-$p$ cohomology, while for a separable extension the composite acts by the degree on a torsion-free Tate module. The class on $L$ factors through each component $V$ containing the center. Thus the Brauer sequence on $V$ is nonzero. A nonzero $j$th term forces order at least $\ell^{t-j+1}$ at level $t\ge j$, as in step 1 of Section 1.3. Point blowups preserve these orders. Indeed, restriction to the common function field is injective on the Brauer group both before and after each blowup. This proves (iii) of Proposition 8.3.

We can now identify the component of $W_l$ dominated by $V$. The map $\rho$ is defined at the generic point of $V$. If $V$ mapped to a point, a curve or an added plane, the pullback of $\omega$ to $k(V)$ would be zero. Indeed, $\omega$ has degree zero on every curve, so its restriction to the normalization of any curve vanishes, as does its restriction to any added plane. The Brauer image on $V$ would then vanish at every level by injectivity of $\operatorname{Br}(V)\to\operatorname{Br}(k(V))$, a contradiction. Hence $V$ dominates the projection of $X_0$. Since the projection is birational and the two surfaces have the same dimension, this gives the dominant generically finite rational map $V\dashrightarrow X_0$ of Figure 1.1.

## 9. Two curves with ample sum on a component of the special fiber

On the component $V$ of Proposition 8.3(iii) we now choose two curves on which to compare frames. Starting with two members of a high linear system, we separate all but one of their intersections. One further blowup on each curve gives control of the normal bundles, even on the reducible fiber at the left endpoint. The issue is to retain ampleness after these last two blowups.

### 9.1. Two cuts and their degrees

We cut the threefold $Y$ of Proposition 8.3 by surfaces $\mathcal C_i$. The curves $C_i$ are their cuts on $V$. Later $C_{i,l}$ will denote the whole modified branch over $l$. Choose two general divisors $\mathcal C_1,\mathcal C_2$ in the same sufficiently high multiple of a very ample system on $Y$. For transversality use the boundary in Proposition 8.3(ii), including also the fibers at $l,r$. This includes all singular fibers. The two cuts and the boundary together have simple normal crossings. In particular, over the specified points the mutual intersections are transverse in the smooth part of the fiber, away from its other boundary curves. On the right fiber the cuts are smooth and connected, as they are on $V$ at the left. We can prescribe open conditions on the pair of cuts on $V$ in the complete system there, by Serre vanishing applied to the ideal of $V$.

We may assume that every geometric fiber of either cut is at worst nodal. Along the double curves of singular fibers this follows from transversality, and the cuts miss the triple points. At a specified point of the smooth locus of $Y/T$, a fiber singularity worse than a node imposes at least four conditions on a section. Its value and two fiber derivatives must vanish and the binary quadratic term must have a repeated factor. These conditions on relative two-jets are independent in the dimension count, also in characteristic two. A sufficiently high system separates these jets. Since the point varies in dimension three, a general section has no such singularity anywhere in the smooth locus of $Y/T$. Bertini and the conditions at $r$ give smooth integral total cuts, horizontal over $T$, with smooth geometrically connected generic fibers. Bertini on the first cut also makes the mutual intersection integral. It meets the fiber at $r$ in a nonempty finite set, so is horizontal and finite over $T$ by properness.

**Lemma 9.1.** The class $\eta$ of Proposition 8.3 has degree zero on every irreducible component of $(\mathcal C_i)_l$ for $i=1,2$.

<!-- page 46 -->

*Proof.* Over the strict trait at $l$, take the closure of the graph of $\rho$ on the cut. It is a proper integral surface dominating the trait. Its special fiber has dimension one since a uniformizer cuts it out. Pull back $\omega$ to this graph. On the special fiber the class has degree zero on every component, since each maps to a point or to a curve in $W_l$ on which $\omega$ has degree zero. Hence the pullback vanishes on that fiber, and on the graph by proper base change. Thus $\eta$ vanishes on the cut wherever $\rho$ is defined. The omitted set is finite since a general cut contains no curve of indeterminacy. Removing finitely many closed points from this regular surface does not change $H^2$ by purity [22], [13, Theorem 2.3.1]. Thus $\eta$ vanishes on the whole cut over the strict trait. In particular it has degree zero on every component of the special fiber of the cut. ∎

### 9.2. Leaving one crossing

Choose one point of $\mathcal C_1\cap\mathcal C_2$ on $V$. Choose also a point on each $C_i=\mathcal C_i|_V$, off the other cut, the other components of the fiber and the horizontal boundary. We specify the freedom required in these last choices below. After finite base change we can follow all mutual intersections by sections and the two extra points by sections of their respective cuts. Write $z$ for the section through the chosen mutual intersection.

Indeed the mutual intersection is finite étale near the endpoints and all fibers in the boundary. On each $\mathcal C_i$ a high cut through the extra point gives another such multisection. Bertini and separation of jets allow integral cuts meeting those fibers transversely at smooth points off the horizontal boundary, away from the mutual intersections and one another there. Normalize $T$ in a common splitting field. The change is unramified at the specified fibers and elsewhere occurs over a smooth family, so preserves regularity and strict semistability. Choose one lift of $l$ and select the sections there.

Blow up all intersection sections except $z$, then the two extra sections. Use the closure of each generic section in turn, again a section by properness, so the centers are regular. Denote the threefold still by $Y$, the strict transforms by $H_i$, the two extra exceptional divisors by $D_{\mathrm{exc},i}$ and their sum by $D_{\mathrm{exc}}$. Near the endpoints the centers are disjoint in the relative smooth locus. Blowing up a transverse intersection separates the branches and at the extra sections only one branch is present. Thus the transforms meet just along $z$ there and have simple normal crossings with the boundary including the exceptionals.

For $a=l,r$ put $C_{i,a}=H_i|_{Y_a}$ and let $e_{i,a}$ be its point on $D_{\mathrm{exc},i}$. Then

$$
\mathcal{O}_Y(H_i)|_{C_{i,a}}\simeq\mathcal{O}_{C_{i,a}}(z(a)-e_{i,a}),\qquad
 \mathcal{O}_Y(D_{\mathrm{exc}})|_{C_{i,a}}\simeq\mathcal{O}_{C_{i,a}}(e_{i,a}). \tag{9.1}
$$

Indeed just before the two extra blowups the branches are still linearly equivalent and the other branch cuts out $z(a)$ on each. Blowing up the extra section subtracts $e_{i,a}$ from the normal bundle and leaves the branch curve itself unchanged. The points $z(a)$ and $e_{i,a}$ lie on the same component by the choices on $V$ and the irreducibility of the cuts at $r$. Thus the normal bundle has degree zero on *each* component, as needed when filtering a thickened branch by powers of its ideal.

### 9.3. Ampleness after the extra blowups

Write $V'$ for the transform of $V$ just before the extra blowups and $X$ for its final transform. Use $H_i$ also for the two curves on $X$ when working on this surface. They satisfy

$$
H_1^2=H_2^2=0,\qquad H_1\cdot H_2=1 .
$$

To see both numbers in Figure 9.1, put $N=C_1\cdot C_2=C_i^2$ on $V$. Denote the strict transforms on $V'$ by $C'_i$. Blowing up $N-1$ common points subtracts $N-1$ from both the self-intersections and the mutual intersection. Blowing up a further point on each curve away from $z(l)$ changes only the self-intersections.

<!-- page 47 -->

![Figure 9.1](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/figure-9.1.png)

**Figure 9.1.** The curves on $V$, $V'$ and $X$. Each vertex gives the self-intersection of a curve, and each edge represents a point of intersection. The upper edge on $V$ and the upper paths on $V'$ and $X$ occur $N-1$ times, with a different exceptional curve in each path. The edge at $z(l)$ survives both operations.

**Lemma 9.2.** The two extra points can be chosen over $k$ so that $H_1+H_2$ is ample on $X$.

*Proof.* Here the pencil is that of the two cuts on $V$, used only to prove ampleness. Choose the cuts so that this pencil has integral members by Lemma 8.4. Take the system high enough that $g(C_1)>\dim\operatorname{Pic}^0(V)$, possible by adjunction. On $V'$ every member remains integral since the base points were simple. The transforms $C'_1,C'_2$ have common class $L$ with $L^2=1$. A curve disjoint from $C'_1$ misses the remaining base point, so it maps to the affine complement of one value of the pencil. The map must be constant by properness. Such a curve would equal a pencil member, all of which pass through the base point. Hence $L$ is ample by the Nakai–Moishezon criterion [32, Chapter V, Section 1].

Only finitely many divisor classes in $\operatorname{NS}(X)$ can be represented by integral curves $D$ disjoint from both branches, uniformly in the extra points. Indeed identify $\operatorname{NS}(X)$ with $\operatorname{NS}(V')$ plus the two exceptional generators. The classes of the canonical divisor $K_X$ and $H=H_1+H_2$ are fixed. Since $H^2=2$, the index theorem makes $-D^2$ positive definite on $H^\perp$ modulo torsion. Adjunction gives

$$
-D^2\le K_X\cdot D+2 .
$$

The quadratic term dominates the linear one outside a bounded set, and $\operatorname{NS}(X)$ is finitely generated.

Each such $D$ would map to a curve on $V'$ meeting $C'_1$ only at the first extra point $u$, with multiplicity $m>0$ by ampleness of $L$. Hence for finitely many possible $m$, $\mathcal{O}_{C'_1}(mu)$ must lie in one of finitely many translates of the image of $\operatorname{Pic}^0(V')_{\rm red}$ in the Jacobian. This image has smaller dimension by our genus choice and invariance of the Picard variety under blowup. Each condition excludes only finitely many $u$, since differences of the classes $\mathcal{O}_{C'_1}(mu)$ generate the Jacobian. Indeed multiplication by $m$ is surjective on geometric points even when $p\mid m$. Choose $u$ outside these sets and any allowed second point. Now $H$ meets every curve positively, including the exceptional curves and both branches. Thus $H$ is ample. ∎

### 9.4. Pointing the class and completing the model

By Lemma 9.1 the pullback of $\eta$ from Proposition 8.3 vanishes on the whole left curve $C_{1,l}\cup C_{2,l}$, since degree-two cohomology there is measured by the component degrees. It therefore lifts to relative cohomology of the left fiber with this curve. The ambiguity is a quotient of the twisted $H^1$ of a proper curve. By Lemma 8.5 we obtain a Frobenius-fixed lift of $c_0\eta$ (pulled back to the blowup), for a fixed positive integer $c_0$. Put $H=H_1\cup H_2$. By proper base change for the pair this gives a pointed class over the strict left trait and hence a class on $X$,

$$
\widetilde\alpha\in H^2(Y_{(l)},H_{(l)}\mathbin{;}\mathbb{Z}_\ell(1)),
 \qquad
 \alpha=\widetilde\alpha|_X\in H^2(X,H|_X\mathbin{;}\mathbb{Z}_\ell(1)).
$$

<!-- page 48 -->

Let $b_t$ be the Brauer image of $\gamma\bmod\ell^t$ on $X_0$ and $\beta_t$ that of the absolute class of $\alpha\bmod\ell^t$ on $X$. At the generic point of $V$ the class $\eta$ is the pullback of $M\gamma$ by Section 8.4. Since $k(X)=k(V)$ and the absolute class of $\alpha$ is the pullback of $c_0\eta$, we obtain

$$
\beta_t|_{k(X)}
   = c_0 M\,\operatorname{res}_{k(X)/k(X_0)}
       \bigl(b_t|_{k(X_0)}\bigr). \tag{9.2}
$$

In particular, the blowups preserve the order bound of Proposition 8.3, and the fixed multiplier $c_0$ reduces it by at most a constant factor.

Choose rational local equations $x,y$ of $H_2,H_1$, respectively, simultaneously at $z(l)$ and $z(r)$, using that invertible modules over a semilocal ring are free. They give relative parameters at both crossings.

Choose a nonempty open $U\subset T$ excluding $l,r$ and bad fibers. Shrink it so that $W_U\to U$ is smooth and before the section blowups we have the smooth family with its open tower and a morphism from the whole family to $W_U$. Require the centers to be disjoint from one another and from the old boundary. Require $H_1\cap H_2=z$ there and relative simple normal crossings for the branches, tower boundary and section exceptionals together. All this holds near $r$ before excluding the endpoint.

Take the closures of that boundary with the two branches, adding all reduced fibers outside $U$. The resulting divisor has simple normal crossings on a neighborhood of $Y_U\cup Y_l\cup Y_r$. Apply threefold log resolution to the whole divisor on the smooth projective threefold $Y$, preserving this open. We use [7, §2.4] and [16, §4.1, Proposition 4.1] over the algebraically closed field $k$ in arbitrary positive characteristic (see also [17]). Keep the names $Y,H_1,H_2$ and denote by $D$ the remaining boundary including all new exceptional divisors. Now $D+H_1+H_2$ has simple normal crossings, with the pointings and normal bundles at both endpoints unchanged.

In fact $H_1\cap H_2=z$ everywhere. A vertical intersection curve would lie also on a component of $D$, whereas three distinct components can meet only in dimension zero. The intersection is reduced and pure of dimension one, and its unique horizontal component is the closure of the section. This completes the fixed geometric construction. Take $\mathbb{F}_q$ large enough to define the geometric data and to fix the chosen classes under Frobenius.

We will use the semistable model of Section 8 to control monodromy, and the resolved boundary just constructed to extend bundles. For the comparison of sections we retain both whole branches of the left fiber. We restrict them to the component $X$ when we extract the frames.

## 10. Transport of the pointed class and its bundles

Two covers enter the comparison of frames. The first follows $\widetilde\alpha\bmod n$ along the base curve. We keep all $b\le n^{O(1)}$ sheets together to interpolate. The second splits the gerbe on the open tower. Pushing down a line bundle gives bundles whose rank is a fixed power of $n$. Over the whole base we need only their pointed restrictions to the thickened branches.

### 10.1. One cover for all the symbols

Use the family $Y\to T$, the boundary $D$, the two branches $H=H_1\cup H_2$ and the open set $U$ of Section 9. Write $T_{(v)}$ for the strict local trait at $v\in T$.

**Definition 10.1 (Pointed class on a fiber).** At a geometric point $\bar u$ of $U$, a *pointed class* modulo $n=\ell^t$ on the fiber is an element of

$$
H^2(Y_{\bar u},H_{\bar u};\mu_n).
$$

<!-- page 49 -->

**Definition 10.2 (Orbit cover and tautological section).** Choose a geometric generic point $\bar u$ of $T_{(l)}$ and view it as a geometric generic point of $U$. Restrict $\widetilde\alpha\bmod n$ to the fiber at $\bar u$. Its orbit under $\pi_1(U,\bar u)$ defines a finite étale cover $B_U\to U$. The *orbit cover* $\pi:B\to T$ is the normalization of $T$ in $B_U$. Each sheet over $U$ specifies one transported pointed class. Together these classes give the *tautological section* of the sheaf of relative cohomology groups pulled back to $B_U$.

We pass to this cover before multiplying by the symbols $a\in\mathbb{Z}/n$.

**Lemma 10.3.** The orbit cover $\pi:B\to T$ is a connected cover of smooth projective curves of degree $b\le n^{O(1)}$. It is étale over $U$, tame everywhere, unramified at a distinguished point over $l$ and unramified at all $b$ points over $r$. Over $B_U=\pi^{-1}(U)$ the tautological section comes from a unique relative class on the total pair, which we call the *tautological class*. It extends over the chosen strict traits, with extension $\widetilde\alpha\bmod n$ on the left. At each right point its absolute class on $Y_r$ is the Chern class modulo $n$ of a line bundle of degree zero on both branches.

*Proof.* Smooth proper base change [4, XII, §5 and XVI, §2] on the surface, branches and intersection gives a lisse sheaf $\mathcal H_n$ of relative groups on $U$. In degrees zero and one the relative groups vanish. The two connected branches meet at $z$, so their union is connected. Restriction on $H^1$ to one branch is injective by weak Lefschetz before the blowups. Indeed the complement of the ample cut is affine of dimension two, so $H^1_c=0$ by affine vanishing and duality [4, XIV, Corollary 3.2 and XVIII, 3.2.6]. The branch is unchanged by blowup, as is $H^1$ of the surface by purity. In $H^2$ each point blowup adds just the exceptional class, by localization on the common complement and self-intersection $-1$.

Wild inertia acts trivially on $\mathcal H_n$. For the absolute $H^2$ use semistable monodromy before the section blowups [34, Corollary 3.3]. The action is unipotent, so its restriction to a pro-$p$ group on this finite $\ell$-primary module is trivial. The exceptional classes of the split sections are fixed. For the $H^1$ of each branch, use the nodal models of the initial cuts. Locally one may first make a tame extension and resolve the nodes $xy=u^e$, with $u$ a uniformizer, to separate any self-intersections. The resulting triviality on wild inertia persists under further base change. The two branches meet in one point, so their $H^1$'s add. The exact sequence of the pair now suffices, since extensions of trivial wild inertia modules of $\ell$-power order are again trivial. Indeed a unipotent action of this form has $\ell$-power order, whereas wild inertia is pro-$p$.

Normalize $T$ in the finite étale cover of $U$ defined by the orbit. Since the class lifts integrally, its orbit is contained in the reduction of a fixed finitely generated $\mathbb{Z}_\ell$-module, giving $b\le n^{O(1)}$. Inertia fixes the chosen class at $l$ by extension over the strict trait and the whole orbit at $r$ by good reduction. Thus the cover is unramified at the chosen point over $l$ and at all $b$ points over $r$. Triviality of wild inertia gives tameness everywhere.

The two vanishings make the Leray edge map

$$
H^2(Y_{B_U},H_{B_U};\mu_n)\longrightarrow
                       H^0(B_U,\pi^*\mathcal H_n)
$$

an isomorphism, likewise on punctured strict traits. Thus on the preferred punctured trait the class given by the tautological section agrees with the restriction of $\widetilde\alpha\bmod n$. On the right use smooth proper base change for the pair to extend on every sheet.

On forgetting the pointing the geometric generic class is the pullback of $c_0\omega$ modulo $n$ from the pencil. Transport along a path to any right sheet preserves this identity by functoriality of smooth proper base change. Thus by (8.1) the absolute class there comes from a line $A$ pulled back from $W_r$.

Write $\Sigma_1,\Sigma_2$ for the branches on $Y_r$. Since the class is pointed, $\deg(A|_{\Sigma_i})=n b_i$ for integers $b_i$. By (9.1) and transversality the self-intersections are zero and $\Sigma_1\cdot\Sigma_2=1$. Hence

$$
A(-n b_2\Sigma_1-n b_1\Sigma_2)
$$

<!-- page 50 -->

has degree zero on each branch and the same class modulo $n$. This correction works on every sheet without further multiplication of the class on the left. ∎

**Remark 10.4.**

For the preceding argument it would suffice that divisor classes span $H^2(W_r,\mathbb{Q}_\ell(1))$. Indeed, we can transport the restriction of $c_0\omega$ to the geometric generic fiber along the same path with $\mathbb{Z}_\ell(1)$ coefficients. By the Kummer sequence (3.1) for $W_r$, the resulting class would have torsion image in $T_\ell\operatorname{Br}(W_r)$. This Tate module is torsion-free, so the image would be zero. Thus the reduction of the class modulo every $\ell^t$ would come from a divisor.

For each $a\in\mathbb{Z}/n$ multiply the tautological class by $a$ on this same cover. Represent the resulting relative classes by pointed gerbes. Equality on the punctured strict traits lets us fix equivalences there preserving the pointings. We keep these equivalences in the bundle constructions below.

### 10.2. Splitting the gerbe by a finite étale cover

**Lemma 10.5.** Let $S_0$ be a connected smooth $k$-scheme or a field extension of $k$, of $\ell$-cohomological dimension at most one. Consider a tower of smooth affine curve fibrations over $S_0$, with geometrically connected fibers. Suppose each step has a section and a smooth proper compactification of genus $h_i$ with $r_i>0$ disjoint labeled punctures. Suppose also that the $H^1$ modulo $\ell$ of each compactified fiber has trivial monodromy. Every $\mu_n$-class in degree two on the top space vanishes on a finite étale cover with $\ell$-group monodromy and degree

$$
n^\kappa,\qquad \kappa=\sum_i(2h_i+r_i-1).
$$

The cover may be disconnected.

*Proof.* At a step $f:C\to S$ let $\bar f$ be its compactification, $h$ the genus of the compactified fibers and $r$ the number of punctures in each fiber. Localization at the sections and proper smooth base change give

$$
0\longrightarrow R^1\bar f_*\mu_n\longrightarrow R^1f_*\mu_n
   \longrightarrow
 \ker\bigl((\mathbb{Z}/n)^r\xrightarrow{\ \sum\ }\mathbb{Z}/n\bigr)
   \longrightarrow 0 .
$$

Also $R^0f_*\mu_n=\mu_n$ and all higher terms above degree one vanish. The middle sheaf $M=R^1f_*\mu_n$ is lisse free of rank $2h+r-1$ over $\mathbb{Z}/n$. The monodromy on the left is an $\ell$-group by the level assumption and the congruence filtration. The quotient is constant, so the same holds for $M$, since the remaining off-diagonal action is by an $\ell$-group.

The section retracts $\mu_n\to Rf_*\mu_n$. The complementary summand is $M[-1]$, giving

$$
H^2(C,\mu_n)=f^*H^2(S,\mu_n)\oplus H^1(S,M).
$$

The second component vanishes on its own $M$-torsor over $S$. This torsor has degree $n^{2h+r-1}$ and affine monodromy with translation and linear parts of $\ell$-power order. Take its fiber product with the cover killing the first component by induction, and pull back to $C$. Both components now vanish. The degrees multiply to $n^\kappa$, and the monodromy is an $\ell$-group since it is a subgroup of the product of the two permutation images. The induction starts with $H^2=0$. ∎

### 10.3. Bundles at the endpoints

**Definition 10.6 (Carrier).** Extend a finite local system on the open gerbe to the gerbe over a root stack along the boundary. Push the associated vector bundle down to the original gerbe. We call the resulting twisted bundle a *carrier*.

We need a family of carriers of one rank for all symbols, including zero.

<!-- page 51 -->

**Proposition 10.7.** For the two steps of the tower in Section 8, put $g=n^\kappa$. Here $\kappa$ is the exponent in Lemma 10.5. For every $a$ there is a bundle of charge one and rank $g$ with finite étale monodromy on the gerbe representing $a$ times the tautological class over $(Y\setminus D)_{B_U}$. At the selected strict traits it extends to carriers whose restrictions to the surface components and whose pointed evaluations on the components of the branch curves are source bundles with uniform bounds. In particular, the restriction to $X$ gives a bundle $T_a^{(0)}$ of charge $a$ for $\alpha$. The right-hand construction is also available separately for every pointed class on $Y_r$ modulo any power $m$ of $\ell$, with rank $m^\kappa$.

*Proof.* Over $B_U$ the complement of $D$ is the open tower with the centers of the section blowups omitted. Forget the pointing for the moment. The absolute class extends across these centers by purity, since their codimension is two [22], [13, Theorem 2.3.1]. The base $B_U$ is a smooth affine curve over $k$, so has $\ell$-cohomological dimension at most one [4, XIV, Corollary 3.2]. Apply Lemma 10.5 and restrict back to the open. On the pullback gerbe, a trivialization gives a line with finite étale monodromy carrying the standard character of $\mu_n$. Its direct image under the finite étale map of gerbes has charge one and rank $g$. The local system has monodromy in $\mu_n^g\rtimes P_0$, with $P_0$ the $\ell$-group permuting the sheets.

Over each selected strict trait the surface family is regular with simple normal crossings boundary. Using the chosen equivalence of gerbes at the generic point, extend the finite system to the gerbe on a root stack along this boundary. Indeed on étale charts trivializing the gerbe, the ramification at generic boundary points is tame by the $\ell$-group assertion. Take prime-to-$p$ root indices divisible by the inertia orders. Abhyankar's lemma removes ramification in codimension one and Zariski–Nagata purity extends the normalized cover of frames étale over the regular root charts [75, Tags 0BRM and 0BMB]. Descent data and the action of the band extend uniquely, by normality and density. Pushing down the bundle in the root directions gives the carrier. Increasing the indices by divisibility pulls back the finite system and leaves its pushforward unchanged by the projection formula.

Lemma 4.3 gives the asserted source descriptions, first on surface components and then on the branch curves with the chosen pointings. The normal lines in those filtrations belong to fixed strata, with coefficients bounded independently of the root indices. On $X$ pull back along the map of gerbes induced by multiplication by $a$ on the band to obtain charge $a$. Finally, for the separate construction at $r$, extend the pointed class over $T_{(r)}$ by proper base change. Use the tower over its punctured trait, whose $\ell$-cohomological dimension is one by the description of tame inertia. The same argument applies. ∎

### 10.4. Restriction to the branches over the orbit cover

Only the splitting cover of Lemma 10.5 was required to have $\ell$-group monodromy. We retain the algebra of the orbit cover to recover the preferred sheet on each *jet*, that is, each infinitesimal neighborhood of the chosen base point. This lets us control interpolation on the varying curve $B$ by bundles on fixed projective schemes. For a positive integer $e$ write $H_i^{[e]}=eH_i$ for the closed subscheme defined by the $e$-th power of the ideal of $H_i$ in $Y$, and put $Z_e=H_1^{[e]}\cap H_2^{[e]}$ scheme-theoretically. Its reduction is the section $z$. Write $\mathcal B=\pi_*\mathcal{O}_B$, a finite locally free algebra on $T$.

**Proposition 10.8.** For each symbol there are ordinary bundles of rank $gb$ on $H_1^{[e]},H_2^{[e]},Z_e$ with actions of the pullback of $\mathcal B$. Both branch bundles restrict to the corner bundle, compatibly with the actions. The bundles on the reduced branches and on $z$ are source bundles for fixed boundaries with uniform bounds. Over the strict traits, the factor for the preferred left point or for any right point equals the pointed evaluation of the corresponding carrier, including on all endpoint jets.

<!-- page 52 -->

*Proof.* The pointings over $B_U$ give ordinary finite systems on the branches off $D$, agreeing at the corner. We extend in two steps.

First take roots along $D$ on $Y$ so that the pullback of the orbit cover extends to a cover that is finite étale. It comes from a tame cover of $T$, and at each boundary divisor a uniformizer of $T$ over a bad point pulls back to a unit times a monomial. Thus roots remove the divisorial ramification, and purity applies on regular root charts. By normality the extended cover maps to the normalization $B$ over $T$. We get this map on the normal charts before restricting to nonreduced branches. Thus we have the algebra action even on thickenings over ramified points.

Restrict this cover to the roots over the *reduced* branches and section. The charts are regular by transversality. Over the open the systems on these sheets have $\ell$-group monodromy. Enlarge the roots once more and use the same tame extension argument. The restrictions to the section agree uniquely by normality and density. Finite étale covers and their maps lift uniquely up to unique isomorphism over nilpotent thickenings [28, I, Theorem 8.3], giving compatible systems over the rooted thick branches and corner.

Push the bundles down the sheets, multiplying rank by $b$, then down the roots. On a root chart the latter operation takes invariants of a locally free module over a finite free algebra. The averaging idempotent preserves local freeness and commutes with base change. Thus the corner identifications and algebra actions persist. The direct image from the sheets still has finite étale monodromy on the reduced root, giving the source description with trivial line factor.

At a selected point the strict local algebra $\mathcal B$ splits off a copy of the base ring. Its idempotent picks out the required sheet, first on the dense open then by finite étaleness. On a common root refinement the system there is the pointed restriction of the carrier system by construction on the open, uniqueness on the reduction and nil-invariance on the thickenings. Using the same pointing on the union ensures agreement at the corner. Pushing down commutes with restriction, proving the assertion on jets. ∎

Thus for any positive $J$ a rank $gb$ bundle on each fixed branch surface will let us compare one left jet of length $Jb$ and $b$ right jets of length $J$, each carrying rank $g$. We need no genus bound for $B$.

## 11. Recovering frames from branch sections

The bundles of Proposition 10.7 give us two spaces of sections mapping to one space at the crossing. Even for identical diagrams, independent changes of basis on the branches can alter the transition matrix by a matrix of full rank. We choose the frames by matching sections on two subschemes of the intersection. The normal bundles have multidegree zero, which will let us bound the dimension of the kernel of this matching problem.

### 11.1. The intersection of the thickened branches

Fix the thickness $d=d(t)\ge1$ of Theorem 3.11, bounded by a polynomial in $t$. We will use a common power $P$ of $q$ with $P\asymp t^{12}d^3$. We work over a jet at the preferred left point or at any of the right points of $B$. A *jet of length $j$* has ring $A=k[\tau]/(\tau^j)$, where $\tau$ is a local parameter. Since these points are unramified, we may also view it as a jet on $T$. The case $j=1$ at the left will give actual frames. Longer jets will let us compare the two ends of the family.

Use the rank $g$ carrier in the given pointing on the two thick branches $PdH_i$ over $A$. Denote the resulting ordinary bundle by $\mathcal V$. We use the whole branches, including all their components at the left. Let $Z$ be their intersection. Since $H_1=(y)$ and $H_2=(x)$ at the crossing $z$, relative smooth coordinates give

$$
\mathcal{O}(Z)=A[x,y]/(x^{Pd},y^{Pd}),\quad
 X'=x^P,\quad Y'=y^P,\quad R=k[X',Y']/((X')^d,(Y')^d).
$$

<!-- page 53 -->

Let $D_{\mathrm{exc}}$ be the sum of the two exceptional divisors over the extra sections of Section 9, taking their closures in $Y$. Choose a sufficiently positive fixed effective divisor $C$ in a very ample system on $Y$, meeting the endpoint curves properly and avoiding $z$ at both ends. The choice of $C$ below is independent of $q$. Enlarge the field of definition once to include $C$, then take $P$ to be the least power of $q$ at least $t^{12}d^3$. Put $D_P=PD_{\mathrm{exc}}+C$.

**Definition 11.1 (*Diagram of branch sections*).** The diagram consists of the restrictions

$$
W_i=H^0(PdH_i,\mathcal V(D_P))\xrightarrow{\ \rho_i\ }
 V=H^0(Z,\mathcal V(D_P))\qquad (i=1,2),
$$

and multiplication by $X',Y'$ on $V$. The two *strips* are the subschemes of $Z$ cut out by $X'=0$ and $Y'=0$, respectively. Their intersection is the *central square*. Write $M=V/(X',Y')V$ for the *memory* of the diagram and $N=\dim_k M$. We call the image of a section in $M$ its *central value*.

The twist is canonically trivial near the crossing. Grouping monomials by their exponents modulo $P$ shows that $V$ is free of rank $P^2g$ over $A\otimes_k R$. Thus $N=P^2jg$. On the central square the memory retains a $P$-by-$P$ array of coefficients for each component of the carrier over the jet. One step in either exponent in Figure 3.1 now corresponds to $P$ steps upstairs.

In each interpolation the rank errors will be $O(d/P)$ times the total memory dimension. Passing to all coefficients together introduces a factor $d^2$ in (11.3).

The spaces of sections on the two strips are $V/X'V$ and $V/Y'V$. In the illustration for $d=4$ both strips include the dark square. The axes record the exponents of $x^uy^v$. The union of the strips gives the Cartesian square of quotient maps

![Diagram on page 53](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/diagram-3.png)

Indeed $X'V\cap Y'V=X'Y'V$ by the monomial basis. Each strip has dimension $dN$.

**Lemma 11.2.** For a fixed choice of $C$ sufficiently positive, restriction $W_1\to V/X'V$ is surjective with kernel of dimension $O((d/P)N)$. Sections vanishing on $PH_1$ surject onto $Y'(V/X'V)$ with the same kernel bound. These estimates also hold after reducing the branch thickness to $P$ and truncating the strip accordingly. On the second branch interchange $X'$ and $Y'$. The spaces of sections are free over $A$ and commute with base change on the jet.

These assertions hold uniformly with additional fixed effective poles meeting the curves properly away from the crossing, with an extra line bundle of multidegree zero on the reduced fibers of the branches, and with additional jet parameters. For several jet parameters use the product of the lengths in $N$. The constants may depend on the fixed pole divisor.

*Proof.* On $PdH_1$ the strip cut out by $X'$ is the Cartier divisor $PH_2|_{PdH_1}$. Transversality gives this description also in the presence of nilpotents. The kernel sheaf of restriction is therefore $\mathcal V(D_P-PH_2)$ on $PdH_1$. Filter first by the base jet and then by powers of the ideal of $H_1$. On the reduced endpoint curve the resulting bundles are the pointed carrier tensored with

$$
\mathcal{O}\bigl(C+P(D_{\mathrm{exc}}-H_2)-aH_1\bigr)|_{H_1},
 \qquad 0\le a<Pd .
$$

<!-- page 54 -->

Here $D_{\mathrm{exc}}$ cuts out one point on the same component as $z$, and $H_2$ cuts out $z$. Thus $D_{\mathrm{exc}}-H_2$ has multidegree zero on the curve. The same holds for $H_1|_{H_1}$ by (9.1). This cancellation of degrees is why we use pole order $P$.

On each normalized component the pointed carrier has the uniform bounds of Proposition 10.7 and Lemma 4.4. Degree-zero twists preserve these bounds. Choose $C$ so that on every component the first cohomology vanishes even after subtracting all the preimages of nodes. Then arbitrary values at the preimages can be prescribed. The normalization sequence gives vanishing on the whole curve, and the number of sections is $O(g)$ by Lemma 4.2. There are $jPd$ layers, so the kernel sheaf has vanishing first cohomology and at most $O(jPdg)=O((d/P)N)$ sections. The strip is finite, which gives surjectivity and vanishing also for the original bundle.

For sections vanishing on $PH_1$ the same argument uses just $P\le a<Pd$. Indeed multiplication by $x^P$ remains injective on the ideal of this vanishing condition, whose image on the strip is $Y'(V/X'V)$. For the truncated branch use $0\le a<P$. Additional poles and twists as in the statement preserve the estimates, and an extra jet repeats each layer by its length. The branches are flat over the endpoint jets, as are their thickenings and the normal layers, by the relative Cartier description. By cohomology and base change, vanishing on the special fiber gives freeness and compatibility with specialization. The other branch has the same proof. ∎

### 11.2. Choosing the frames

Given $m\in M$, we seek two sections with common value $m$ on the central square which agree on both strips. Prescribing only $m$ would leave about $(d-1)N$ free coordinates on each branch. Matching on the strips absorbs this freedom.

**Proposition 11.3.** The map

$$
\begin{aligned}
 W_1\oplus W_2&\longrightarrow V/X'Y'V\oplus M,\\
 (s_1,s_2)&\longmapsto
 \bigl(\rho_1s_1-\rho_2s_2\bmod X'Y'V,\ \rho_1s_1\bmod (X',Y')V\bigr)
\end{aligned} \tag{11.2}
$$

is surjective with kernel of dimension $O((d/P)N)$. Linear lifts of $(0,m)$ give two isomorphisms $e_i\colon R\otimes_k M\to V$ by extending the corner values $R$-linearly. We can choose the lifts linearly over the jet ring with prescribed choices after setting one jet parameter to zero, provided these choices are linear over the remaining jet ring. On the preferred left fiber these are the corner maps of frames for the Frobenius pushforward in Theorem 3.11, with pole bound $D_0=(D_{\mathrm{exc}}+C)|_X$.

*Proof.* The second output prescribes the first central value. Subtracting from it the central image of the first output gives the other value. Lift these values independently by Lemma 11.2. The remaining discrepancy in (11.1) then lies in

$$
Y'(V/X'V)\oplus X'(V/Y'V).
$$

Correct the first part by a section on the first branch vanishing on $PH_1$. Its value in $V/Y'V$ is zero. Correct the second part on the other branch in the same way, accounting for the minus sign. This proves surjectivity. The target dimension is $(2d-1)N+N=2dN$, while each $W_i$ has dimension $dN+O((d/P)N)$. Subtracting $2dN$ from $\dim W_1+\dim W_2$ gives the kernel dimension $O((d/P)N)$.

Both sides of (11.2) are free over the jet ring. The map splits, and a prescribed splitting on a reduction can be lifted by lifting the difference from any splitting into the kernel. This applies also to the lifts on the summand $M$ alone. Each $e_i$ reduces to the identity modulo $(X',Y')$. It is an isomorphism by Nakayama's lemma and equality of the free ranks over $R$.

On the preferred left fiber restrict the sections to the component $X$. The corner is unchanged since $z$ belongs to the smooth locus of that fiber. The bundle on the thick branches in $X$ is the pointed restriction of the carrier $T_a^{(0)}$ for the symbol $a$, before taking the copies used below. Under the $k$-linear Frobenius endomorphism $F_P$ of the model, the inverse images of the branches of thickness $d$ have thickness $Pd$, and the coordinate actions at the corner are $X',Y'$. All polar divisors avoid the corner, so the canonical trivializations of the pole twists agree there. The inequality $PD_{\mathrm{exc}}+C\le P(D_{\mathrm{exc}}+C)$ and the projection formula give sections of $F_{P,*}T_a^{(0)}$ on each $dH_i$ in $X$ with poles bounded by $D_0$. They form a basis near $z$ since their values on the fiber of this pushforward form the given basis of $M$. This proves the assertion about frames. ∎

<!-- page 55 -->

### 11.3. Comparing transition coefficients under specialization

**Definition 11.4 (Tuple extracted from a diagram).** Choose lifts as in Proposition 11.3 for a diagram of branch sections. The *tuple extracted from the diagram* with these lifts consists of the endomorphisms $u_{ij}$ of $M$ given by

$$
e_2^{-1}e_1=\sum_{0\le i,j<d}(X')^i(Y')^j\otimes u_{ij}
 \qquad\text{on } R\otimes_k M .
$$

On the preferred left fiber we obtain the coefficients of (3.2) by taking direct sums of this tuple. We must control the tuple as the diagram and the lifts vary. All ranks in the following comparison are measured against $N$, even on $V$, which has dimension $d^2N$. For a direct sum use the total memory dimension.

**Definition 11.5 (Reduction of tuples).** At each level $t$ consider two tuples of the same length on spaces of equal dimension $N$. The first *reduces to* the second if at every level it lies in the Zariski closure of simultaneous conjugates of the second with additive errors vanishing on a common subspace of codimension at most $C_0 N d^3/P$. We impose this bound before taking closure. The constant $C_0$ may depend on the comparison but is uniform in $t,d$ and the tuples being compared.

The relation is transitive. Indeed with the outer conjugation and perturbation fixed, substitute the inner degeneration by continuity, then take the outer closure. The two codimension bounds add by intersecting the subspaces after the changes of basis. Reductions also pass to direct sums with uniform bounds, since the fractional error is bounded by the maximum of the individual fractional errors. This uses only finitely many summands for each $t$, with no bound on their number as $t$ varies.

**Lemma 11.6.** Consider diagrams $(W_1,W_2,V,\rho_1,\rho_2,X',Y')$ as above or direct sums of them with a common $d$. They have the following properties.

(i) Suppose two diagrams have equal memory dimensions $N$ and there are linear maps $f:V\to\widetilde V$ and $f_i:W_i\to\widetilde W_i$ in one direction. Suppose

$$
\dim\operatorname{coker} f,\quad
 \operatorname{rk}(f\rho_i-\widetilde\rho_i f_i),\quad
 \operatorname{rk}(fX'-\widetilde X'f),\quad\operatorname{rk}(fY'-\widetilde Y'f)
                      \quad\text{are all }O(Nd/P).
$$

Then the extracted tuples agree, after one change of basis, on a common subspace of codimension $O(Nd^3/P)$. There is no rank condition on the branch maps $f_i$.

(ii) For a jet of length $j$ with parameter $\tau$, take lifts in Proposition 11.3 linear over the full jet ring, extending choices on the fiber $\tau=0$ that are linear over the ring of any remaining jet parameters. Then $j$ copies of the tuple on this fiber reduce to the tuple on the jet.

*Proof.*

Write $\equiv$ for equality up to a map of rank $O(Nd/P)$. Composition on either side and bounded sums preserve this relation. Put $C$ for (11.2), $\lambda=(\lambda_i)$ for the lift of $(0,\operatorname{id}_M)$, $s_i=\rho_i\lambda_i$, and $\pi:V\to M$ for the quotient. Thus $\pi s_i=\operatorname{id}_M$ and $s_1-s_2$ factors through $X'Y'$. Let

$$
h=\widetilde\pi f s_1.
$$

Then $h\pi\equiv\widetilde\pi f$. Indeed $\operatorname{id}_V-s_1\pi$ has image in $X'V+Y'V$ and $\widetilde\pi fX'\equiv\widetilde\pi fY' \equiv0$. Thus $h$ has cokernel of dimension $O(Nd/P)$. The memories have equal dimension, so there is an isomorphism $H\equiv h$.

<!-- page 56 -->

We have $\widetilde\rho_i f_i\lambda_i\equiv f s_i$. Since $fX'Y'\equiv\widetilde X'\widetilde Y'f$, the two transported sections agree on the strips and give $H$ on the square, up to our error. In formulas,

$$
\widetilde C(f_1\lambda_1,f_2\lambda_2)
            \equiv(0,H)=\widetilde C\,\widetilde\lambda H .
$$

By Proposition 11.3 the kernel of $\widetilde C$ itself has dimension $O(Nd/P)$. Thus $f_i\lambda_i\equiv \widetilde\lambda_i H$ and $fs_i\equiv\widetilde s_i H$.

To control *all* coefficients, let $I\subset\widetilde V$ be the sum of the images of the four errors

$$
fs_i-\widetilde s_i H\ (i=1,2),\qquad
 fX'-\widetilde X'f,\qquad fY'-\widetilde Y'f .
$$

Modulo $RI$ the maps $fe_i$ and $\widetilde e_i(1\otimes H)$ are $R$-linear and coincide on $1\otimes M$, hence everywhere. Write $T=e_2^{-1}e_1=\sum_{0\le i,j<d}u_{ij}(X')^i(Y')^j$ and use the same convention for $\widetilde T$. Since $fe_2T=fe_1$, $(1\otimes H)T-\widetilde T(1\otimes H)$ takes values in $\widetilde e_2^{-1}(RI)$. In the monomial basis its restriction to $1\otimes M$ sends $m$ to $\big((Hu_{ij}-\widetilde u_{ij}H)m\big)_{i,j}$. This single map has kernel the intersection below. Since $R\otimes_k I$ surjects onto $RI$, we obtain the joint bound

$$
\operatorname{codim}_M\bigcap_{i,j}\ker(Hu_{ij}-\widetilde u_{ij}H)
                     \le d^2\dim I=O(Nd^3/P). \tag{11.3}
$$

This includes different lifts on the same diagram.

For (ii), the coefficients preserve the filtration by powers of $\tau$ and act by the specialized tuple on every successive quotient, by freeness and the choice of lifts. Split the filtration over $k$ and scale layer $i$ by $u^i$. Conjugating the tuple by this scaling and setting $u=0$ gives its associated graded. Thus copies of the fiber lie in the orbit closure of the jet tuple, as required. ∎

## 12. Interpolation and rounding of divisor coefficients

We complete the proof of Theorem 3.11. The frames at the left endpoint give a tuple for each symbol. Our goal is a single list of templates, with both the length of the list and the dimensions of its entries polynomial in $t$ and $d$. The uniform estimates of Section 4 allow us to use a single scale $P$ for the frames at both ends.

We interpolate the diagram of Definition 11.1 twice. First we compare one left jet of length $Jb$ with $b$ right jets of length $J$, by maps with small kernels and cokernels. On the right surface we round the divisor coefficients, replacing rank $n^\kappa$ by polynomial rank. A second interpolation samples the remaining line bundles on a fixed grid.

We choose both interpolation lengths so that the rank errors divided by the memory dimension are $O(d/P)$, as for the strips. With $P$ as in Section 11, take

$$
J=Q,\qquad (Pd)^2\le Q<q(Pd)^2,\qquad
 Q\le m<\ell Q,\qquad L=Q^2 , \tag{12.1}
$$

where $Q$ is a power of $q$ and $m$ a power of $\ell$. The jet length $J$ absorbs the first interpolation error. Using the same power for Frobenius kills the nilpotents on the thickened branches over each *right* jet, since $Q\ge\max(J,Pd)$. We first pass to the associated graded on the left, where the jet has length $Jb$ and need not be killed by $Q$. The denominator $m$ controls the rounding error after this Frobenius. We sample $L$ values of each parameter in the second interpolation. All scales are polynomially bounded in $t$, so $\log m=O(\log t)$ and $m\mid n$ for all sufficiently large $t$.

### 12.1. Interpolation between the two fibers

For a coherent sheaf $\mathcal{F}$ on a smooth projective connected curve $B$ and an effective divisor $D$ write $\mathcal{F}[D]=H^0(D,\mathcal{F}|_D)$. We use this notation objectwise on diagrams.

<!-- page 57 -->

**Lemma 12.1 (Interpolation of diagrams).** Let $D_1,D_2$ be effective divisors of the same degree $e$ on $B$. Let $\mathcal V$ be a finite diagram of coherent sheaves on $B$, locally free near $D_1$ and $D_2$. There is a diagram of vector spaces mapping to both $\mathcal V[D_i]$. At each object $\mathcal{F}$ the maps have kernel dimension at most $h^0(B,\mathcal{F})$ and cokernel dimension at most $h^1(B,\mathcal{F})$.

*Proof.* Choose a general $\mathcal{L}\in\operatorname{Pic}^e(B)$. Simultaneously for all objects, both $i$ and $j=0,1$ we have

$$
h^j(B,\mathcal{F}\otimes\mathcal{L}(-D_i))\le h^j(B,\mathcal{F}).
$$

Each condition holds at $\mathcal{L}=\mathcal{O}(D_i)$ and is open by semicontinuity [32, Chapter III, Theorem 12.8]. The twists by the Poincaré bundle form a flat family. Locally a finite free complex computes fiber cohomology [30, 7.7.4–7.7.5 and Remark 7.7.12(i)], so we can test the bounds by minors. The open sets meet since $\operatorname{Pic}^e(B)$ is irreducible. Take $H^0(B,\mathcal V\otimes\mathcal{L})$ and restrict to each $D_i$, using one trivialization of $\mathcal{L}|_{D_i}$ for all objects. The bounds follow from the restriction exact sequence. ∎

To compare the restrictions to $D_1$ and $D_2$, suppose the displayed bounds are at most $c$. At each object choose a linear lift from the image over $D_1$ to the common space, extend by zero on a complement and evaluate over $D_2$. The cokernel has dimension $\le 2c$, since the lift misses at most $c$ dimensions and evaluation misses at most $c$. Each arrow commutes up to rank $2c$. Indeed on the first image the two lifts differ only by an element of the kernel at the target. The complement of the first image costs at most another $c$ dimensions. This also handles a meromorphic arrow $v^{-1}u$ by including both regular arrows $u,v$ to a common target, provided $v$ is invertible over the divisors.

Apply Lemma 12.1 to the cover $B\to T$ of Lemma 10.3. Let $w_-$ be the preferred left point and $\mathcal R$ the set of $b$ points over the right endpoint. Use

$$
D_1=Jb[w_-],\qquad D_2=J\sum_{w\in\mathcal R}[w].
$$

These divisors have degree $Jb$. All the indicated points are unramified, so the jet lengths also refer to the parameters on $T$.

For a fixed symbol use the bundles of Proposition 10.8 on the branches of thickness $Pd$ and on their corner. Twist all three by $\mathcal{O}(PD_{\mathrm{exc}}+C)$ and push to $T$. By the action of the finite algebra of $B$ over $T$ these are coherent sheaves on $B$ and the restriction arrows are defined over $B$. To recover $X'=x^P$ and $Y'=y^P$, let $D_{\rm pole}$ be the sum of the pole divisors of $x,y$, avoiding both endpoint crossings. With $s_0$ the canonical section of $\mathcal{O}(D_{\rm pole})$, $s_0,s_0x,s_0y$ are regular by normality. Their $P$th powers map to a single extra corner object twisted by $P D_{\rm pole}$. The first map is invertible on the endpoint jets. Composing its inverse with either of the others gives the required operator, with rank error bounded by the sum of the two arrow errors.

On the indicated sheets these sheaves are locally free and yield exactly the requisite jet diagrams. Indeed over the strict local traits the corresponding idempotents recover the carrier restrictions. The thick branches are flat there and Lemma 11.2 gives higher vanishing, so cohomology and base change apply [32, Chapter III, Theorem 12.11], [75, Tag 0A1H]. Locally a finite free complex computes cohomology after every base change. Since the closed fiber has cohomology only in degree zero, splitting off contractible summands leaves a free module in that degree. The corner is finite flat there.

Put $h_0=Pd$. For each object of the diagram the sum $h^0+h^1$ is $O(gb h_0^3)$. Indeed, compute on $T$ by finiteness of $B\to T$. For a direct image, degree-zero cohomology is unchanged and degree-one cohomology injects into that upstairs by Leray. On each thick branch we have $h_0$ normal layers on a fixed surface. The corner has $h_0^2$ layers on the section curve, by filtering successively in the two normal directions. Each layer is a source bundle of rank $gb$ with a twist of numerical norm $O(h_0)$, including the extra pole twist. By Lemmas 4.4 and 4.2, the total bound is thus $O(gb h_0\cdot h_0^2)$ on a branch and $O(gb h_0^2\cdot h_0)$ at the corner. No estimate of the genus of $B$ enters.

<!-- page 58 -->

The common memory dimension on either divisor is $P^2Jgb$. The relative error in the comparison of diagrams is therefore

$$
O\left(\frac{gb(Pd)^3}{P^2Jgb}\right)
                           =O(d/P).
$$

Let $\mathbf u_a$ be the tuple on $X$ for a single copy of $T_a^{(0)}$ and $\mathbf v_{a,w}$ the tuple on the length-$J$ jet at $w\in\mathcal R$. By Lemma 11.6,

$$
\mathbf u_a^{\oplus Jb}\quad\text{reduces to}\quad
 \bigoplus_{w\in\mathcal R}\mathbf v_{a,w}. \tag{12.2}
$$

Indeed, interpolation identifies the tuples on the two jet divisors after a single change of basis on a common subspace of relative codimension $O(d^3/P)$. On the long left jet, passing to the associated graded puts $Jb$ copies of the fiber tuple in the orbit closure of the jet tuple. This gives (12.2).

The direction matters. Grading a right jet would show that copies of its fiber tuple reduce to $\mathbf v_{a,w}$. To replace $\mathbf v_{a,w}$ by those copies we would need the reverse reduction. For instance, multiplication by $1+\tau$ modulo $\tau^2$ specializes to two copies of the identity by scaling the filtration. The identity has a one-point conjugacy orbit and cannot specialize back to that Jordan block. We must round on the full right jet.

### 12.2. Rounding divisor coefficients on the right fiber

Fix $w\in\mathcal R$. Write $S_J$ for the pullback of $Y$ to the length-$J$ jet at $w$, $S=Y_r$ for its closed fiber and $\Sigma=\Sigma_1\cup\Sigma_2$ for the two reduced branches on $S$. Write $\Sigma^+$ for the union of the branches of thickness $Pd$ over the jet. Absolute $Q$-power Frobenius factors through a map of pairs $\Phi:(S_J,\Sigma^+)\to(S,\Sigma)$. Indeed at the crossing the ideal of $\Sigma$ in $\Sigma^+$ is $(\tau,xy)$, with $\tau^J=(xy)^{Pd}=0$, and $Q=J\ge Pd$ kills both generators. Elsewhere replace $xy$ by one branch equation. Powering includes scalars. By topological invariance on both members of the pair [75, Tag 03SI], identifying the band by base change, we get

$$
\Phi^*:H^2(S,\Sigma;\mu_n)\xrightarrow{\ \sim\ }
                          H^2(S_J,\Sigma^+;\mu_n).
$$

Fix a symbol $a$. Choose the unique pointed class on $(S,\Sigma)$ whose pullback by $\Phi$ is the given class on the jet. By Lemma 10.3 the original absolute class on $S$ comes from a line of degree zero on both branches. An inverse exponent of $Q$ modulo $n$ gives the same conclusion for the inverse image, since absolute Frobenius raises the line to its $Q$th power. Choose divisors $D'_1,\ldots,D'_{r_0}$ generating the kernel of the two degrees on $\operatorname{NS}(S)$, including torsion. By Kummer theory and divisibility of $\operatorname{Pic}^0_{S/k}(k)$, we can reduce the coefficients modulo $n$. Thus we can represent the inverse image by the gerbe of $n$th roots of $\mathcal{O}(A_0)$ for

$$
A_0=\sum_i a_iD'_i,\qquad 0\le a_i<n .
$$

Transfer the pointing through the equivalence. The line bundle alone would forget it.

Define $A_1=\sum_i b_iD'_i$ by rounding $ma_i/n$ to a nearest integer $b_i$. There are at most $(m+1)^{r_0}$ possibilities. For each $A_1$ choose a pointing of the gerbe of $m$th roots of $\mathcal{O}(A_1)$ along $\Sigma$. Such a root on $\Sigma$ exists by divisibility on each Jacobian and gluing at the single node. Pull the pointed class back by $\Phi$ and restrict it to the closed pair. Proper base change for the pair extends this restriction over the strict local trait at the right endpoint. Nil-invariance identifies the resulting pointed class on the jet with the one pulled back by $\Phi$. We need no extension of $\Phi$ or of the divisors themselves. Choose a carrier of rank $g'=m^\kappa$ by Proposition 10.7. For each *rounded divisor* $A_1$ fix this pointing and carrier once for all sheets and symbols.

<!-- page 59 -->

On the product of the two pulled-back gerbes let $\mathcal W$ be the pullback of the ratio of the universal root lines, original over rounded. This line has charges $(1,-1)$ and on $S$ its numerical class has norm

$$
\left\|Q\left(\frac{A_0}{n}-\frac{A_1}{m}\right)\right\|
 \ \le\ \frac{Q}{2m}\sum_i\|D'_i\|=O(1).
$$

In pointed evaluation on $\Sigma^{+}$ the line is $\Phi^*\mathcal N$ for a multidegree-zero line $\mathcal N$ on $\Sigma$, the ratio of the roots given by the two pointings before pullback.

Write $\mathcal U$ and $\mathcal U'$ for the original and *rounded carriers* on $S_J$, pulled to the product gerbe. Compare $\mathcal U$ with $\widetilde{\mathcal U}=(\mathcal U')^{\oplus g/g'}\otimes\mathcal W$. They have the same rank and charges. Thus $\mathcal U^\vee\otimes\widetilde{\mathcal U}$ descends to an ordinary bundle on $S_J$. Its restriction to $S$ is bounded by Lemma 4.4, applied to the two carriers with the additional line $\mathcal W$ and both Frobenius parameters equal to one. Consequently, taking $D_*$ to be the restriction to $S_J$ of a sufficiently large fixed multiple of $C$, we can choose a map

$$
\mathcal U\longrightarrow\widetilde{\mathcal U}(D_*)
$$

invertible at the crossing. In fact, after this twist the descended bundle on $S$ is generated by sections and has vanishing $H^1$. Prescribe an isomorphism at the point and lift the resulting section successively through the jet layers by this vanishing. The map is invertible on the whole corner by Nakayama's lemma.

Keep $D_*$ in the rounded bundle. This is a fixed additional pole divisor allowed by Lemma 11.2. In the two pointings our map commutes with restrictions and coordinate multiplication, and is invertible on the corner. This already suffices for Lemma 11.6(i), regardless of what happens to the branch section spaces.

**Definition 12.2 (Rounded tuple).** For a rounded divisor $A_1$ and a line bundle $\mathcal N$ of multidegree zero on $\Sigma$, form the diagram of branch sections of the rounded carrier with the fixed twist by $D_*$ and the additional twist by $\Phi^*\mathcal N$ on the branches. Choose lifts linear over the length-$J$ jet ring as in Proposition 11.3. The *rounded tuple* $\mathbf a_{A_1}(\mathcal N)$ is the tuple extracted from this diagram as in Definition 11.4.

For the line $\mathcal N$ given by the two pointings we have proved

$$
\mathbf v_{a,w}\quad\text{reduces to}\quad
 \mathbf a_{A_1}(\mathcal N)^{\oplus g/g'}.
$$

Each copy has memory dimension $P^2Jm^\kappa$. For fixed $A_1$ the only remaining dependence on the sheet and symbol is the line $\mathcal N$.

### 12.3. Sampling line bundles of multidegree zero

Fix a base point $o_i$ on each $\Sigma_i$ and put $u_i=\operatorname{genus}(\Sigma_i)$, $u=u_1+u_2$. By Riemann–Roch the restrictions of $\mathcal N$ have the form

$$
\mathcal{O}_{\Sigma_i}\Big(\sum_{j=1}^{u_i}v_{ij}-u_io_i\Big),
       \qquad v_{ij}\in\Sigma_i(k).
$$

They determine $\mathcal N$ up to isomorphism since the node is separating. Vary one point at a time. Write $\mathcal N(v)$ for the line bundle obtained by replacing $v_{ij}$ by $v\in\Gamma(k)$, where $\Gamma=\Sigma_i$. Over $\Gamma$ the diagonal gives the varying point. Normalize the family on this component by tensoring with the inverse of its restriction along the node, pulled up from $\Gamma$. This gives a family on $\Sigma\times \Gamma$ by gluing to the constant family on the other component with a chosen trivialization there at the node.

Pull this family to $\Sigma^{+}\times \Gamma$ by factoring the absolute $Q$-power Frobenius of the *whole product* through $\Sigma\times \Gamma$. Naturality for each point section shows that the fiber over $v$ is exactly $\Phi^*\mathcal N(v)$. For instance a local diagonal equation $x-s$ pulls back to $x^Q-s^Q$, which at $s=v$ specializes to $(x-v)^Q$. On the reduced product the family is its original $Q$th tensor power. In particular the numerical norm of the varying line there is $O(Q)$ uniformly in the fixed parameters.

<!-- page 60 -->

For this coordinate choose $L=Q^2$ distinct points $v_1,\ldots,v_L$ of $\Gamma$, once for all rounded carriers. The product of these sets over the $u$ coordinates is our sampling grid. Abbreviate $\mathbf a_{A_1}(\mathcal N(v))$ to $\mathbf a(v)$, keeping the other coordinates fixed. Then

$$
\mathbf a(v)^{\oplus L}\quad\text{reduces to}\quad
            \bigoplus_{j=1}^{L}\mathbf a(v_j).
$$

Indeed compare $L[v]$ with $\sum_j[v_j]$ by Lemma 12.1. Push the branch and corner bundles, twisted by $\mathcal{O}(PD_{\mathrm{exc}}+C+D_*)$ and the varying line, to $\Gamma$. All arrows are regular now since $x,y$ are defined on the whole right corner. Base change follows from Lemma 11.2 on all fibers. We keep the length-$J$ jet throughout. Including its $J$ layers, we now have $Jh_0$ layers on a fixed product surface at a branch and $Jh_0^2$ layers on a fixed curve at the corner, with $h_0=Pd$. Each carries rank $g'=m^\kappa$ pulled from the fixed component or point. The normal, pole and varying line twists have numerical norm $O(Q)$ since $h_0\le Q$. By Lemmas 4.4 and 4.2, the bound on $h^0+h^1$ is $O(Jg'(h_0Q^2+h_0^2 Q))=O(Jg'h_0Q^2)$. The comparison error relative to the memory dimension is

$$
O\left(\frac{Jg'PdQ^2}{P^2JLg'}\right)=O(d/P).
$$

On the product of the two jets choose lifts linear over both parameters extending the chosen lifts on the $J$-jet by Proposition 11.3. In Lemma 11.6(ii) take the associated graded *only in the parameter of $\Gamma$*. Its fiber still contains the full $J$-jet. Together with the comparison in part (i) this proves the asserted reduction.

*Conclusion of the proof of Theorem 3.11.* Repeating for the $u$ coordinates reduces $L^u$ copies of each rounded tuple to the common grid. Fix the choices of lifts there once for all, as permitted by Lemma 11.6(i). In particular the entire list has at most $(m+1)^{r_0}L^u=O((Pd)^{2r_0+4u})$ entries of dimension $P^2Jm^\kappa=O(P^2(Pd)^{2+2\kappa})$. For $T_a$ in Theorem 3.11 take $JbL^u$ copies of the left bundle $T_a^{(0)}$ of Proposition 10.7, giving rank $gJbL^u$. Repeat the frames of Proposition 11.3 accordingly. Direct sums preserve the source bounds and the pole bound $D_0=(D_{\mathrm{exc}}+C)|_X$. The common memory $M_t$ has dimension

$$
P^2gJbL^u=\exp(O(t)).
$$

With all repetitions included from the start, each row of the following table reduces to the next. The product of the two middle columns is the same throughout.

| Stage | Blocks with repetition | Dimension per block | Choice of block |
| --- | --- | --- | --- |
| Left fiber | $JbL^u$ | $P^2g$ | $a$ |
| Right jets | $bL^u$ | $P^2Jg$ | $a,w$ |
| Rounded carriers | $bL^u g/g'$ | $P^2Jg'$ | $A_1,\mathcal N$ |
| Sampled carriers | $bL^u g/g'$ | $P^2Jg'$ | $A_1$, grid point |

By (12.2), rounding and sampling, the tuple of all $d^2$ coefficients lies in the closure of simultaneous conjugates of direct sums from the list with additive errors. The errors in direct sums are weighted by dimension, so there is no factor counting sheets or copies. Both interpolation errors, the strip errors and $\dim I/N$ in (11.3) are $O(d/P)$. Thus *before taking closure*, after the fixed number of comparisons, all coefficient errors vanish on a common subspace of relative codimension at most

$$
\eta_t=O(d^3/P)=O(t^{-12})\le t^{-10}
$$

<!-- page 61 -->

for all large $t$. The sum of the dimensions on the list, counting each type once, is $O(P^2(Pd)^{2+2\kappa+2r_0+4u})$, polynomial in $t,d$. This proves the theorem. ∎

**Remark 12.3.** If we replace the scale in Theorem 3.11(ii) by a power $P$ of $q$ of order $\exp(\sqrt t)$, the conclusions hold with subexponential list length and block dimensions in place of polynomial bounds, and joint error smaller than every inverse power of $t$. Keep $d$ polynomially bounded. The estimates use the lower bound on $P$, and the remaining scales in (12.1) are polynomial in $P,d$. In particular $\log m=o(t)$, so $m\mid n$ eventually. The memory still has dimension $\exp(O(t))$, the logarithm of the sum of dimensions on the list is $o(t)$, and the error is $O(d^3/P)$. Even bounding each coefficient error separately and summing over $d^2$ coefficients would give the same decay faster than any inverse power. Theorem 5.1 and Corollary 7.2 apply at either scale.

### 12.4. Proof of the surface theorem

*Proof of Theorem 1.1.* Suppose the cycle map is not surjective. Take $d=t^{14}$ in Theorem 3.11. Its first three assertions give the data for Theorem 5.1, with a bounded kernel $H_t$ and a fixed number of rows. Choose a power of two $s$ in $[t^2,2t^2)$ and the least power $R$ of $q$ at least $t^{13}$. With the constants $A,C$ of Theorem 5.1 we have $qAR\le d$ eventually, and $Cs/R=O(t^{-11})\le t^{-10}$ for all large $t$. The workspace has polynomial dimension, so $\log\dim W=O(\log t)=o(st)$. We have obtained the rank gap forbidden by Theorem 2.7, since the same letters admit simultaneous approximation by Theorem 3.11(iv). This contradiction proves that the cycle map is surjective.

It remains to count the pole order. On the disjoint union of geometric components, the span of divisor classes in $H^2(1)$ is nondegenerate for the sum of the intersection pairings by the index theorem on each component. Frobenius acts through a finite group on this span. Its fixed part has dimension $\rho_S$ by orbit sums. The orthogonal complement is stable under Frobenius, and the surjectivity just proved excludes a fixed vector there. This excludes any generalized $1$-eigenvector there as well. Thus $1$ has algebraic multiplicity $\rho_S$ in $H^2(1)$. By the trace formula and purity [19, (1.5.4) and Theorem 1.6], only $H^2$ contributes at $s=1$ and the pole order is this multiplicity. ∎

<!-- page 62 -->

## Part III. The Birch and Swinnerton-Dyer formula and the Main Theorem

Theorem 1.1 has two independent consequences. In Section 13 we deduce the Birch and Swinnerton-Dyer formula over global function fields. In Section 14 we deduce the Main Theorem directly from Theorem 1.1.

## 13. From divisors to the Birch and Swinnerton-Dyer formula

We return to the global function field $K=\mathbb{F}_q(B)$ and the abelian variety $A/K$ of Section 1.2. Write $k_0=\mathbb{F}_q$ for the constant field and $k=\overline{\mathbb{F}}_p$ for its algebraic closure. We embed $A$ in a Jacobian to deduce the finiteness of $\text{Ш}(A/K)$ from Theorem 1.1. We then use the same Jacobian to calculate the leading coefficient of $L(A,s)$.

### 13.1. Finiteness of the Tate–Shafarevich group

**Lemma 13.1.** If a smooth projective surface $Y/\mathbb{F}_q$ satisfies Theorem 1.1 at one prime $\ell\ne p$, then $\operatorname{Br}(Y)$ is finite.

*Proof.* Work on each connected component over its full field of constants. Indeed Frobenius permutes the geometric components of a connected surface transitively. Restriction to one identifies the invariants with those of the corresponding power of Frobenius there.

For Milne's finiteness theorem [50] we use the proof valid in all characteristics [53, Lemma 9.1]. For corrections to that paper see [54, §8]. For $r=1$ the hypothesis $T'(Y,1,\ell)$ is precisely the stated surjectivity. The conclusion concerns the whole group $H^2_{\mathrm{\acute et}}(Y,\mathcal K_1)=H^2_{\mathrm{\acute et}}(Y,\mathbb{G}_m)$, including the characteristic part. The finiteness of this group uses the integral argument of that lemma in addition to the rational cycle map. ∎

For the embedding method see Milne [51, III, proof of Corollary 9.3]. For the reduction up to isogeny see Geisser [24, proof of Corollary 5.4]. We shall arrange a closed immersion into a Jacobian. The rational points of the quotient then control the kernel on torsors. In characteristic $p$ this requires checking the kernel of the embedding also on tangent spaces.

**Proposition 13.2.** For every abelian variety $A$ over a global function field $K$, the group $\text{Ш}(A/K)$ is finite.

*Proof.* We may suppose $g=\dim A>0$. In $X=A^\vee$ take a smooth complete intersection curve $\Gamma$ through $0$ cut out by $g-1$ members of a sufficiently high very ample system $|H|$ (see also [23]). Bertini applies successively since $K$ is infinite and the system through $0$ separates first jets elsewhere and spans the cotangent space at $0$. For $g=1$ take $\Gamma=X$.

For every $M\in\operatorname{Pic}^0(X_{\bar K})$ and $j\ge1$, $H^a(X_{\bar K},M(-jH))=0$ for $a<g$. The bundle $M^{-1}(jH)$ is a translate of $\mathcal{O}(jH)$ by surjectivity of the polarization [56, §8]. Indeed the reduced connected part of its kernel acts projectively on the complete linear system. A map from this proper group to the affine projective linear group is constant, so the translations fix every point of the embedding. Thus the kernel is finite and equality of dimensions gives surjectivity. Now use Serre duality and Serre vanishing. In the Koszul resolution of $M|_{\Gamma_{\bar K}}$ quotient out the copy of $M$ in degree zero. The terms left in degrees $-j$ contribute only in total degrees $\ge g-j\ge1$. Restriction is an isomorphism on $H^0$ and injective on $H^1$. Taking $M=\mathcal{O}$ gives geometric connectedness and injectivity on tangent spaces for

$$
A=\operatorname{Pic}^0_{X/K}\longrightarrow J=\operatorname{Jac}(\Gamma).
$$

Any $M$ in the geometric kernel has a nonzero section, whose effective numerically trivial divisor must vanish. Thus the kernel has one geometric point and zero tangent space. It is trivial as a group scheme, giving a closed immersion.

<!-- page 63 -->

Take a regular integral projective model $\pi:Y\to B$ of $\Gamma$ by normalizing its projective closure and resolving the resulting excellent surface [75, Tag 0BGP]. The map is flat by torsion freeness over the local rings of $B$, and $\pi_*\mathcal{O}_Y=\mathcal{O}_B$ by normality of $B$ and geometric integrality of $\Gamma$. The geometric fibers are connected by Stein factorization. Thus $H^0(Y,\mathcal{O}_Y)=\mathbb{F}_q$ and $Y$ is geometrically connected. It is smooth over the perfect field $\mathbb{F}_q$. The point $0$ extends to a section by properness. The Artin–Grothendieck comparison [74, Theorem 3.1], [29, §4, (4.41), (4.42), (4.45)] gives

$$
\text{Ш}(J/K)\simeq\operatorname{Br}(Y).
$$

Indeed $B$ is excellent and complete with $\operatorname{Br}(B)=0$, and the section makes the global, local and strictly local indices one. Henselizations and completions give the same local conditions [29, Complément (4.9)]. By Theorem 1.1 and Lemma 13.1 this group is finite. The kernel of $H^1(K,A)\to H^1(K,J)$ is an image of $(J/A)(K)$, hence finitely generated by Mordell–Weil and finite since $H^1(K,A)$ is torsion. Indeed every torsor splits over a finite separable extension, so its class is killed by the extension degree. Thus $\text{Ш}(A/K)\to\text{Ш}(J/K)$ has finite kernel. Its image is finite since $\text{Ш}(J/K)$ is finite, so $\text{Ш}(A/K)$ is finite. ∎

### 13.2. The leading coefficient

For $A=0$ both sides of (1.1) equal one. Suppose $A\ne0$. For Schneider's result away from $p$ and the general conditional theorem see Kato and Trihan [39, pp. 537, 541]. For the corresponding conditional result in odd characteristic with everywhere good reduction, see Bauer [5, Theorems 4.6–4.8]. Using Proposition 13.2 we compare two calculations of the value after removing $(1-q^{1-s})^r$. As the constant field varies, the groups of torsors under the Néron model $\mathcal{A}$ give the geometric Tate–Shafarevich group of Definition 13.4. Its Tate modules account for a Frobenius determinant. Its connected component contributes a power of $q$. To compute the exponent we compare torsors killed by a power of $p$ with infinitesimal deformations of the trivial torsor.

Write $q=p^f$, $\bar B=B_k$ and $K'=k(B)$. Write $\gamma$ for arithmetic Frobenius on $k$ over $k_0$ and $\Phi=\gamma^{-1}$ for geometric Frobenius.

**Definition 13.3 (Trace and Lang–Néron group).** The *$K/k_0$-trace* of $A$ is an abelian variety $T$ over $k_0$ with a homomorphism $\tau:T_K\to A$ universal in the following sense. For every abelian variety $C$ over $k_0$ and homomorphism $u:C_K\to A$ there is a unique homomorphism $h:C\to T$ over $k_0$ with $u=\tau\circ h_K$. The *Lang–Néron group* over $K'=k(B)$ is

$$
M=A(K')/\tau(T(k)).
$$

Since $K/k_0$ is regular, the trace commutes with extension of constants to $k$ and $\tau$ has infinitesimal kernel [15, Theorems 6.8 and 6.12]. Thus we identify $T(k)$ with a subgroup of $A(K')$. The group $M$ is finitely generated [15, Theorem 7.1]. Put $b=\dim T$ and $\chi=\chi(B,\operatorname{Lie}\mathcal{A})$. Set $R=\det'(1-\Phi\mid M\otimes\mathbb{Q})$, taking the determinant on the quotient by the fixed subspace. Some power of $\Phi$ fixes a finite set of generators, so $R$ is positive and unchanged on replacing $\Phi$ by $\gamma$.

The *perfection* of a scheme in characteristic $p$ is its inverse limit under Frobenius. On fields this amounts to adjoining all $p$-power roots.

**Definition 13.4 (*Geometric Tate–Shafarevich group*).** Let $\mathbf S=\mathbf H^1(B,\mathcal{A})$ be Suzuki's perfect group over $k_0$, the étale sheafification of $L\mapsto H^1_{\mathrm{\acute et}}(B_L,\mathcal{A}_L)$ on filtered unions of finite products of perfections of finitely generated fields over $k_0$ [68, Propositions 2.7.8, 3.2.3 and Theorem 3.4.1]. Put $d=\dim\mathbf S^0$ and let $D$ be the maximal divisible subgroup of $\mathbf S(k)$.

We use only algebraically closed extensions $L/k_0$. They are unions of perfections of finitely generated fields and their étale covers split. Hence $\mathbf S(L)=H^1_{\mathrm{\acute et}}(B_L,\mathcal{A}_L)$ naturally in $L$. Perfection preserves dimension and points over perfect fields. By Suzuki's theorem $\mathbf S^0$ is the perfection of a smooth connected unipotent group. Each $\mathbf S[n]$ is the perfection of a group of finite type. The divisible subgroup is étale with finite $n$-torsion, and the quotient by it has finitely many components. Its identity component still has dimension $d$, since $\mathbf S^0$ has bounded $p$-power exponent.

<!-- page 64 -->

#### 13.2.1. Duality over the locus of good reduction

Let $U\subset B$ be the open set where $A$ has good reduction. Proposition 3.2.1 of [68] uses Theorem 3.1.3 there on $U$ for $A[n]$ and $A^\vee[n]$ for arbitrary $n$. In Step 4 of the latter proof the filtration by groups of height one (killed by relative Frobenius) and their duals applies to the $p$-primary part. First separate the $p$-primary and prime-to-$p$ summands by the complementary idempotents in $\mathbb{Z}/n$.

For a summand $N$ killed by $m$ prime to $p$, the sheaves $N$ and $N^D=\underline{\operatorname{Hom}}(N,\mu_m)$ are finite étale. Over algebraically closed constants use curve duality [52, Theorem 14.7]

$$
H^i(U,N^D)\times H_c^{2-i}(U,N)
       \longrightarrow H_c^2(U,\mu_m)\simeq\mathbb{Z}/m .
$$

This gives the pairing in [68, Theorem 3.1.3] with descent. The cohomology sheaves are finite étale by base change. Check on separably closed fields, here perfect, then pass to finite products and filtered unions [68, Propositions 2.7.5 and 2.7.8]. Localization gives the same compact supports after completion. Indeed completion preserves the finite separable extensions of a henselian discretely valued field, as in the proof of [51, III, Lemma 8.1]. For any residue field the unique prolongation of the valuation ensures that completion preserves degrees. Applying this to Galois closures gives full faithfulness. Conversely, approximate a separable minimal polynomial over the completion by one over the original field and apply Krasner's lemma. By Kummer the trace in [68, (3.1.1)] is degree modulo $m$ after extension by zero to the complete curve. By local cyclic decomposition the derived internal dual of a finite étale group into $\mathbb{Z}$ is its Pontryagin dual shifted by $[-1]$. The further shift $[-1]$ pairs degrees adding to two.

For a nonzero generic $p$-group take the kernel of relative Frobenius if the group is nonétale. This is nonzero by the tangent space criterion. Otherwise take the subgroup killed by $p$, whose dual becomes a product of copies of $\mu_p$ after separable extension. Induct on the order of the quotient. To extend a height-one factor, write its restricted Lie algebra operation as $x\mapsto Cx^{[p]}$ in a generic basis of size $a$, where $x^{[p]}$ is obtained by raising each coordinate to the $p$th power. For an effective divisor $D_0$ with $(p-1)D_0$ dominating the poles of $C$, the lattice $\mathcal{O}(-D_0)^a$ is stable, giving an extension by [51, III, B.4–5]. Dualize for a dual factor. Spreading the filtration out on a smaller open now permits Steps 1–3 of the same proof.

#### 13.2.2. Two expressions for the leading coefficient

Besides the action of Frobenius on $M$, we need its action on the trace $T$ and on the divisible subgroup $D$ of Definition 13.4.

**Definition 13.5 (*Frobenius polynomials*).** For any prime $l$, including $p$, let

$$
V_lD=(\varprojlim_m D[l^m])\otimes_{\mathbb{Z}_l}\mathbb{Q}_l,
$$

with transition maps given by multiplication by $l$. Fix $\ell\ne p$ and put

$$
P_0(t)=\det(1-t\Phi\mid H^1_{\mathrm{\acute et}}(T_k,\mathbb{Q}_\ell)),\qquad
 N(t)=\det(1-qt\Phi\mid V_\ell D).
$$

Lemma 13.7 computes the right side of (1.1) divided by $(\log q)^r$. On the analytic side Lemma 13.12 identifies $N(t)$ as a factor of the numerator of $L(A,s)$ for $t=q^{-s}$. The two prospective values are

$$
\frac{q^{\chi+d}R\,\#D^\gamma}{\#T(k_0)^2}
 \qquad\text{and}\qquad
 \frac{q^b R\,N(1/q)}{\#T(k_0)^2}.
$$

Thus the equality we need is

$$
N(1/q)=q^{\chi+d-b}\#D^\gamma . \tag{13.1}
$$

<!-- page 65 -->

The Tate modules will account for $\#D^\gamma$. We shall compute $d$ by deforming torsors on $A$ itself in Section 13.3, before passing to a summand of a Jacobian. Section 13.5 will complete the comparison.

**Definition 13.6 (Weil-étale cohomology and its differential).** Write $\mathcal{B}$ for the Néron model of $A^\vee$ and $\mathcal{B}^0$ for its open subgroup of fiberwise identity components. For $\mathcal U=\mathcal{A}$ or $\mathcal{B}^0$, the *Weil-étale groups* are

$$
W^i(\mathcal U)=H^i_W(B,\mathcal U)
   =H^i\bigl(\langle\gamma\rangle,R\Gamma_{\mathrm{\acute et}}(\bar B,\mathcal U)\bigr).
$$

The *differential* on $W^*(\mathcal U)$ is cup product with the character $e:\langle\gamma\rangle\to\mathbb{Z}$ of the infinite cyclic Weil group sending arithmetic Frobenius $\gamma$ to $1$ [25, (5), (7)]. When the cohomology groups of $(W^*(\mathcal U),e)$ are finite and vanish outside finitely many degrees, its *inverse Euler characteristic* is

$$
\prod_i\bigl(\#H^i(W^*(\mathcal U),e)\bigr)^{(-1)^{i+1}}.
$$

**Lemma 13.7.** The right side of (1.1) divided by $(\log q)^r$ equals

$$
\frac{q^{\chi+d} R\,\#D^\gamma}{\#T(k_0)^2}.
$$

*Proof.* We use the arithmetic calculation of Geisser and Suzuki [25, §8]. We first verify directly the finiteness needed there. For either model $\mathcal U$ of Definition 13.6, put $H^i_{\mathcal U}=H^i_{\mathrm{\acute et}}(\bar B,\mathcal U)$. Then the cyclic calculation [25, (5), (7)] gives

$$
0\longrightarrow (H^{i-1}_{\mathcal U})_\gamma
 \longrightarrow W^i(\mathcal U)\longrightarrow
 (H^i_{\mathcal U})^\gamma\longrightarrow0.
$$

Cup product projects to the invariants and maps them to the coinvariants in the next degree. By [25, (6)], the torsion of $W^1(\mathcal U)$ is $H^1_{\mathrm{\acute et}}(B,\mathcal U)$, finite by Proposition 13.2 for $A$ and $A^\vee$ and [51, III, Proposition 9.2]. Indeed the image from the connected to the full model in arithmetic degree one is the locally trivial group. The kernel and cokernel are finite by the component sequence.

Over $\mathbb{Q}$, the map $e:W^0(\mathcal U)\to W^1(\mathcal U)$ is an isomorphism by [25, (5), (7)]. Indeed geometric $H^1$ is torsion, and geometric sections tensored with $\mathbb{Q}$ have finite Frobenius action by Lang–Néron. Passing to the open subgroup with connected fibers changes both groups only by finite groups. The Poincaré biextension $\mathcal P$ extends over $\mathcal{A}\times_B\mathcal{B}^0$ [51, III, C.12]. It pairs $W^1(\mathcal U)$ with $W^0$ of the other model into $\mathbb{Z}$. On the image of $e$ this is, up to sign, the degree pairing $\delta(x,y)=\deg(x,y)^*\mathcal P$ [25, (8)–(10) and Proposition 8.2]. Indeed $e$ on $W^1(\mathbb{G}_m)=\operatorname{Pic}(B)$ is degree into $W^2(\mathbb{G}_m)=\mathbb{Z}$, by the cyclic calculation, vanishing of the geometric Brauer group of the curve and Lang's theorem on its Jacobian.

To check the normalization, extend $\mathcal P$ as a line bundle on a projective compactification over $B$. Start with a coherent extension on a compactification of the quasi-projective product. Take the closure of the open model in the projectivization of rank-one quotients and use its tautological line bundle. Expressing it as a difference of very ample bundles shows that $\delta(x,y)\log q$ is a Weil height for the generic bundle up to bounded error. Indeed a section pulls each projective hyperplane bundle back to a line of degree equal to the sum of the local height contributions with weights $\deg v$.

Apply this to $(nx,ny)$ and divide by $n^2$. Bilinearity of the biextension gives $\delta(x,y)\log q$ as the canonical bilinear height, with the sign set by the Poincaré convention [15, Remark 9.9 and Theorem 9.10]. No factor of two enters its absolute determinant. The pairing is nondegenerate on free quotients since the trace points over $k_0$ are finite [15, Theorem 9.15 and Corollary 9.17]. The same argument works over each finite extension of constants. Consequently $W^1(\mathcal U)$ modulo torsion embeds in the integral dual of a finitely generated group. Thus $W^1(\mathcal U)$ is finitely generated.

<!-- page 66 -->

By [25, (5)], $H^1_{\mathrm{\acute et}}(\bar B,\mathcal U)^\gamma$ is a torsion quotient of $W^1(\mathcal U)$, hence finite. On the maximal divisible subgroup of $H^1_{\mathrm{\acute et}}(\bar B,\mathcal U)$, the $l$-primary part for each prime $l$ is a finite sum of copies of $\mathbb{Q}_l/\mathbb{Z}_l$ [68, Theorem 3.4.1(2), (3)]. Thus $1-\gamma$ acts by a matrix of nonzero determinant on each Tate lattice, with unit determinant away from the primes dividing the order of the fixed subgroup. The order of this one fixed subgroup clears the denominators of all the inverses. Thus $1-\gamma$ is invertible on the rationalization of the product of Tate lattices.

**Integral duality.** Let $C$ and $C_{\mathcal{B}^0}$ be Suzuki's geometric cohomology complexes of $\mathcal{A}$ and $\mathcal{B}^0$, respectively. Write $\mathrm{SD}$ for the derived internal dual into $\mathbb{Z}$ and use the subscript $\mathrm{div}$ for the maximal divisible subgroup. For the *full rational Tate module* $V$ we take the product of the integral Tate modules at all primes and then tensor with $\mathbb{Q}$. We use directly the triangle of [68, Theorem 3.4.1(5)]

$$
C_{\mathcal{B}^0}^{\mathrm{SDSD}}\longrightarrow C^{\mathrm{SD}}
   \longrightarrow V\mathbf H^1(C_{\mathcal{B}^0})_{\rm div}
   \longrightarrow C_{\mathcal{B}^0}^{\mathrm{SDSD}}[1].
$$

Write $W$ for derived invariants under the infinite cyclic group generated by $\gamma$. Applying $W$ to the last module gives zero cohomology by the preceding calculation for $\mathcal{B}^0$. The first two comparisons of [68, Proposition 4.2.9] give

$$
W(C_{\mathcal{B}^0})\ \simeq\ R\operatorname{Hom}_{\mathbb{Z}}(W(C),\mathbb{Z})[-1].
$$

Here the fiber lost in passing to the double dual comes from the inverse limit under multiplication of the abelian part of the section group. Lang's isogeny is invertible on that limit. For the single dual the shift is the projection of $W(\mathbb{Z})=\mathbb{Z}\oplus\mathbb{Z}[-1]$ onto its degree-one term [69, (10.1)–(10.4)]. Together with geometric degree it gives the pairing just used.

To explain the integral interpretation, for both models geometric $H^1$ has finite coinvariants. The divisible part has none by the Tate lattice calculation and the connected unipotent part has none by Lang's theorem. The remaining component group is finite. Geometric $H^2$ has finite invariants and zero coinvariants by [68, Theorem 3.4.1(6a,b)] and the degree-two calculation below. Thus $W^2$ is finite and higher groups vanish. The geometric groups on restriction to the pro-Zariski site give the constant sheaves of their geometric points. The cyclic sequences then give constant Weil groups as well [69, (10.2)–(10.3)]. Evaluation is exact since covers of the final object split. For these bounded complexes with finitely generated cohomology, finite free resolutions compute the integral dual after evaluation. Both complexes are perfect over $\mathbb{Z}$, so dualizing gives the comparison in [25, Proposition 7.1]. This argument needs no vanishing for integral lattices in degree two over $k_0$.

**The arithmetic value.** Geisser and Suzuki [25, proof of Proposition 8.3] now give the value in the lemma as $q^\chi$ times the inverse Euler characteristic of $(W^*(\mathcal{A}),e)$ in Definition 13.6. This calculation precedes their use of the leading coefficient formula. To see the cancellation of indices, let $Y'=A^\vee(K)$, $Y'_0=\mathcal{B}^0(B)$ and let $I$ be the index on free quotients. Then

$$
[Y':Y'_0]=I\,\#Y'_{\rm tors}/\#(Y'_0)_{\rm tors}.
$$

The same alternating product for the torsion subgroups of the Weil-étale groups is

$$
\frac{\#\text{Ш}(A/K)\prod_v c_v}
      {I\,\#A(K)_{\rm tors}\,\#A^\vee(K)_{\rm tors}}
 \qquad\text{by [25, Proposition~8.1].}
$$

Here the finite locally trivial groups for dual varieties have equal orders by duality [51, III, 9.4–9.5]. The component pairings are perfect over the perfect residue fields [69, Theorem (7.2)], and finite groups have equally many invariants and coinvariants under Frobenius. The degree discriminant for the full groups is $\operatorname{Reg}(A/K)/(\log q)^r$ by the height calculation. Restriction to connected dual sections multiplies it by $I$, canceling the denominator above.

Put $H^i=H^i_{\mathrm{\acute et}}(\bar B,\mathcal{A})$ and let $c_i:(H^i)^\gamma\to(H^i)_\gamma$ be the natural map to coinvariants. By the cyclic calculation the differential is projection to $(H^i)^\gamma$, followed by $c_i$ and inclusion in the next degree. Thus the cohomology of $(W^*(\mathcal{A}),e)$ in degree $i$ is an extension of $\ker c_i$ by $\operatorname{coker} c_{i-1}$ (with zero cokernel term in degree zero). Its inverse Euler characteristic is

$$
\prod_i\left(\frac{\#\operatorname{coker} c_i}{\#\ker c_i}\right)^{(-1)^i}.
$$

<!-- page 67 -->

A finite group contributes one, since its invariants and coinvariants have equal orders. For a torsion group with finite invariants and coinvariants the ratio is multiplicative in exact sequences by the kernel–cokernel sequence for $1-\gamma$.

In degree zero Lang's theorem [45, Theorem 1] gives zero coinvariants on $T(k)$. Hence $H^0\to M$ induces an isomorphism on coinvariants and a surjection on invariants with kernel $T(k_0)$. Thus the ratio for $H^0$ is that for $M$ divided by $\#T(k_0)$. For $M$ the cokernel is $M/(M^\gamma+(1-\gamma)M)$ and the kernel is $M^\gamma\cap(1-\gamma)M$. These are also the cokernel and kernel of $1-\gamma$ on $M/M^\gamma$, the latter via $[x]\mapsto(1-\gamma)x$. Torsion cancels, leaving $R$ by the index on the free quotient.

In degree one, finiteness of $D^\gamma$ implies that $1-\gamma$ is surjective on every primary part of $D$, so $D_\gamma=0$. The connected unipotent group in the quotient is split up to perfection, so has $q^d$ fixed points and by Lang's theorem zero coinvariants. Thus degree one contributes $\#D^\gamma q^d$. By [68, Propositions 3.2.2, 3.2.4 and Theorem 3.4.1(6a)], $H^2$ is Pontryagin dual to the full Tate module of an abelian variety isogenous to the trace of $A^\vee$, hence to $T$ by applying the trace functor to a polarization. The Tate module has zero invariants and coinvariants of order $\#T(k_0)$, by applying $1-\gamma$ to the divisible group of geometric points. Hence degree two contributes $1/\#T(k_0)$. All higher groups vanish. Multiplying the three factors gives

$$
q^\chi\cdot\frac{R}{\#T(k_0)}\cdot q^d\#D^\gamma
             \cdot\frac{1}{\#T(k_0)}
       =\frac{q^{\chi+d}R\,\#D^\gamma}{\#T(k_0)^2}.
$$

∎

### 13.3. Deformations of torsors

For torsion deformations under a relative Jacobian compare Artin and Mazur [3, IV, Lemma 2.4, proof in §3, pp. 127–128]. To work directly with the Néron model of $A$ we rigidify a torsor at one good fiber. Choose a good closed point $v$ with $H^0(B,\operatorname{Lie}\mathcal{A}(-v))=0$. There are only finitely many nonzero global Lie sections over $k_0$, each with finitely many zeros. Vanishing persists after extension of constants. We impose a section at $v$ to eliminate infinitesimal automorphisms. Write $W_v=\operatorname{Res}_{\kappa(v)/k_0}\mathcal{A}_v$ and $a=\dim W_v$.

**Definition 13.8 (Framed torsors).** A *frame* of an $\mathcal{A}$-torsor $P$ is a section $s$ over $v$, with the same change of constants as $P$. For a local Artin $k_0$-algebra $S$ with residue field $k_0$, let $G_v(S)$ be the group of isomorphism classes of framed torsors on $B_S$ reducing to the trivial framed torsor. We do not choose an identification on reduction. Write $G(A)(S)$ for the corresponding group without a frame.

Put $\mathcal V=(\operatorname{Lie}\mathcal{A})(-v)$. Then $G_v$ is a smooth formal group of dimension $-\chi(B,\mathcal V)=a-\chi$. Indeed local framed trivializations lift over a small extension with kernel $I$ by smoothness, prescribing the section also over $v$. Changes of lifts are sections of $\mathcal V\otimes_{k_0} I$. With a fixed identification over $S$, the obstruction therefore lies in $H^2(B,\mathcal V)\otimes_{k_0} I=0$, and lifts form a torsor under $H^1(B,\mathcal V)\otimes_{k_0} I$. Every framed automorphism over $S$ is translation by the pullback of a section over $k_0$ vanishing at $v$. Indeed this holds inductively since $H^0(B,\mathcal V)=0$. Such translations lift, so forgetting the identification preserves the description of the lifts. Lift the universal tangent vector on $H^1(B,\mathcal V)$ successively over the infinitesimal neighborhoods of zero in this vector space. The resulting map from the formal disk represents $G_v$ by induction on small extensions, since it induces the identity on differences of lifts. This works also after extension of constants by coherent base change.

<!-- page 68 -->

**Lemma 13.9.** For $n=p^m$, $m\ge1$, the Krull dimensions satisfy $\dim G_v[n]=\dim\mathbf S[n]$. In particular the dimension is $d$ for large $m$.

*Proof.* At bad fibers $[n]$ can have positive-dimensional kernel. We retain a trivialization of the multiple. Over $k$ consider triples $(P,s,\tau)$ with $\tau$ a trivialization of the pushout $nP$ carrying $ns$ to zero. Such a $\tau$ gives a map $y:P\to\mathcal{A}$ with $y(z+x)=y(z)+nx$. Thus before adding $s$ the pairs $(P,\tau)$ are sections of $[\mathcal{A}/\mathcal{A}]$ over the curve, with action $y\mapsto y+nx$ by $x$. This quotient is of finite type and quasi-separated. Its geometric stabilizers are affine. Indeed, on a connected fiber the kernel of $n$ maps into a finite subgroup of the abelian quotient with affine kernel, and there are only finitely many components. Write $\mathcal X$ for the quotient over $\bar B$. As $\bar B$ is proper and flat over $k$, Hall and Rydh [31, Theorem 1.2(i),(ii)] give algebraic stacks locally of finite type on both sides of

$$
\operatorname{Hom}_{k}(\bar B,\mathcal X)\longrightarrow
 \operatorname{Hom}_{k}(\bar B,\bar B).
$$

Indeed both targets are quasi-separated of finite presentation with affine stabilizers. The stack of pairs is the fiber over $\operatorname{id}_{\bar B}$, hence itself algebraic and locally of finite type. Adding $s$ is finite faithfully flat, locally a base change of $[n]$ on the abelian variety $W_v$. The automorphisms of any triple are the $n$-torsion of the kernel of restriction on global sections to $v$. This kernel has zero tangent space by Lie vanishing. Thus the diagonal is unramified and the stack is Deligne–Mumford. The completion of an étale chart at a point over the trivial triple classifies deformations with a chosen identification on reduction. Changing the identification of $P$ by a framed translation $x$ changes that of $nP$ by $nx$. The translation lifts by constants. If $n(P,s)$ is trivial, we can adjust its trivialization by a constant to have the prescribed reduction. It is then unique by Lie vanishing. Hence forgetting the identification and $\tau$ identifies the completion with $G_v[n]_{k}$.

Over any algebraically closed extension $L/k$, forgetting $s$ and $\tau$ maps the group of isomorphism classes onto $\mathbf S[n](L)$, since a trivialized multiple admits a compatible frame by surjectivity of $[n]$ on $W_v$. Every element of the kernel comes from $k$. Indeed, for $P$ trivial we can change $\tau$ by $n$ times any global section using an automorphism of $P$. The scheme $Q=\operatorname{Res}_{B/k_0}\mathcal{A}$ of sections is locally of finite type and $(Q^0)_{\rm red}$ is isogenous to $T$ [68, Proposition 3.2.2]. Thus we can take $\tau$ over $k$ since every component has a $k$-point and the identity component has divisible $L$-points. Then $s$ lies in a finite fiber over $k$.

Consequently a triple descends up to isomorphism to an intermediate algebraically closed field exactly when its image does. The same holds for a lift to an étale chart, since the fiber over a descended object is étale over that field. For a point on a scheme locally of finite type the smallest such field is the relative algebraic closure of its residue field in the given extension. Taking the supremum of these transcendence degrees over all points and all algebraically closed extensions $L/k$ gives the dimension, unchanged by perfection. On an étale atlas of the stack the completed local rings at closed points all agree with that at zero by translation of triples. Thus its dimension is $\dim G_v[n]$, proving the equality. For large $m$, $[n]$ kills $\mathbf S^0$, so $\mathbf S[n]^0=\mathbf S^0$. It follows that $\dim G_v[n]=\dim\mathbf S^0=d$. ∎

#### 13.3.1. Curves in formal groups

Recall that $k_0=\mathbb{F}_q$ and $q=p^f$. Put $W=W(k_0)$, the Witt ring of $k_0$. We use the covariant convention of Artin and Mazur [3, I, §3 and II, Proposition 2.13].

**Definition 13.10 (*Rational typical curves*).** Let $G$ be a smooth commutative formal group over $k_0$ or the unframed functor $G(A)$ of Definition 13.8. A *curve* in $G$ is a compatible system of elements of $G(k_0[t]/(t^j))$ for $j\ge1$. On curves in $G$ take the product, over primes $\ell\ne p$, of one minus the average of the substitutions $t\mapsto\zeta t$ for $\zeta^\ell=1$. We sum over the roots after a finite étale extension and descend the sum on local sections, as explained below. The product stabilizes at each truncation and defines the *$p$-typical projector*. Write $C(G)$ for its image with $p$ inverted, a vector space over $W[1/p]$. On $C(G)$ write $V$ for substitution $t\mapsto t^p$ and $F=pV^{-1}$.

<!-- page 69 -->

The operators $V$ and $F$ are semilinear for inverse Witt Frobenius and Witt Frobenius respectively, so their $f$th powers are linear. For a finite-dimensional smooth formal group $G$, $C(G)$ is the rational Dieudonné module of its $p$-divisible quotient. The kernel is smooth and killed by a power of $p$ [78, 4.11–4.14, 4.23, 5.36 and VI, §1]. Consequently for large $m$, with $v_q(q)=1$,

$$
v_q\det(V^f\mid C(G))=\dim G-\dim G[p^m]. \tag{13.2}
$$

Indeed the $p$-divisible quotient has finite $p^m$-torsion. Thus for large $m$ the reduced kernel of $[p^m]$ has precisely the dimension of the smooth kernel of passage to that quotient. The integral module $L$ of the quotient is finite free over $W$ with tangent space $L/VL$. As $pL\subset VL$, the $f$ twists of $L/VL$ in $L/V^f L$ give $\operatorname{length}_W(L/V^f L)=f\dim_{k_0}(L/VL)$. Dividing by $f$ gives $v_q\det(V^f\mid C(G))$ on the left and the dimension of the $p$-divisible quotient on the right. This proves (13.2).

Forgetting the frame gives an exact sequence

$$
0\longrightarrow C(\widehat{Q^0_{\rm red}})
 \longrightarrow C(\widehat W_v)\longrightarrow C(G_v)
 \longrightarrow C(G(A))\longrightarrow0 . \tag{13.3}
$$

Here hats denote completion at zero and $Q$ is the scheme of global sections. Indeed, before taking curves we have

$$
0\longrightarrow\widehat Q(S)\longrightarrow\widehat W_v(S)
 \longrightarrow G_v(S)\longrightarrow G(A)(S)\longrightarrow0 .
$$

Frames lift by smoothness. On the trivial torsor they differ by points of $\widehat W_v$ after translating the reduction to zero. Those giving isomorphic framed torsors differ by a global section, which can likewise be taken to reduce to zero. Restriction on such sections is injective by Lie vanishing. Inverse limits over the truncations are exact by finiteness over $k_0$. Curves in $Q$ through zero factor through $Q^0_{\rm red}$ since $k_0[[t]]$ is reduced.

For the unframed functor no representability is needed. It is $H^1$ on $B$ of the sheaf of sections reducing to zero, since reduction splits by constants. This sheaf is filtered by coherent additive groups, so one can compute in the Zariski topology. The averages in Definition 13.10 descend on local sections and commute with coboundaries. One sums over the roots after a finite étale extension and descends this invariant sum. Division by $\ell$ is unique on these successive extensions of groups killed by $p$, irrespective of the degree of the splitting field. For $\ell\ge j$ an average vanishes modulo $t^j$ since its first nonzero term would have degree divisible by $\ell$. Hence the product stabilizes at each level. It respects (13.3), including the connecting map by applying it to local lifts. Thus the last module inherits the $W$-action from the preceding terms. The maps respect $V$ and Teichmüller scalars $t\mapsto ct$. These scalars generate $W$ over $\mathbb{Z}_p$ and all maps are $\mathbb{Z}_p$-linear by the bounded exponent at each truncation. The relation $FV=VF=p$ on the smooth terms makes $V$ invertible after inverting $p$, also on the last quotient.

The completions of the two abelian varieties in (13.3) contribute $b$ and $a$ to (13.2). Applying that formula and Lemma 13.9 to $G_v$ gives

$$
a-\chi-d=a-b+v_q\det(V^f\mid C(G(A))). \tag{13.4}
$$

Thus $v_q\det(V^f\mid C(G(A)))=b-\chi-d$, independently of $v$.

### 13.4. The Frobenius polynomial

Write $N(t)=\prod_\alpha(1-\alpha t)$ for the polynomial of Definition 13.5. By Lemma 13.12 below, the reciprocal roots $\alpha$ are algebraic numbers. Fix an embedding $\overline{\mathbb{Q}}\hookrightarrow\overline{\mathbb{Q}}_p$ and write $\lambda_\alpha=v_q(\alpha)$, with $v_q(q)=1$. We shall show that the valuation in (13.4) equals

$$
h=\sum_{\lambda_\alpha<1}(1-\lambda_\alpha),
$$

counting each reciprocal root with multiplicity. We compute $N(t)$ on the surface of Proposition 13.2, following Kahn [36, Theorem 1 and §§3, 5].

<!-- page 70 -->

Assuming finiteness of the Tate–Shafarevich groups over all finite extensions of constants, Ulmer computes the growth rate of their $p$-primary orders by the leading coefficient formula [76, §4, Proposition/Definition 4.1, Proposition 4.2 and Remark 4.3(3)]. Lai, Longhi, Suzuki, Tan and Trihan identify $d$ with their normalized Iwasawa $\mu$-invariant [44, Theorem 2.4.3]. Via Ulmer's calculation they obtain $d=b-\chi-h$ assuming finiteness at each finite layer of the constant $\mathbb{Z}_p$-extension [44, Corollary 2.5.1, (10), and Remark 2.5.5]. For the surface formula of Milne and Crew see [44, §3.4, (14)]. Lai and his coauthors prove the identity unconditionally for Jacobians and for everywhere semistable abelian varieties [44, Corollary 3.4.1 and Theorem 4.1.1]. Proposition 13.2 supplies all these finiteness hypotheses. To avoid using the leading coefficient formula we derive the identity directly from (13.4) and the next lemma. It matters that we computed $d$ on $A$ itself. We can now use a rational projector. On the connected unipotent group its denominator could act by zero [44, §1.1.3].

**Definition 13.11 (*Cohomology modulo divisors*).** Let $Y$ be a smooth projective surface over $k_0$ and put $\bar Y=Y_k$. For $l\ne p$ let $H_l(Y)$ be the quotient of $H^2_{\mathrm{\acute et}}(\bar Y,\mathbb{Q}_l)$ by the image of the cycle map $\operatorname{Pic}(\bar Y)\otimes_{\mathbb{Z}}\mathbb{Q}_l(-1)\to H^2_{\mathrm{\acute et}}(\bar Y,\mathbb{Q}_l)$. For $l=p$ let $H_p(Y)$ be the quotient of $H^2_{\mathrm{cris}}(Y/W)[1/p]$ by the subspace obtained by descending the span of the geometric divisor classes from $W(k)[1/p]$ to $W[1/p]$.

**Lemma 13.12.** The polynomial $N(t)=\prod_\alpha(1-\alpha t)$ of Definition 13.5 is independent of $\ell\ne p$, lies in $\mathbb{Z}[t]$ and satisfies $|\alpha|=q$ at every complex embedding. For $t=q^{-s}$ we have

$$
L(A,s)=\frac{\det(1-qt\Phi\mid M\otimes\mathbb{Q})\,N(t)}
                    {P_0(t)P_0(qt)} .
$$

For $\ell\ne p$, $N(z/q)=\det(1-z\Phi\mid V_\ell D)$. With the slopes $\lambda_\alpha$ defined above and with multiplicities,

$$
\det(1-z\Phi\mid V_pD)=
   \prod_{\lambda_\alpha=1}(1-z\alpha/q),\qquad
 \det(1-tF^f\mid C(G(A)))=
   \prod_{\lambda_\alpha<1}(1-t\alpha).
$$

*Proof.* For the generic inclusion $j$ on $\bar B$, Kummer gives

$$
0\longrightarrow M\otimes\mathbb{Q}_\ell\longrightarrow
 H^1(\bar B,j_* V_\ell A)\longrightarrow V_\ell D\longrightarrow0
 \qquad(\ell\ne p).
$$

Indeed $[\ell]$ is étale surjective on $\mathcal{A}^0$. The quotient $\mathcal{A}/\mathcal{A}^0$ is finite and supported at bad places. In degree one we retain the possible finite kernel coming from global sections of this quotient. At every level the difference between $\mathcal{A}^0[\ell^m]$ and $\mathcal{A}[\ell^m]$ is killed by a fixed integer. These discrepancies disappear after taking limits and tensoring with $\mathbb{Q}_\ell$. Indeed the section terms in Kummer are quotients by $\ell^m$ with reduction maps, the degree-one torsion terms have transition $[\ell]$, and the finite-level groups are finite, so inverse limits are exact. The trace points are divisible, and the Néron property gives $\mathcal{A}[\ell^m]=j_* A[\ell^m]$. Also $\mathbf S(k)/D$ has bounded exponent. Thus by a polarization $V_\ell A\simeq H^1_{\mathrm{\acute et}}(A_{\bar K},\mathbb{Q}_\ell)(1)$ and the curve trace formula gives the displayed $L$-function with $N(t)=\det(1-qt\Phi\mid V_\ell D)$. For $j_*V_\ell A$ the global sections are $V_\ell T$ by Lang–Néron. In degree two we may use compact supports on the locus of good reduction, since the omitted stalks have no positive cohomology. Poincaré duality and the polarization give $(V_\ell T)^\vee$ there. Untwisting multiplies Frobenius by $q$ and gives $P_0(t)$ and $P_0(qt)$ in the denominator [36, Lemma 2.2 and Corollary 5]. The stalks of $j_*$ include the inertia invariants at every bad place.

#### 13.4.1. A correspondence on the surface

Use the pointed curve $\Gamma$ with Jacobian $J$ and regular model $\pi:Y\to B$ of Proposition 13.2. We take cohomology modulo divisors as in Definition 13.11. For the inclusion $i:A\hookrightarrow J$ and a polarization $\psi$ of $J$, $i^\vee\psi i$ is a polarization and hence an isogeny. Thus $e=i(i^\vee\psi i)^{-1}i^\vee\psi$ is a rational projector onto $A$. Represent it by a rational divisor $Z$ on $\Gamma\times_K\Gamma$, pulling from the first factor and pushing to the second. For example, clear a denominator $n$ and pull the Poincaré line bundle on $J\times\Gamma$ back along $x\mapsto ne[x-0]$ in the first variable, then divide its class by $n$. Rigidification on the axes shows that the kernel on correspondences consists of classes from the two factors. See Weil, Chapter VI, Theorem 22, as cited in [36, proof of Proposition 3.1(a)].

<!-- page 71 -->

The closure $\bar Z$ in $Y\times_{k_0} Y$ acts as a projector on $H_l(Y)$ [36, §3.1 and Propositions 3.1–3.2]. Indeed the adjacent base diagonals in $B^3$ meet transversely over the smooth open, so the refined intersection defining composition restricts to composition on the generic curve. There $Z^2-Z$ comes from the two factors. Apply localization in $Y\times_B Y$ before pushing to $Y\times_{k_0} Y$. The difference from the closures of the factor classes is then supported over closed fibers. All these terms are supported over curves on one side. For support on the output side the image lies in divisors by passage to the normalization of the curve. For the input side use the transpose and duality on the orthogonal complement of divisors. Thus $\bar Z_*^2-\bar Z_*$ vanishes on $H_l(Y)$.

To compare traces, choose divisors $D_i$ representing a rational basis of the geometric Néron–Severi group over a finite extension of $k_0$ and write $G=(D_i\cdot D_j)$. Average the conjugates of $\sum_{ij}(G^{-1})_{ij}D_i\times D_j$. This correspondence over $k_0$ projects onto the full geometric divisor span. The degree-two projector is a rational polynomial in Frobenius pullback by Katz and Messing [41, Theorems 1 and 2(1)]. Indeed the characteristic polynomials in distinct degrees are coprime by weights, so we prescribe residues one in degree two and zero elsewhere, retaining multiplicities. Subtract the divisor projector to obtain $P$. If $u$ denotes the transposed graph of $q$-power Frobenius, intersect $P\bar ZP u^j$ with the diagonal for $j\ge0$.

Here $\bar Z$ need not be smooth. The rational cycle maps in both theories respect proper pushforward, products and degree. For crystalline classes see Gros [27, II, §§4.1–4.2, especially 4.2.3, 4.2.12, 4.2.33 and 4.2.39], moving cycles over algebraically closed constants for proper intersection. Thus composition computes the composite action by the projection formula. By Künneth and duality, pairing with the diagonal contracts each matrix with the identity and gives the alternating trace. Only degree two survives with positive sign. There $P\bar ZP$ acts as a projector commuting with $u$, so the result is the trace of $u^j$ on its image. Taking $j=0$ gives the common dimension and $j>0$ gives all power sums in both theories. Newton's identities therefore give the same rational coefficients for $\det(1-tu)$ on this image in both theories. The reciprocal roots are algebraic integers of weight two since they occur in $H^2(Y)$. Hence the common polynomial lies in $\mathbb{Z}[t]$.

We verify that the same projector acts on both groups needed here. Work first over $k$. Leray for $\mathbb{G}_m$ gives the relative Picard calculation of [29, (4.39)–(4.40)], [36, Lemma 2.4(b), (2.5)]. Here $R^2\pi_*\mathbb{G}_m=0$ by Artin's theorem [29, Théorème (3.1), Corollaire (3.2) and equation (4.1)]. The section splits pullback from the base, so the differential into its $H^3$ vanishes. Over strict local traits, generic line bundles extend by taking closures of divisors in the regular model. The kernel consists of vertical classes supported at finitely many points, with zero higher cohomology. The section splits degree integrally, so the direct image of the generic Picard sheaf is $\mathcal J\oplus\mathbb{Z}$, where $\mathcal J$ is the Néron model of $J$. Since $H^1(\bar B,\mathbb{Z})$ injects into $H^1(K',\mathbb{Z})=0$, we get $\operatorname{Br}(\bar Y)\simeq H^1(\bar B,\mathcal J)$.

In the second isomorphism below $F$ is the crystalline Frobenius on $H_p(Y)$ extended semilinearly to $W(k)[1/p]$. Over these algebraically closed constants the Kummer sequences give

$$
H_\ell(Y)(1)\simeq V_\ell\operatorname{Br}(\bar Y),\qquad
 (H_p(Y)\otimes_{W[1/p]}W(k)[1/p])^{F=p}\simeq V_p\operatorname{Br}(\bar Y).
$$

At $p$ use flat Kummer and logarithmic de Rham–Witt cohomology [33, II, (5.5.3), (5.8.5)], as in [36, Proposition 5.3, steps 1–2]. Both identifications respect pullback. Indeed the Kummer classes of very ample bundles come from hyperplanes, and differences of such classes span the divisor subspace. The intersection matrix gives independence for a divisor basis. The divisor projector splits this subspace off before taking $F=p$. In the geometric basis $F$ acts by $p$ times Witt Frobenius on coefficients.

<!-- page 72 -->

For formal torsors take a local Artin $k_0$-algebra $S$ with residue field $k_0$ and maximal ideal $\mathfrak m$. Leray gives

$$
G(J)(S)=H^2(Y,1+\mathfrak m\mathcal{O}_{Y_S}).
$$

Indeed the higher direct images above degree one vanish by the filtration by additive sheaves and relative dimension one. The first direct image is the sheaf of relative line bundles reducing to zero. The section gives a component of multiplicity one at every place and hence cohomological flatness in degree zero [64, (8.1.4), (8.2.1)(ii)–(iv)]. The section identifies relative Picard classes with line bundles modulo pullbacks. Hence $\operatorname{Pic}^0_{Y/B}=\mathcal J^0$ by Raynaud's theorem [9, 9.5/4(b) and Remark 5]. On affine opens of the base the infinitesimal Picard group vanishes, giving the claimed identification on the Zariski site. It respects the averages on first direct images, since after adjoining the roots of unity this holds termwise and relative Picard sections satisfy descent. Taking typical curves yields

$$
C(G(J))=H^2(Y,W\mathcal{O}_Y)[1/p]=H_p(Y)_{<1}
$$

by Artin and Mazur [3, II, Proposition 2.13 and Corollary 4.3] and Illusie [33, II, (3.5.3)]. Here the subscript $<1$ denotes the sum of the isoclinic components of slope less than one. Indeed the curves of the principal units give the big Witt vectors and their typical factor gives $W\mathcal{O}_Y$. At every truncation higher cohomology on affines vanishes and cohomology on $Y$ is finite, so the limit computes Witt cohomology. Since divisor classes have slope one, passing to cohomology modulo divisors leaves the part of slope less than one unchanged.

#### 13.4.2. The action of the correspondence on torsors

Having computed $d$ on $A$, we can work up to isogeny. To pass from $J$ to $A$ on Brauer groups and on formal torsors after taking the respective rational modules, we need equivariance for endomorphisms of $J$. Kahn points out this difficulty in the discussion of (8.6) after Théorème 8.6 of [37, p. 120]. See also [44, Remark A.4(4)]. We verify the compatibility needed from [36, Proposition 3.1(b), (5.4)] and its analogue for formal torsors.

Work one integral component of $Z$ at a time, writing $z$ for its action on $J$. A component over a point of the second curve acts by degree on line bundles and into divisors on cohomology, hence by zero on the groups in question. Otherwise the component, still denoted by $Z$, is finite flat over the second curve. Split its generic fiber by a finite extension of the function field $K(\Gamma)=k_0(Y)$ of that factor. Resolving the normalization of $Y$ in this extension and the resulting rational maps gives a smooth projective surface $X$, a generically finite $g:X\to Y$ and maps $a_i:X\to Y$ over $B$. Let $\eta$ be the generic point of $B$ and let $m_i$ be the length of the $i$th split point. On the generic fibers we have a diagram for each $i$,

![Diagram on page 72](../figures/THE_TATE_CONJECTURE_FOR_DIVISORS_IN_POSITIVE_CHARACTERISTIC/diagram-4.png)

The second projection is the same for all $i$. Pulling the correspondence back along $g$ therefore gives, on the quotients by divisors,

$$
g^* \bar Z_*=\sum_i m_i a_i^* . \tag{13.5}
$$

Indeed the cycles agree over the generic point of $X$. Terms over curves in $X$ act into divisors, by pushing forward from degree zero of their normalizations. Terms over points give zero.

On generic fibers $g$ is finite flat between regular curves. The source need not be smooth over $K$. We use the full Picard group there. On line bundles $Z_*$ is pullback followed by norm. On degree-zero classes of the pointed curve this gives $z$. Indeed, on geometric points norm pushes divisors forward with residue degrees, as is seen by taking the valuation of the determinant of multiplication. Agreement on those points gives equality of morphisms on the smooth Jacobian. Thus the following identity, written additively, also computes the action on infinitesimal points over $S$.

$$
g_\eta^* Z_*L=\sum_i m_i a_{i,\eta}^* L ,
$$

<!-- page 73 -->

where $\eta$ denotes restriction to the generic fiber. The split points extend to sections of the pulled-back cover by properness. On its finite algebra, norm is the product of evaluations at these sections with exponents $m_i$. This is an identity of polynomials on a vector bundle, so can be checked at the generic point, where it follows by a composition series. It applies to transition functions, since line bundles on a finite cover trivialize locally over its base by freeness over semilocal rings.

For Brauer classes restrict to the generic curve over $K'$ and take the Leray edge to Galois cohomology of its Picard group. This is the Artin–Grothendieck map above followed by the injection $H^1(\bar B,\mathcal J)\to H^1(K',J)$ from the Néron property [29, (4.44)]. The section splits degree and $H^1(K',\mathbb{Z})=0$. The edge map applies also to the pullbacks to $X$, since the classes from $Y$ vanish on the generic curve over a separable closure by [29, Corollaire (3.2) and equation (4.1)]. Write $b_Y$ for the composite from cohomology via Kummer and this edge on rational Tate modules, using the twist or $F=p$ as appropriate. Write $b_X$ on the pullbacks. By naturality for pullback, (13.5) and the norm identity,

$$
\begin{aligned}
 g_\eta^* b_Y(\bar Z_* x)
   &= b_X(g^*\bar Z_*x)=\sum_i m_i b_X(a_i^*x)\\
   &= \sum_i m_i a_{i,\eta}^* b_Y(x)=g_\eta^* z_* b_Y(x).
 \end{aligned}
$$

The target uses the full Picard group over the separable closure. On rational Tate modules we may cancel $g_\eta^*$ since composition with norm multiplies by the degree, including its inseparable part. Thus $b_Y$ intertwines $\bar Z_*$ and $z_*$. Since $b_Y$ is injective, this determines the action on the rational Tate modules.

For principal units the Leray calculation of $H^2$ as $H^1$ of the first direct image also applies to $X\to B$, by the same coherent filtration. Clear denominators and compare $g^*\circ z$ and $\sum_i m_i a_i^*$ on the first direct images on the Zariski site. The generic maps agree by the norm identity, since line bundles with their reductions spread out. Agreement generically suffices on $H^1$ since the subsheaf of sections vanishing generically is flasque. Each such section has finite closed support and extends by zero. Thus the line bundle identity gives compatibility on formal curves after $g^*$. Pullback is injective on rational crystalline cohomology by the degree formula.

Thus $\bar Z_*$ acts as $e$ on both the Tate modules and the rational typical curves for $J$. Both constructions are additive in abelian varieties by the Néron property, so taking images gives the corresponding spaces for $A$. Hence $N$ is the polynomial on the crystalline image and the slopes below one are as claimed. Put $U=F^f$ on the original crystalline image. After extension to $W(k)[1/p]$, the vectors with $F=p$ span exactly the slope-one part by Dieudonné–Manin. On the vectors with $F=p$, $U\otimes\gamma$ acts by $q$, so $1\otimes\Phi=(U/q)\otimes1$, giving the remaining formula. ∎

### 13.5. Proof of the Birch and Swinnerton-Dyer formula

*Proof of Theorem 1.2.* We return to (13.1). In the notation of Lemma 13.12, $h=\sum_{\lambda_\alpha<1}(1-\lambda_\alpha)$. The generators of $M$ lift to points defined over a finite extension of constants. Thus $\Phi$ has finite order on $M$, and the reciprocal roots of $\det(1-qt\Phi\mid M\otimes\mathbb{Q})$ are $q$ times roots of unity, all of slope one. Since $V^f=q(F^f)^{-1}$, Lemma 13.12 and (13.4) give $\chi+d=b-h$. In particular $h$ is integral, as also proved in [44, Proposition A.3]. For each prime $l$, $1-\gamma$ is invertible on $V_lD$ by finiteness of $D^\gamma$. Its determinant has $l$-valuation $v_l(\#D^\gamma)$ by the exact sequence of the Tate lattice, its rationalization and the divisible $l$-primary group. Inverting $\gamma$ leaves this valuation unchanged. For $\ell\ne p$ we have $N(1/q)=\det(1-\Phi\mid V_\ell D)$. Thus $N(1/q)$ is nonzero and has the same valuations as $\#D^\gamma$ away from $p$. At $p$, $\det(1-\Phi\mid V_pD)$ accounts for the factors of slope one. Each remaining factor $1-\alpha/q$ has $v_q$-valuation $\lambda_\alpha-1$ for $\lambda_\alpha<1$ and zero for $\lambda_\alpha>1$. Hence

$$
v_q(N(1/q))=v_q(\#D^\gamma)-h .
$$

<!-- page 74 -->

Purity and $N(1/q)\ne0$ imply positivity by conjugate pairing. Hence $N(1/q)=q^{-h}\#D^\gamma$, proving (13.1).

The fixed rank of $M$ is $r$ by Lang's theorem. Also $P_0(1)=\#T(k_0)$ and $P_0(1/q)=q^{-b}\#T(k_0)$ by duality. Thus the order is $r$ and

$$
\lim_{s\to1}\frac{L(A,s)}{(1-q^{1-s})^r}
   =\frac{q^b R N(1/q)}{\#T(k_0)^2}
   =\frac{q^{\chi+d} R\,\#D^\gamma}{\#T(k_0)^2}.
$$

By Lemma 13.7 and $1-q^{1-s}\sim(s-1)\log q$ this is precisely (1.1). ∎

## 14. Proof of the main theorem and the case of one-cycles

We now return to the generality of the Main Theorem. The ground field $K$ may be any finitely generated field of characteristic $p$.

**Corollary 14.1.** For every smooth proper variety $Y$ over a finitely generated field $K$ of characteristic $p>0$ and every prime $\ell\ne p$,

$$
\operatorname{Pic}(Y)\otimes\mathbb{Q}_\ell\longrightarrow
 H^2_{\mathrm{\acute et}}(Y_{\bar K},\mathbb{Q}_\ell(1))^{\operatorname{Gal}(\bar K/K)}
$$

is surjective. For projective $Y$ of pure dimension $e\ge2$ the same holds for one-cycles in degree $2e-2$ with twist $e-1$.

Over finite fields the divisor assertion holds integrally over $\mathbb{Z}_\ell$. For projective geometrically connected $Y$ over such a field, Frobenius on $H^2(1)$ over $\mathbb{Q}_\ell$ is semisimple at roots of unity. For a smooth projective geometrically connected surface $Y$ over a finite field, $\operatorname{Br}(Y)$ is finite and the Artin–Tate formula [74, §4, Conjecture (C)] holds.

*Proof.* We first recall Morrow's proof [55, §4, Theorem 4.3] of de Jong's reduction from smooth projective varieties over finite fields to surfaces. After a finite extension we work on one geometric component at a time, descending by the norm below. The assertion is immediate in dimension zero and follows from the degree map for curves. We treat threefolds first, since on restriction to a smooth ample surface weak Lefschetz gives only injectivity on $H^2$.

Here is the choice of section in [55, Lemma 4.2]. After a preliminary finite extension take a sufficiently general Lefschetz pencil in a high Veronese embedding [19, (5.7)]. Generality matters in characteristic two since the sections have even dimension. Write $Q$ for the new field size and $r_0$ for the multiplicity of $1-QT$ in the threefold's Frobenius polynomial on untwisted $H^2$, measured after this extension. If for every $j\ge1$ every smooth member over $\mathbb{F}_{Q^j}$ had multiplicity greater than $r_0$ at $1-Q^jT$, Deligne's least common multiple theorem [20, (4.5.1)] would give multiplicity greater than $r_0$ on the threefold. Choose a member with multiplicity at most $r_0$. On extending the field to $\mathbb{F}_{Q^j}$ the multiplicity on the threefold can only increase. Weak Lefschetz therefore gives equality throughout and identifies the generalized eigenspaces.

Katz and Messing [41, Theorem 1] give the same multiplicities in crystalline cohomology. By crystalline weak Lefschetz the restriction thus identifies these spaces there too. By Theorem 1.1, the pole assertion and [55, Proposition 4.1], divisors defined over the field of the member span its generalized eigenspace. For each such divisor the crystalline preimage on the threefold satisfies $F=p$, since restriction is injective and commutes with absolute Frobenius $F$. Apply the lifting criterion [55, Corollary 1.5] to each rational divisor separately. The lifts thus span the crystalline generalized eigenspace on the threefold. Comparing the divisor rank with the common multiplicity as above gives the $\ell$-adic assertion.

<!-- page 75 -->

In dimension at least four, take a smooth hyperplane section after a finite extension. Restriction on $H^2$ is now an isomorphism in both cohomology theories. By [55, Corollary 1.5] the crystalline class of each divisor on the section therefore lifts to the class of a rational divisor. The same comparison of ranks gives the result by induction on dimension, as Kahn observes in [38, Théorème 8, p. 90].

Now let $K$ be any finitely generated field of characteristic $p$. Ambrosi [2, Corollary 1.2.3] assumes the rational divisor conjecture for smooth projective surfaces over all finite fields of characteristic $p$. Theorem 1.1 gives this for each $\ell\ne p$, also after every finite extension of the ground field. The equivariant splitting used in [2, §2.3.4] on the smooth projective compactification over finite constants follows from the index argument below, which uses only the finite-field result just proved.

In the formulation of [2, §1.1], geometric divisor classes span the union of the spaces fixed by open subgroups of $\operatorname{Gal}(\bar K/K)$. For a class fixed by the whole group, choose divisors representing it over a common finite extension $L/K$. Push them down to $Y$ and divide by $[L:K]$. After base change to $\bar K$ the pushforward sums the conjugates with inseparable multiplicities, so this recovers the given class. This proves the rational assertion over $K$ and justifies the descent used above. For projective $Y$ of pure dimension $e\ge2$, intersecting with the $(e-2)$nd power of an ample class over $K$ gives the assertion for one-cycles by hard Lefschetz [20, Theorem 4.1.1].

For the integral assertion over a finite field $K$, we recall the Kummer argument (see [14, §2, p. 5]). Treat one component per orbit over its field of definition, then take its conjugates. Kummer gives torsion-free cokernel for $\operatorname{NS}(Y_{\bar K})\otimes\mathbb{Z}_\ell\to H^2(Y_{\bar K},\mathbb{Z}_\ell(1))$. Thus all integral invariants lie in this submodule. Flatness of $\mathbb{Z}_\ell$ commutes with taking the kernel of Frobenius minus one. An invariant divisor class lifts to an invariant line bundle by Lang's theorem [45, Theorem 2] on the reduced Picard variety, then descends since $\operatorname{Br}(K)=0$. Thus the Chern classes of line bundles on $Y$ span the integral invariants over $\mathbb{Z}_\ell$. This proves the Main Theorem.

In the projective case of dimension at least two, cut geometrically by high multiples of an ample class down to a smooth surface. Weak Lefschetz injects $H^2$ and the rational divisor subspace contains the ample class. Hence the index theorem makes the intersection form with the $(e-2)$nd power of this class nondegenerate on rational divisor classes, and then over $\mathbb{Q}_\ell$. Frobenius acts through a finite group there. A root of unity on the orthogonal complement would give a fixed vector over a finite extension, contradicting surjectivity. Hence every generalized eigenspace for a root of unity lies in the divisor subspace, where Frobenius has finite order and is therefore semisimple. For curves use the trace map, and for points $H^2=0$.

Finally let $Y$ be a smooth projective geometrically connected surface over $K=\mathbb{F}_q$. Let $\Phi$ denote geometric Frobenius. Write $N_Y$ for the image of $\operatorname{Pic}(Y)$ in the geometric Néron–Severi group. By Section 12.4 the multiplicity of $q$ as a reciprocal root in degree two is $\rho=\operatorname{rk} N_Y$. This is Milne's condition (T) [50, p. 517], equivalent by his Theorem 4.1(a),(b) to finiteness of one primary part of $\operatorname{Br}(Y)$. His Theorem 6.1 with the Addendum gives finiteness of $\operatorname{Br}(Y)$ and the Artin–Tate formula. The printed theorems assume odd characteristic. As Milne explains in his comments on Theorem 2.1, replacing Bloch's results in flat duality by Illusie's logarithmic de Rham–Witt theory [33, I, 3.27 and 5.7.2, II, §5] allows characteristic two.

<!-- page 76 -->

Choose $D_1,\ldots,D_\rho$ in $N_Y$ lifting a basis modulo torsion. They generate a subgroup of index $\#(N_Y)_{\rm tors}$. By the index theorem the determinant has sign $(-1)^{\rho-1}$, so we obtain

$$
\lim_{s\to1}\frac{\det(1-q^{-s}\Phi\mid H^2_{\mathrm{\acute et}}(Y_{\bar K},\mathbb{Q}_\ell))}
                         {(1-q^{1-s})^\rho}
 =\frac{\#\operatorname{Br}(Y)\,|\det(D_i\cdot D_j)|}
 {q^{\chi(\mathcal{O}_Y)-1+\dim\operatorname{Pic}^0_{Y/K}}\,(\#(N_Y)_{\rm tors})^2}.
$$

For the exponent see also [54, Remark 6.5]. ∎

## References

**[1]** D. Abramovich and F. Oort, [*Stable maps and Hurwitz schemes in mixed characteristic*](https://arxiv.org/abs/math/9808074v1), in *Advances in Algebraic Geometry Motivated by Physics*, Contemp. Math. **276**, Amer. Math. Soc., Providence, RI, 2001, 89–100.

**[2]** E. Ambrosi, *A note on the behaviour of the Tate conjecture under finitely generated field extensions*, Pure Appl. Math. Q. **14** (2018), no. 3–4, 515–527. Numbering follows [arXiv:1810.06480v3](https://arxiv.org/abs/1810.06480v3).

**[3]** M. Artin and B. Mazur, *Formal groups arising from algebraic varieties*, Ann. Sci. Éc. Norm. Supér. (4) **10** (1977), 87–131. [doi:10.24033/asens.1322](https://doi.org/10.24033/asens.1322).

**[4]** M. Artin, A. Grothendieck and J.-L. Verdier (dirs.), with N. Bourbaki, P. Deligne and B. Saint-Donat, *Théorie des topos et cohomologie étale des schémas* (SGA 4), Lecture Notes in Mathematics **269**, **270**, **305**, Springer, Berlin, 1972–1973.

**[5]** W. Bauer, *On the conjecture of Birch and Swinnerton-Dyer for abelian varieties over function fields in characteristic $p>0$*, Invent. Math. **108** (1992), 263–287. [doi:10.1007/BF02100606](https://doi.org/10.1007/BF02100606).

**[6]** B. J. Birch and H. P. F. Swinnerton-Dyer, *Notes on elliptic curves. II*, J. Reine Angew. Math. **218** (1965), 79–108. [doi:10.1515/crll.1965.218.79](https://doi.org/10.1515/crll.1965.218.79).

**[7]** C. Birkar, *Existence of flips and minimal models for 3-folds in char $p$*, Ann. Sci. Éc. Norm. Supér. (4) **49** (2016), 169–212. [doi:10.24033/asens.2279](https://doi.org/10.24033/asens.2279).

**[8]** N. Borne and A. Vistoli, [*Parabolic sheaves on logarithmic schemes*](https://doi.org/10.1016/j.aim.2012.06.015), Adv. Math. **231** (2012), 1327–1363. Numbering follows [arXiv:1001.0466v2](https://arxiv.org/abs/1001.0466v2).

**[9]** S. Bosch, W. Lütkebohmert and M. Raynaud, *Néron models*, Ergebnisse der Mathematik und ihrer Grenzgebiete (3) **21**, Springer, Berlin, 1990.

**[10]** D. Bryant and P. F. Tupper, [*Diversities and the geometry of hypergraphs*](https://dmtcs.episciences.org/articles/2080/download), Discrete Math. Theor. Comput. Sci. **16** (2014), no. 2, 1–20.

**[11]** F. Charles, *Birational boundedness for holomorphic symplectic varieties, Zarhin's trick for K3 surfaces, and the Tate conjecture*, Ann. of Math. (2) **184** (2016), 487–526. [doi:10.4007/annals.2016.184.2.4](https://doi.org/10.4007/annals.2016.184.2.4).

**[12]** M. Christandl, K. Hoeberechts, H. Nieuwboer, P. Vrana and J. Zuiddam, *Asymptotic tensor rank is characterized by polynomials*, in *Proceedings of the 57th Annual ACM Symposium on Theory of Computing* (STOC '25), ACM, New York, 2025, 750–755. [doi:10.1145/3717823.3718122](https://doi.org/10.1145/3717823.3718122). Full version and numbering, [arXiv:2411.15789v2](https://arxiv.org/abs/2411.15789v2).

**[13]** J.-L. Colliot-Thélène and A. N. Skorobogatov, *The Brauer–Grothendieck Group*, Ergebnisse der Mathematik und ihrer Grenzgebiete, 3. Folge, vol. 71, Springer, Cham, 2021. [doi:10.1007/978-3-030-74248-5](https://doi.org/10.1007/978-3-030-74248-5). Numbering follows the authors' text of 31 October 2019, [*The Brauer–Grothendieck group*](https://www.imo.universite-paris-saclay.fr/ jean-louis.colliot-thelene/BGgroup_book.pdf). For injectivity (Theorem 3.5.4) and residues (Corollary 3.7.3, (3.13)) see respectively Theorem 3.5.5 and Theorem 3.7.3, (3.20), in print.

**[14]** J.-L. Colliot-Thélène and T. Szamuely, *Autour de la conjecture de Tate à coefficients $\mathbb{Z}_\ell$ pour les variétés sur les corps finis*, 2009. [arXiv:0902.1666v3](https://arxiv.org/abs/0902.1666v3).

**[15]** B. Conrad, [*Chow's $K/k$-image and $K/k$-trace, and the Lang–Néron theorem*](https://math.stanford.edu/ conrad/papers/Kktrace.pdf), Enseign. Math. (2) **52** (2006), 37–108.

**[16]** V. Cossart and O. Piltant, *Resolution of singularities of threefolds in positive characteristic I. Reduction to local uniformization on Artin–Schreier and purely inseparable coverings*, J. Algebra **320** (2008), 1051–1082. [doi:10.1016/j.jalgebra.2008.03.032](https://doi.org/10.1016/j.jalgebra.2008.03.032).

**[17]** V. Cossart and O. Piltant, *Resolution of singularities of threefolds in positive characteristic II*, J. Algebra **321** (2009), 1836–1976. [doi:10.1016/j.jalgebra.2008.11.030](https://doi.org/10.1016/j.jalgebra.2008.11.030).

**[18]** A. J. de Jong, [*Smoothness, semi-stability and alterations*](https://doi.org/10.1007/BF02698644), Publ. Math. IHÉS **83** (1996), 51–93.

**[19]** P. Deligne, *La conjecture de Weil. I*, Publ. Math. IHÉS **43** (1974), 273–307.

**[20]** P. Deligne, *La conjecture de Weil. II*, Publ. Math. IHÉS **52** (1980), 137–252.

**[21]** A. Fazeli, A. Vardy and E. Yaakobi, *PIR with low storage overhead: Coding instead of replication*, [arXiv:1505.06241v1](https://arxiv.org/abs/1505.06241v1) (2015).

**[22]** K. Fujiwara, *A proof of the absolute purity conjecture (after Gabber)*, in *Algebraic Geometry 2000, Azumino*, Adv. Stud. Pure Math. **36**, Math. Soc. Japan, 2002, 153–183. [doi:10.2969/aspm/03610153](https://doi.org/10.2969/aspm/03610153).

<!-- page 77 -->

**[23]** O. Gabber, *On space filling curves and Albanese varieties*, Geom. Funct. Anal. **11** (2001), no. 6, 1192–1200. [doi:10.1007/s00039-001-8228-2](https://doi.org/10.1007/s00039-001-8228-2).

**[24]** T. H. Geisser, *Tate's conjecture and the Tate–Shafarevich group over global function fields*, J. Inst. Math. Jussieu **20** (2021), no. 3, 1001–1022. [doi:10.1017/S147474801900046X](https://doi.org/10.1017/S147474801900046X). Numbering follows [arXiv:1801.02406v2](https://arxiv.org/abs/1801.02406v2).

**[25]** T. H. Geisser and T. Suzuki, *A Weil-étale version of the Birch and Swinnerton-Dyer formula over function fields*, J. Number Theory **208** (2020), 367–389, [arXiv:1812.03619v2](https://arxiv.org/abs/1812.03619v2). [doi:10.1016/j.jnt.2019.08.013](https://doi.org/10.1016/j.jnt.2019.08.013).

**[26]** J. Giraud, *Cohomologie non abélienne*, Grundlehren der mathematischen Wissenschaften **179**, Springer, 1971.

**[27]** M. Gros, *Classes de Chern et classes de cycles en cohomologie de Hodge-Witt logarithmique*, Mém. Soc. Math. France (N.S.) [**21** (1985)](https://www.numdam.org/item/MSMF_1985_2_21__1_0/).

**[28]** A. Grothendieck (dir.), with two additional exposés by Michèle Raynaud, *Revêtements étales et groupe fondamental* (SGA 1), Lecture Notes in Mathematics **224**, Springer, 1971. Numbering follows [arXiv:math/0206203v2](https://arxiv.org/abs/math/0206203v2).

**[29]** A. Grothendieck, *Le groupe de Brauer. III. Exemples et compléments*, in *Dix exposés sur la cohomologie des schémas*, North-Holland, Amsterdam, and Masson, Paris, 1968, 88–188.

**[30]** A. Grothendieck, avec la collaboration de J. Dieudonné, *Éléments de géométrie algébrique III. Étude cohomologique des faisceaux cohérents, seconde partie*, Publ. Math. IHÉS [**17** (1963), 5–91](https://www.numdam.org/item/PMIHES_1963__17__5_0/).

**[31]** J. Hall and D. Rydh, *Coherent Tannaka duality and algebraicity of Hom-stacks*, Algebra Number Theory **13** (2019), 1633–1675. [doi:10.2140/ant.2019.13.1633](https://doi.org/10.2140/ant.2019.13.1633).

**[32]** R. Hartshorne, *Algebraic Geometry*, Graduate Texts in Mathematics **52**, Springer, 1977.

**[33]** L. Illusie, *Complexe de de Rham–Witt et cohomologie cristalline*, Ann. Sci. Éc. Norm. Supér. (4) **12** (1979), 501–661. [doi:10.24033/asens.1374](https://doi.org/10.24033/asens.1374).

**[34]** L. Illusie, *Exposé I : Autour du théorème de monodromie locale*, in *Périodes $p$-adiques*, Astérisque **223** (1994), 9–57.

**[35]** K. Ito, T. Ito and T. Koshikawa, *[CM liftings of K3 surfaces over finite fields and their applications to the Tate conjecture](https://doi.org/10.1017/fms.2021.24)*, Forum Math. Sigma **9** (2021), e29.

**[36]** B. Kahn, *A motivic formula for the $L$-function of an abelian variety over a function field*, [arXiv:1401.6847v3](https://arxiv.org/abs/1401.6847v3) (2016).

**[37]** B. Kahn, *Motifs et adjoints*, Rend. Sem. Mat. Univ. Padova **139** (2018), 77–128. [doi:10.4171/RSMUP/139-2](https://doi.org/10.4171/RSMUP/139-2).

**[38]** B. Kahn, *Sur la conjecture de Tate pour les diviseurs*, Essential Number Theory **2** (2023), 83–92. [doi:10.2140/ent.2023.2.83](https://doi.org/10.2140/ent.2023.2.83).

**[39]** K. Kato and F. Trihan, *On the conjectures of Birch and Swinnerton-Dyer in characteristic $p>0$*, Invent. Math. **153** (2003), 537–592. [doi:10.1007/s00222-003-0299-2](https://doi.org/10.1007/s00222-003-0299-2).

**[40]** T. Katsura, *Lefschetz pencils on a certain hypersurface in positive characteristic*, [arXiv:1211.0138v3](https://arxiv.org/abs/1211.0138v3) (2015).

**[41]** N. M. Katz and W. Messing, *Some consequences of the Riemann hypothesis for varieties over finite fields*, Invent. Math. **23** (1974), 73–77.

**[42]** W. Kim and K. Madapusi Pera, *2-adic integral canonical models*, Forum Math. Sigma **4** (2016), e28, with Appendix A by the second author. K. Madapusi Pera, *Erratum to Appendix to ‘2-adic integral canonical models’*, ibid. **8** (2020), e14.

**[43]** S. L. Kleiman, *The Picard scheme*, in *Fundamental Algebraic Geometry*, Math. Surveys Monogr. **123**, Amer. Math. Soc., Providence, RI, 2005, 235–321. Numbering follows [arXiv:math/0504020v1](https://arxiv.org/abs/math/0504020v1).

**[44]** K.-F. Lai, I. Longhi, T. Suzuki, K.-S. Tan and F. Trihan, *On the $\mu$-invariants of abelian varieties over function fields of positive characteristic*, Algebra Number Theory **15** (2021), 863–907, [arXiv:1909.00511v4](https://arxiv.org/abs/1909.00511v4).

**[45]** S. Lang, *Algebraic groups over finite fields*, Amer. J. Math. **78** (1956), no. 3, 555–563.

**[46]** A. Langer, *On the $S$-fundamental group scheme*, Ann. Inst. Fourier (Grenoble) **61** (2011), 2077–2119, [doi:10.5802/aif.2667](https://doi.org/10.5802/aif.2667).

**[47]** M. Lieblich, [*Twisted sheaves and the period-index problem*](https://doi.org/10.1112/S0010437X07003144), Compos. Math. **144** (2008), 1–31. Numbering follows [arXiv:math/0511244v4](https://arxiv.org/abs/math/0511244v4).

**[48]** M. Lieblich, D. Maulik and A. Snowden, *Finiteness of K3 surfaces and the Tate conjecture*, Ann. Sci. Éc. Norm. Supér. (4) **47** (2014), 285–308. [doi:10.24033/asens.2215](https://doi.org/10.24033/asens.2215).

**[49]** K. Madapusi Pera, *The Tate conjecture for K3 surfaces in odd characteristic*, Invent. Math. **201** (2015), 625–668.

**[50]** J. S. Milne, *On a conjecture of Artin and Tate*, Ann. of Math. (2) **102** (1975), 517–533, with [Addendum](https://www.jmilne.org/math/articles/1975a.pdf) and [author's comments on characteristic two](https://www.jmilne.org/math/articles/1975a.html). [doi:10.2307/1971042](https://doi.org/10.2307/1971042).

**[51]** J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), 2nd ed., BookSurge, 2006.

**[52]** J. S. Milne, [*Lectures on étale cohomology*](https://www.jmilne.org/math/CourseNotes/LEC.pdf), version 2.21, 22 March 2013.

<!-- page 78 -->

**[53]** J. S. Milne, *Values of zeta functions of varieties over finite fields*, Amer. J. Math. **108** (1986), no. 2, 297–360. [doi:10.2307/2374676](https://doi.org/10.2307/2374676).

**[54]** J. S. Milne, *Motivic cohomology and values of zeta functions*, Compositio Math. **68** (1988), no. 1, 59–102. <https://www.numdam.org/item/CM_1988__68_1_59_0/>.

**[55]** M. Morrow, *A variational Tate conjecture in crystalline cohomology*, J. Eur. Math. Soc. **21** (2019), 3467–3511. Numbering follows [arXiv:1408.6783v2](https://arxiv.org/abs/1408.6783v2). [doi:10.4171/JEMS/907](https://doi.org/10.4171/JEMS/907).

**[56]** D. Mumford, *Abelian Varieties*, Tata Institute of Fundamental Research Studies in Mathematics **5**, Oxford University Press, 1970.

**[57]** OpenAI, [*The $abc$ conjecture*](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-abc-conjecture-December-11-2026](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), 2026.

**[58]** OpenAI, [*Arithmetic tensor geometry*](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:Arithmetic-tensor-geometry-December-11-2026](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), 2026.

**[59]** OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), OpenAI Math Release preprint [OAI:Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), 2026.

**[60]** OpenAI, [*The logarithmic exponent of finite Fourier transforms*](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf), 2026.

**[61]** OpenAI, [*The logarithmic exponent of integer multiplication on tapes*](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf), 2026.

**[62]** OpenAI, [*The matrix multiplication exponent is nine fourths*](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf), 2026.

**[63]** OpenAI, [*Schanuel's conjecture*](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), OpenAI Math Release preprint [OAI:Schanuels-conjecture-December-11-2026](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), 2026.

**[64]** M. Raynaud, *Spécialisation du foncteur de Picard*, Publ. Math. IHÉS [**38** (1970), 27–76](https://www.numdam.org/item/PMIHES_1970__38__27_0/).

**[65]** T. Shioda and T. Katsura, [*On Fermat varieties*](https://doi.org/10.2748/tmj/1178229881), Tohoku Math. J. (2) **31** (1979), 97–115.

**[66]** V. Strassen, *The asymptotic spectrum of tensors*, J. Reine Angew. Math. **384** (1988), 102–152. [doi:10.1515/crll.1988.384.102](https://doi.org/10.1515/crll.1988.384.102).

**[67]** X. Sun, *Direct images of bundles under Frobenius morphism*, Invent. Math. **173** (2008), 427–447. [doi:10.1007/s00222-008-0125-y](https://doi.org/10.1007/s00222-008-0125-y). Theorem numbering follows [arXiv:math/0611360v2](https://arxiv.org/abs/math/0611360v2).

**[68]** T. Suzuki, *Duality for cohomology of curves with coefficients in abelian varieties*, Nagoya Math. J. **240** (2020), 42–149, [arXiv:1803.09291v4](https://arxiv.org/abs/1803.09291v4). [doi:10.1017/nmj.2018.46](https://doi.org/10.1017/nmj.2018.46).

**[69]** T. Suzuki, *Grothendieck's pairing on Néron component groups: Galois descent from the semistable case*, Kyoto J. Math. **60** (2020), no. 2, 593–716. [doi:10.1215/21562261-2019-0045](https://doi.org/10.1215/21562261-2019-0045). Numbering follows [arXiv:1410.3046v4](https://arxiv.org/abs/1410.3046v4), 22 March 2018.

**[70]** L. Szpiro, *Sur le théorème de rigidité de Parsin et Arakelov*, in *Journées de géométrie algébrique de Rennes* (1978), vol. II, Astérisque **64** (1979), 169–202.

**[71]** J. Tate, [*Duality theorems in Galois cohomology over number fields*](https://math.stanford.edu/ conrad/BSDseminar/refs/TateICM.pdf), in *Proceedings of the International Congress of Mathematicians* (Stockholm, 1962), Inst. Mittag-Leffler, Djursholm, 1963, 288–295.

**[72]** J. Tate, *Algebraic cycles and poles of zeta functions*, in *Arithmetical Algebraic Geometry* (Purdue, 1963), ed. O. F. G. Schilling, Harper & Row, New York, 1965, 93–110.

**[73]** J. Tate, *Endomorphisms of abelian varieties over finite fields*, Invent. Math. **2** (1966), 134–144.

**[74]** J. Tate, *On the conjectures of Birch and Swinnerton-Dyer and a geometric analog*, Séminaire Bourbaki, vol. 9, [Exposé 306](https://www.numdam.org/item/SB_1964-1966__9__415_0/) (February 1966), 415–440.

**[75]** The Stacks Project Authors, *The Stacks Project*, <https://stacks.math.columbia.edu>, accessed 19 December 2026.

**[76]** D. Ulmer, *On the Brauer–Siegel ratio for abelian varieties over function fields*, Algebra Number Theory **13** (2019), 1069–1120. [doi:10.2140/ant.2019.13.1069](https://doi.org/10.2140/ant.2019.13.1069).

**[77]** H. Zhou, *Asymptotic spectral geometry and the complexity of tensors*, [arXiv:2611.38525v3](https://arxiv.org/abs/2611.38525v3) (2026).

**[78]** T. Zink, with H. Reimann, *Cartiertheorie kommutativer formaler Gruppen*, Teubner-Texte zur Mathematik **68**, Teubner, Leipzig, 1984. [English translation](https://imag.umontpellier.fr/ romagny/articles/zink.pdf) by M. Garuti, M. Le Barbier Grünewald, C. Pépin and M. Romagny.

<!-- page 79 -->

**[79]** OpenAI, [*The Riemann hypothesis for elliptic curves over $\mathbb Q$ and their symmetric powers*](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf), OpenAI Math Release preprint [OAI:The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf), 2026.

**[80]** OpenAI, [*Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf), OpenAI Math Release preprint [OAI:Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf), 2026.

**[81]** OpenAI, [*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb Q$*](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), OpenAI Math Release preprint [OAI:On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), 2026.

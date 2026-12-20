# STATEMENT

**Theorem 42.** Write $g$ for $D\ge1$ independent standard Gaussian variables. Let $Y=(Y_1,\ldots,Y_m)$ be any $m\ge1$ real square-integrable functions of $g$, normalized by
$$
  T=\frac1m\sum_{i=1}^m Y_i(g)^2,\qquad \mathbb E T=1 .
$$
For an independent copy $g'$ put $g_s=sg+\sqrt{1-s^2}g'$ and
$$
                  K(s)=\frac1m\sum_{i=1}^m\mathbb E Y_i(g)Y_i(g_s).
$$
Fix an integer $r\ge1$ and $0<t<1$. Define the discrepancy
$$
             \delta=K(t^2)-2t^rK(t)+t^{2r}.
$$

With a positive constant depending only on $t,r$,
$$
             \operatorname{Var}(T)+\delta\ \ge\ c_{t,r}/D.          \tag{1}
$$
Always $\delta\ge0$. If $\delta=0$ then the stronger asymptotically sharp estimate
$$
                  \operatorname{Var}(T)\ \ge\ 2r^2/D                \tag{2}
$$
holds. For $r\ge2$, every single coordinate of a zero-discrepancy representation satisfies
$$
       \mathbb E Y_i^4\ \ge\ (3+2r^2/D)(\mathbb E Y_i^2)^2.         \tag{3}
$$

For $m$ independent Gaussian entries with the desired joint comparison at noise correlation $s^r$, the target test results are $K(s)=s^r$, $\operatorname{Var}(T)=2/m$. Consequently matching these tests within $O(1/m)$ at $s=t,t^2$ and for the variance requires $D=\Omega_{r,t}(m)$, with constants also depending on the allowed error factor. Normalization $\mathbb E T=1+O(1/m)$ instead makes the same conclusion by rescaling. In particular if $m=N^{2r}$ and the independent input is $q$ real $N$ by $N$ tables, then $q=\Omega(N^{2r-2})$. Even a coordinatewise approximation to the joint Gaussian law is not assumed here. The tests themselves suffice.

# PROOF

Use the orthogonal Hermite projections $P_j$ onto total degree $j$ in $g$. Conditioning $\exp(\langle z,g_s\rangle-\|z\|^2/2)$ on $g$ replaces $z$ by $sz$ in the Gaussian generating function. Comparing coefficients gives the eigenvalue $s^j$ in degree $j$. Hermite polynomials are complete since orthogonality to them all makes the entire Gaussian Laplace transform vanish. Parseval now gives
$$
   \delta=\frac1m\sum_{i=1}^m\sum_{j\ge0}
                          (t^j-t^r)^2\|P_jY_i\|_2^2 .
$$
Put $U_i=P_rY_i$, $Z=m^{-1}\sum_i U_i^2$ and $\eta^2=1-\mathbb E Z$. Then $\delta\ge t^{2r}(1-t)^2\eta^2$. Orthogonality and Cauchy–Schwarz give
$$
                     \mathbb E|T-Z|\le 2\eta.                      \tag{4}
$$

Let $Q=\|g\|^2-D$, so $\mathbb E Q=0$ and $\mathbb E Q^2=2D$. For a pure Hermite degree $r$ polynomial $U$, two integrations by parts give
$$
 \mathbb E[Q U^2]
      = 2\mathbb E\|\nabla U\|^2+2\mathbb E[U\Delta U]
      = 2r\,\mathbb E U^2 .
$$
The Laplacian lowers Hermite degree by two, and $\mathbb E\|\nabla U\|^2=r\mathbb E U^2$ follows term by term. Thus
$$
              \|Z-\mathbb E Z\|_2
                    \ge\sqrt{2/D}\,r(1-\eta^2).                   \tag{5}
$$
In particular (2) follows when $\delta=0$.

For general $\delta$ put $W=Z-\mathbb E Z$. For a pure component of degree $j\le2r$ with symmetric Wick coefficient tensor $A$, its variance for $j>0$ is $j!\|A\|_F^2$. Its fourth moment sums the pairings of four such tensors with no internal pair, by multiplying the four generating functions. Every pairing has absolute value at most $\|A\|_F^4$. Indeed, contract the first two tensors on all shared indices, do the same for the last two, then apply Cauchy–Schwarz to the two resulting tensors. There are at most $(8r)!$ pairings. Summing over degrees by the triangle inequality and orthogonality gives $\|W\|_4\le C_r\|W\|_2$. Thus
$$
       \|W\|_2\le\|W\|_1^{1/3}\|W\|_4^{2/3}
              \quad\Longrightarrow\quad
       \|W\|_2\le C_r^2\left(4\eta+\sqrt{\operatorname{Var}(T)}\right)
$$
by (4). If $\eta^2\ge1/2$, $\delta$ already has a positive constant lower bound. Otherwise (5) proves (1). This proof needs no norm bound on the higher chaoses of the $Y_i$ beyond the declared normalization. Infinite variance in (1) is harmless.

For (3) write $U=Y_i$ in the form
$$
                     U=\sum_{\mathbf j} A_{\mathbf j}
                                  :g_{j_1}\cdots g_{j_r}:
$$
with a symmetric real tensor $A$ of order $r$, so that $\mathbb E U^2=r!\|A\|^2$. In the orthogonal decomposition of $U^2$, the constant contributes $(\mathbb E U^2)^2$ to its squared norm. The top part of degree $2r$ contributes
$$
                     (2r)!\|\operatorname{Sym}(A\otimes A)\|^2
                                  \ge 2(\mathbb E U^2)^2 .
$$
Indeed expand the left hand side as a sum over permutations of $2r$ places in the inner product with $A\otimes A$. Those respecting or exchanging the two blocks contribute $2(r!)^2\|A\|^4$. Each other contribution is the squared Frobenius norm of the contraction of two copies of $A$ over some shared subset of slots. In detail arrange the four copies as the two left and two right blocks, pair the first left and first right across their common slots, and do the same with the other two over the same number of slots. The remaining slots match these two contraction tensors in the squared norm by symmetry. Thus all contributions are nonnegative. Finally the degree-two part contains the projection on $Q$, of squared norm $2r^2(\mathbb E U^2)^2/D$ by (5) with one coordinate. Since $r\ge2$ these places in the orthogonal sum are distinct. This proves (3). $\square$

# RELATION TO MOTIVATION

The Wick expansion in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] separates Hermite degree from the number of free summation indices. A single formal substitution $s\mapsto s^r$ describes a change of noise correlation. Interpreting the same power as a change of width requires a joint law. For instance the tensor product of $r$ independent standard Gaussian vectors of length $n$ has $K(s)=s^r$ but $\operatorname{Var}(T)=(1+2/n)^r-1$. With $D=rn$ this attains (2) to leading order. The obstruction measures the Gaussian dimension required by the tests. It supplies no lower bound on the time to contract a particular diagram.

## Two different power maps

For a fixed model let the fresh bits be independent signs with means $z_i$. The expected output is the multiaffine polynomial $F_f(z)=\sum_S\widehat f(S)\prod_{i\in S}z_i$ of Walsh coefficients. Write $z_S=\prod_{i\in S}z_i$. Replacing each sign by a product of $r$ independent replicas sends $z_i$ to $z_i^r$. Write $\phi_r(z)=(z_i^r)_i$ and let $\phi_r$ act on polynomials by substitution. For the vector $JF=(\partial_S F)_S$ of square-free derivatives the chain rule gives
$$
 J(F_f\circ\phi_r)=A_r\phi_r(JF_f),\qquad
 A_r e_S=r^{|S|}z_S^{r-1}e_S,\qquad A_r\phi_r(A_s)=A_{rs}.
$$
For a prime $r=p$ the substitution is Frobenius modulo $p$ on the integral polynomial ring. On the Laurent ring, $A_p$ becomes invertible after inverting $p$. At the unbiased point $z=0$, every nonempty component is lost for $r>1$.

This comparison distinguishes shared and independent calls. For shared signs, expand both functions in the centered variables $X_i-z_i$. Independence across indices gives
$$
 F_{fg}(z)=\sum_S\prod_{i\in S}(1-z_i^2)\,\partial_S F_f(z)\,\partial_S F_g(z).
$$
For independent copies the expectation is just $F_f(z)F_g(z)$. A shared sign squares to one even at zero bias. More generally an image of a sign under an algebra map preserving $X_i^2=1$ must be $+1$ or $-1$ at each corner over the rational function field. Its expectation on the same cube is multiaffine and cannot equal $z_i^r$ for $r>1$. Using independent copies enlarges the input space and costs gates.

In the Gaussian calculation, changing the noise correlation to $s^r$ acts on Hermite degree. In [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]], changing the width acts on free index sums. The number of free labels depends on which endpoints are identified. Equal degrees alone do not determine it. These are restricted Frobenius comparisons. No identification with a general theory of absolute shtukas or speedup from prime indexing is used.

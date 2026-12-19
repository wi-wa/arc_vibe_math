# STATEMENT

**Theorem 28.** Let $N\ge4$ be a power of two and $M=N^3$. Let $s$ consist of independent uniform signs $B_{ij},X_{jh},Z_{ih}$ for $i,j,h\le N$, the edges of the complete tripartite graph with three parts of size $N$. Put

$$
U=M^{-1/2}\sum_{i,j,h=1}^NB_{ij}X_{jh}Z_{ih},
$$

the normalised signed triangle sum. For edge sets $F$ write $\chi_F(s)=\prod_{e\in F}s_e$, and for a function $f$ of $s$ write $\widehat f(F)=\mathbb E[f\chi_F]$.

**(a)** If $f(s)\in[-1,1]$ and at most $m$ triangles $\tau$ have $\widehat f(\tau)\ne0$, then $|\mathbb E[fU]|\le\sqrt{m/M}$.

**(b)** A circuit with $O(N^2)$ edges, printed in $O(N^2)$ steps, computes $f(s)\in\{\pm1\}$ with $\widehat f(\tau)=1/M$ for every triangle $\tau$ and $\widehat f(F)=0$ for every other $F$ with $|F|\le3$. So the cubic part of $f$ is $U/\sqrt M$. As a trilinear form in $(B,X,Z)$ it is $M^{-1}\operatorname{tr}(BXZ^\top)$. Multiplying this real form by $M$ gives the integer matrix multiplication tensor after transposing $Z$. The latter has border rank and rank at least $N^{9/4}$ over every field. Yet

$$
\mathbb E[fU]=M^{-1/2},\qquad\min_{\alpha\in\mathbb R}\mathbb E(\alpha f-U)^2=1-1/M.
$$

# PROOF

The characters $\chi_F$ form an orthonormal basis, and $U=M^{-1/2}\sum_\tau\chi_\tau$ over the $M$ triangles. So $\mathbb EU^2=1$ and $\mathbb E[fU]=M^{-1/2}\sum_\tau\widehat f(\tau)$.

**(a)** By Cauchy–Schwarz and Parseval, $|\sum_\tau\widehat f(\tau)|\le\sqrt m\,(\sum_\tau\widehat f(\tau)^2)^{1/2}\le\sqrt m\,\|f\|_2\le\sqrt m$.

**(b)** Put $n=\log_2N$ and index the triangles $(i,j,h)$ bijectively by addresses $a\in\{\pm1\}^{3n}$, $n$ bits per vertex. Since $21n\le3N^2$ for $N\ge4$, there are disjoint sets $G_1,\ldots,G_{3n}$ of seven edges each. Put $\alpha_k(s)=\chi_{G_k}(s)$ and let $f(s)=\chi_{\tau(\alpha(s))}(s)$, where $\tau(a)$ is the triangle with address $a$. Each $\alpha_k$ is a parity of seven inputs. Three multiplexer trees with $O(N^2)$ gates select $B_{ij}$, $X_{jh}$ and $Z_{ih}$ by the address bits of $i,j$, of $j,h$ and of $i,h$, and two more parities give $f$. The trees are uniform, so the circuit prints in $O(N^2)$ steps.

For each address $a$,

$$
\mathbf 1[\alpha(s)=a]=\prod_{k=1}^{3n}\frac{1+a_k\alpha_k(s)}2=\frac1M\sum_{K\subseteq\{1,\ldots,3n\}}\Big(\prod_{k\in K}a_k\Big)\chi_{G_K}(s),\qquad G_K=\bigcup_{k\in K}G_k.
$$

Hence

$$
f=\sum_a\mathbf 1[\alpha=a]\,\chi_{\tau(a)}=\frac1M\sum_\tau\chi_\tau+\frac1M\sum_a\sum_{K\ne\emptyset}\Big(\prod_{k\in K}a_k\Big)\chi_{G_K\triangle\tau(a)}.
$$

For $K\ne\emptyset$ the sets $G_k$ are disjoint, so $|G_K|\ge7$ and $|G_K\triangle\tau(a)|\ge4$. So every coefficient of $f$ on a set of size at most three comes from the first sum, which gives the stated coefficients and cubic part $M^{-1}\sum_\tau\chi_\tau=U/\sqrt M$.

Clear the denominator $M$ over $\mathbb R$ before changing fields. The resulting form $\sum_{i,j,h}B_{ij}X_{jh}(Z^\top)_{hi}$ is the matrix multiplication tensor in $(B,X,Z^\top)$. By Corollary 1.2 of [[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.md|the square exponent]], its geometric border rank over every field is at least $N^{9/4}$. Rank is at least border rank.

Finally $\mathbb E[fU]=M^{-1/2}\cdot M\cdot M^{-1}=M^{-1/2}$. Since $f^2=1$, the best $\alpha$ is $\mathbb E[fU]$, which leaves $\mathbb EU^2-\mathbb E[fU]^2=1-1/M$.

# RELATION TO MOTIVATION

The reason given for [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] is arithmetic: exact products of the relevant shape have exponent above two. By [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]], at $q=N$ the conjecture holds if and only if no near-quadratic sign has correlation at least $(1+\ln N)^{-C}$ with $U$ for infinitely many $N$, for any $C$. By part (a) the conditional mean of such a sign given $s$ has nonzero coefficients on at least $M(1+\ln N)^{-2C}$ triangles. Part (b) shows that a circuit of quadratic size can have nonzero coefficients on all of them, with cubic part exactly a multiple of the full product tensor, and still correlate only $M^{-1/2}$. So the rank of the cubic part is no lower bound on Boolean circuit size, and an argument from the arithmetic exponent alone cannot prove the conjecture. A proof must bound how much correlation with $U$ a circuit can accumulate across triangles.

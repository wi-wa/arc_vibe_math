# STATEMENT

**Theorem 22.** **(a)** For every $A\in\mathcal A^\circ_{\rm wide}$ and every integer $k\ge0$ there is an advice-free estimator for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. In fact, there exists $K$ such that

$$
a_{N,m}\le K(1+\ln N)^K\frac{V_N}{N^{k+1}}
\quad\text{for all }N\ge1\text{ and }m\ge K(1+\ln N)^K N^{\lceil k/2\rceil}.
$$

The estimator and constants may depend on $A,k$, independently of $N,m$.

**(b)** The estimator computes a truncated Wick expansion. In the real Gaussian calculation, let the public data $C$ be the model vectors and rows and the responses of the square model matrices to the parts of the inference vectors that the model determines, with $i$th entries $c_i$. Put $\varepsilon=N^{-1/2}$. Given $C$, the model is a function of $C$ and of independent standard Gaussian $N\times N$ matrices $G^{(1)},G^{(2)},\ldots$, one per square model matrix, independent of $C$. The conditional mean of the clamped output given the model is $\operatorname{clip}_{[0,2]}(s_N)+\rho_Nf_C(G)$. Here $s_N$ is a constant, and $\rho_N=N^{-1/2}$ for a final mean and $\rho_N=1$ for a final row product. For $C$ outside an event of probability $O(N^{-k-2})$, $f_C(G)$ is, up to squared norm $\widetilde O(N^{-k-1})$, $\mathbb E[f_C(G)\mid C]$ plus boundedly many terms

$$
\varepsilon^{e+p}A_C\sum_{i_1,\ldots,i_v=1}^N\Big(\prod_{a=1}^vw_a(c_{i_a})\Big):\prod_{j=1}^eG^{(m_j)}_{i_{s_j}i_{t_j}}:,\qquad1\le e\le e_*,
$$

for a fixed $e_*$. Such a term is a multigraph. Its $v$ vertices are the summation labels, with weights $w_a$ that are fixed functions of the public data at their sites. Its $e$ edges are the Wick-ordered entries, edge $j$ joining $i_{s_j}$ to $i_{t_j}$ in $G^{(m_j)}$. The coefficient $A_C$ is computed from $C$, and $p\ge1$ counts the factors $\varepsilon$ beyond one per edge. Each vertex of degree one carries one of them, and the term has squared norm $\widetilde O(N^{-(e-v+p)})$. After cancelling the entire $p=0$ contribution, the estimator keeps the terms with $e-v+p\le k$. Once Wick products are expanded into ordinary products, every connected component of a kept term has cycle rank at most $k$. All kept terms together contract in $O(N^{2+\lceil k/2\rceil})$ operations on numbers of polylogarithmic length for $k\ge1$. At $k=0$ no positive degree remains, so the estimator approximates only $\mathbb E[f_C(G)\mid C]$, at cost $\widetilde O(N^2)$, or $\widetilde O(N)$ when no square product is live.

# PROOF

[[RANDOM_WIDE_NETWORKS_REACH_ORDER_K_AT_HALF_THE_BUDGET_EXPONENT|Lemma 5]] proves (a) and constructs the expansion in (b). Here is how the error and cost bounds fit together.

1. [[GAUSSIAN_TRANSCRIPTS|Lemma 3, §§1–3]] splits each model matrix into its public part and a projected independent Gaussian matrix. For the normalised clamped output $F$, the target after centring and scaling is $f_C(G)=\mathbb E[F\mid C,G]$.
2. For two runs with independent fresh draws and residual correlation $t$, the expectation of $F_1F_2$ given $C$ is $\sum_e t^e\|f_{C,e}\|_2^2$, where $f_{C,e}$ is the Hermite component of degree $e$. By [[MARKED_SITE_SUMS|Lemma 2]] and Lemma 3, §4, expanding through $\varepsilon^{2k+1}$ approximates this series uniformly on $[0,1]$ by a polynomial of fixed degree $e_*$ with error $\widetilde O(N^{-k-1})$. Positivity bounds the whole tail by that order via the divided difference in Lemma 5, §3.
3. Lemma 5, §4, equations (6)–(13), expands the remaining coefficients through order $2e_*+k$. Each edge costs one $\varepsilon$, and each degree-one vertex costs another. The last query carrying an edge has a centred Gaussian innovation, so its Wick generating function averages to one. All $p=0$ terms thus cancel **before** truncation. Each discarded graph has $e-v+p\ge k+1$, and there are only boundedly many.
4. [[CONTRACTING_WICK_GRAPHS|Lemma 1]] contracts the remaining graphs. [[LOCAL_COMPUTATION|Lemma 4]] supplies the local integrals and completes partially visible model words. Lemma 5, §§2 and 6, transfers the squared error to the printed circuit, using $V_N\gtrsim\rho_N^2$, and bounds printing and circuit cost at every budget.

# RELATION TO MOTIVATION

For dense networks the budget exponent $\lceil k/2\rceil$ improves on the [[MECHANISTIC_TO_ORDER_K|order criterion]] for every $k\ge2$. The argument permits weight sharing, transposes, fresh matrices, ReLU and clipping. [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE|Theorem 23]] identifies the noise scale for each readout. On ReLU networks [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] gives a cheaper explicit order-one estimator, while [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]] shows that forward-pass forms need about $N^{k+1}$ passes at order $k$.

For $h=\bar Mx$, $z=\bar M^\top(h\odot|h|)$ and $S=\operatorname{mean}(z_+)$ with model matrix $M$ and fresh $x$, there are no public queries. With $T=\sqrt N(S-s_N)$ the reported values of $N\operatorname{Var}_M\mathbb E[T\mid M]$ were $4.32,4.02,3.91,3.38$ at $N=32,64,128,256$ respectively.

As a graph example, the triangle $\operatorname{tr}(ABC)$ has $e=v=3$. Its $p=0$ contribution cancels and a $p=1$ term has squared norm $\widetilde O(N^{-1})$. It can first enter at order one.

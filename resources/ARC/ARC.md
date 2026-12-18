# Mechanistic estimation

## Average-case error sums

**Definition.** Let $\mu(\theta)=E_xM(\theta,x)$ and $R_m=E_{\theta,\mathrm{coins}}|\mu-A_m|^2$ with budget $m$ evaluations. The error sum is $\sum_{m\ge1}R_m$. For independent sampling $R_m=E_\theta\operatorname{Var}_x(M\mid\theta)/m$ by additivity of variance.

**Computational error-sum conjecture.** Fix a universal machine, a program $M$ with output in $[-1,1]$ and independent uniform $\theta,x\in\{0,1\}^n$. There should exist a possibly randomized estimator of description length $O(|M|+\log n)$ that, on input $(\theta,m)$, takes time $O(m\operatorname{time}(M(\theta,\cdot)))$ and achieves $\sum_mR_m=O(1)$. The dyadic formulation requires $\sum_{j\ge0}2^jR_{2^j}=O(1)$.

**Proof of equivalence.** Reuse each dyadic estimate up to the next power. Conversely choose a uniform budget in the preceding dyadic block. Multiplying its mean risk by the block length recovers the block sum.

**Lemma on independent signs.** For independent uniform signs $f_i$ and masses $p_1\ge p_2\ge\cdots\ge0$ summing to one, the partial sums $A_m=\sum_{i\le m}p_if_i$ estimate $\sum_i p_if_i$ with $\sum_{m\ge0}R_m\le1$.

**Proof.** Orthogonality gives $R_m=\sum_{i>m}p_i^2\le p_{m+1}\sum_{i>m}p_i\le p_{m+1}$. Sum in $m$.

### Communication

**Theorem on one-way communication.** Let $|M(f,g,x)|\le1$ be computable with $k$ bits from Alice to Bob, with private inputs $f,g$ and public $x$. For finite laws $G,P$, protocols of $mk$ bits estimate $E_PM(f,g,x)$ with $\sum_m E_G|\mu-A_m|^2=O(1)$ uniformly in $f$.

**Proof.** Put $v_f(g)=\sqrt{G(g)}E_PM(f,g,x)$ and let $w_f(x)$ omit the expectation. At fixed $x$ there are at most $2^k$ vectors $w_f(x)$, each of norm at most one. For standard Gaussian $Z$,
$$
E\sup_f\langle Z,v_f\rangle\le E_xE\max_f\langle Z,w_f(x)\rangle\lesssim\sqrt k.
$$
The majorizing measure theorem supplies nets of size $\le2^{2^j}$ with $\sup_v\sum_j2^{j/2}d(v,V_j)\lesssim\sqrt k$. Send a nearest net point at $2^j\le mk<2^{j+1}$ and divide its coordinate by $\sqrt{G(g)}$ on the support. Squaring the chaining bound and grouping budgets gives the claim.

**Inner product theorem.** For $\langle f,g\rangle_P=\sum_iP(i)f(i)g(i)$ and $|f|,|g|\le1$ on $[N]$, known $P,G$, $\langle f,g\rangle_P$ admits bounded error sum with $m$ bits uniformly in $f$.

**Proof outline.** Diagonalize $E_G[g\otimes g]$ in $L^2(P)$. Coordinate errors are weighted by eigenvalues of total mass $\le1$. Quantize the large directions at decreasing tolerances, using a prefix code for signed integers. Summing the weighted truncation and rounding costs uses $\|f\|_P^2\le1$ and the trace bound.

### Oracle queries

**Theorem on random directed acyclic graphs.** In a depth-$k$ DAG with uniform sources and sinks $\pm1$, independently choose a uniform child $f(v)$ per internal vertex. The mean terminal sign admits bounded error sum with $mk$ queries.

**Proof outline.** At dyadic tolerance $\alpha$, propagate unit source mass. Query $f(v)$ when arriving mass exceeds $\alpha$, otherwise route by an independent copy. The hybrid has the original law. Revealing light choices by layers bounds the squared discrepancy by the sum of squared light masses weighted by downstream variance increments, $O(\alpha)$ by telescoping. If $C_\alpha$ is query count and $\mu_\alpha=EC_\alpha$, the budget cap
$$
P\{C_\alpha>3(\mu_\alpha+k\log(e/\nu))\}\le\nu
$$
allows zero output on overflow with $\nu=\alpha$. Under the common routing law each mass $s$ contributes $\sum_{\alpha<s}\alpha\le2s$. Thus $\sum_\alpha\alpha\mu_\alpha\le2k$. Summing stage costs times preceding errors proves the bound.

**Oracle conjectures.** Analogous bounds are proposed for general random oracles and families of bounded-depth decision trees. For depth-$k$ decision trees querying a common random bit string, the proposed budget is $mk$ queries for estimating the average over tree labels. In a directed acyclic graph (DAG), all paths reaching a vertex use its same random child.

### Random CNFs

**Theorem on random conjunctive normal forms.** For $L=\Theta(N)$ independent random $k$-clauses on $N$ variables with uniform distinct supports and independent signs, $1\le k\le N$, the satisfying fraction admits an $O(mkL)$ estimator with precomputed retained sets,
$$
\sum_mR_m\le(1-2^{-k})^L,\qquad R_m=0\quad(m\ge2^N).
$$

**Proof outline.** Set $p=1-2^{-k}$. Clause Fourier coefficients have constant term $p$, absolute value $2^{-k}$ on nonempty subsets of the clause, and vanish elsewhere. Let $\Lambda_q(S)$ be expected squared Fourier weight of the $q$-clause suffix. Start at $1$, multiply by each clause and project onto the top $m$ labels of $\Lambda_{L-i}$, retaining only the constant at the end. Random signs diagonalize the suffix kernel. Set $\beta(S)=E|\widehat c(S)|^2/p$ and let $X_i$ be the XOR walk from zero with increment law $\beta$. Then $\Lambda_q(S)=p^qP(X_q=S)$. If $R$ is the largest rank of $X_i$ in its layer, orthogonality of distinct histories gives $\sum_m R_m=p^LE[(R-1)1_{X_L=0}]$. For each $y\ne0$ stop the first time $X_i\triangle y$ outranks $X_i$. At that prefix ending at $y$ is at least as probable as ending at zero. Each of the $R-1$ predecessors at the worst layer witnesses a distinct such $y$. Summing yields $\sum_mR_m\le p^L(1-P(X_L=0))$. Grouping labels outside the clause support evaluates the restricted convolution in linear work per retained label times $k$.

### Gaussian tensor networks

**Definition and Wick theorem.** A contraction sums products of tensor entries over shared edge indices. For centered jointly Gaussian variables,
$$
E\prod_{i=1}^{2r}Z_i=\sum_{\pi\ \mathrm{pairing}}\prod_{\{i,j\}\in\pi}E[Z_iZ_j],
$$
and odd moments vanish. **Proof.** Extract the multilinear coefficient of $\exp(t^\top\Sigma t/2)$.

**Definition and inversion formula.** A partial matching $\sigma$ pairs occurrences of the same tensor label and identifies their corresponding slots. An index class touching an unpaired vertex is open. The others are closed. Let $M_\sigma$ sum the unpaired factors over the identified slots, multiplying by $n$ per closed class. The Wick component is
$$
W_\sigma=\sum_{\tau\supseteq\sigma}(-1)^{|\tau|-|\sigma|}M_\tau,\qquad M_\sigma=\sum_{\tau\supseteq\sigma}W_\tau.
$$
Here $|\sigma|$ counts pairs. In particular $M=\sum_\sigma W_\sigma$ and $EM$ sums the perfect-matching terms.

**Proof.** Between two nested matchings the intermediate matchings form a Boolean lattice. Summing the alternating signs cancels every strict extension. The Gaussian moment identity leaves exactly the perfect matchings in expectation.

**Gaussian contraction theorems.** For a fixed hypergraph with edge labels $E$, each edge has an independent index in $[n]$. Vertex $v$ reads tensor $T_{a(v)}$ at its ordered incident indices $\iota_v$. Entries are independent standard Gaussians across distinct tensors and coordinates. Equal tensor labels reuse the same entries. Put $M(T)=\sum_{\iota}\prod_v T_{a(v)}(\iota_v)$. For a uniform assignment, the unbiased index sample $M(T,\iota)=n^{|E|}\prod_v T_{a(v)}(\iota_v)$ admits an $O(m)$ estimator of its conditional mean with
$$
\sum_m R_m=O(E_T\operatorname{Var}_\iota(M(T,\iota)\mid T)).
$$
For Gaussian tensor inputs $S$ integrated out, $E_SM(T,S)$ admits the same bound with variance over $S$ and time $O(m)$ evaluations of $M$.

**Proof outline.** Wick-expand entries into orthogonal Gaussian components with partial pairings identifying index classes. Evaluate index terms in increasing contraction cost $n^{p(\sigma)}$. A term incurs its squared norm only until it is included. If $\ell$ classes are closed and $p$ remain open after identifying slots, each closed class contributes $n$ and the plain term sums $p$ indices. Inclusion–exclusion over larger matchings yields the Wick term at cost $O(n^p)$. Pairing two copies gives second moment $\Theta(n^{2\ell+p})$ because at most $p$ classes can cross and the duplicate matching attains this. Thus cost times second moment is $O(n^{2(\ell+p)})\le O(n^{2|E|})$, the per-sample variance scale for a nonempty index set with each index used. For tensor inputs, contracting the $S$ pairs can increase width. Express the estimator in the ordinary basis by inclusion–exclusion over compatible heavy pairings. Cost is controlled by tree decompositions of the quotient graph. Supermodularity of the class count and the separator bounds for bags in a tree decomposition charge delayed terms to variance diagrams. Nonnegative covariances bound the aggregate charge. Once all pairings fit, Wick's formula is exact.

### Linear networks

**Covariance sketch theorem.** For any matrix product $Q$ with $N$ rows let $C=QQ^\top$. A sketch costing $O(m\sum_iN_iN_{i+1})$ permits $O(m)$ entry queries with summed MSE over uniform entries and sketch randomness at most $(\operatorname{tr}C)^2/N^2$.

**Proof outline.** Orthogonalize $C\Omega$ for a Gaussian matrix with $6m$ columns to $U$, storing $U,U^\top C$. Form $C$ exactly for large budgets. The expected squared Frobenius residual is bounded by three times the spectral tail beyond rank $3m$. For decreasing eigenvalues $\sigma_j$, $\sum_m\sum_{j>m}\sigma_j^2=\sum_j(j-1)\sigma_j^2\le\sum_{i<j}\sigma_i\sigma_j$. Grouping the decreasing tails in triples absorbs the factor three. Divide by $N^2$.

**Conjectures on splitting computation and advice.** The bounded-sum property is proposed for separately processed program stages, trained parameters with short explanatory advice, and adversarial parameters with advice chosen before fresh random parameters. With unrestricted advice after all parameters, encoding the mean to sufficient precision trivializes the initial formulation.

## Expected outputs of wide random MLPs

**Definition.** A multilayer perceptron (MLP) has $L$ hidden layers and a linear output. Set $X^0\sim N(0,I_n)$, $Z^\ell=W^\ell X^{\ell-1}$, $X^\ell=\phi_\ell(Z^\ell)$ coordinatewise, $M_\theta=Z^{L+1}$. Propagated cumulants are conditional on the weights. For a list of indices $I$,
$$
E\prod_{i\in I}X_i=\sum_{\pi\in\Pi(I)}\prod_{B\in\pi}\kappa(X_B),\qquad
\kappa(X_I)=\sum_\pi(-1)^{|\pi|-1}(|\pi|-1)!\prod_{B\in\pi}E\prod_{i\in B}X_i.
$$
**Proof.** Expand the formal exponential and logarithm of the moment generating series with separately labeled occurrences.

**Connected diagram theorem.** Under $Z=WX$, $\kappa_r(Z)=W^{\otimes r}\kappa_r(X)$. For polynomial outputs expand each monomial into a row of labeled factors. Sum products of input cumulants over partitions connecting all rows, multiplying by the monomial coefficients. For Hermite expansions around matched marginal Gaussians, internal singleton and internal Gaussian pair contributions are absorbed by centering and Wick ordering, subject to convergence of the expansion.

**Proof.** Multilinearity gives the linear rule. In the moment–cumulant inversion a partition disconnected across rows has total coefficient zero by Möbius cancellation. Connected partitions have coefficient one. Grouping repeated indices into vector partitions gives the power-cumulant formula. For Gaussian input only cross-row pairings survive. In particular, if $G,H$ are standard normal with correlation $\rho$ and $a_j,b_j$ are the Hermite coefficients of square-integrable functions $f,g$, then
$$
\operatorname{Cov}(f(G),g(H))=\sum_{j\ge1}j!a_j b_j\rho^j.
$$
Indeed the expectation of the product of their Hermite generating functions is $\exp(\rho st)$ by the Gaussian moment generating function.

**Hermite coefficients.** For $Z=\mu+\sigma G$, $G$ standard normal, the Hermite coefficient of degree $j$ is $E[\phi(Z)H_j(G)]/j!$ for probabilists' Hermites. Use $H_j(z)=(-1)^je^{z^2/2}(d/dz)^je^{-z^2/2}$ and let $\Phi,\varphi$ denote the standard normal distribution function and density. For $\mathrm{ReLU}(z)=\max(z,0)$, $a=\mu/\sigma$, $\sigma>0$, the first two are $\mu\Phi(a)+\sigma\varphi(a)$ and $\sigma\Phi(a)$, and for $j\ge2$ they equal $\sigma\varphi(a)H_{j-2}(-a)/j!$.

**Proof.** Integrate over $G>-a$ using $(H_{j-1}\varphi)'=-H_j\varphi$ twice.

**Definition, order-$K$ propagation.** Retain ranks through $K$. For odd $K$ also retain the scalar harmonic component of rank $K+1$, determined by full trace. Decompose symmetric tensors as $\sum_j\operatorname{Sym}(I^{\otimes j}\otimes H_{r-2j})$ with traceless $H$. The augmented rule retains all terms with $j\ge1$ at the next rank. A trace contracts two slots by summing over their common index, and $\operatorname{Sym}$ averages over slot permutations. Apply linear transport followed by the connected expansion at each layer, discarding omitted components. Order one propagates means and total variance. Order two propagates means and covariance, using bivariate Gaussian expectations at nonlinearities.

**Propagation equations.** Write $m,C$ for the current mean and covariance. A linear layer sends them to $Wm,WCW^\top$. A coordinatewise Gaussian approximation with $\sigma_i^2=C_{ii}$ uses Hermite coefficients $a_{ij}$ of $z\mapsto\phi(m_i+\sigma_i z)$, giving
$$
m'_i=a_{i0},\qquad C'_{ik}=\sum_{j\ge1} j!a_{ij}a_{kj}(C_{ik}/(\sigma_i\sigma_k))^j.
$$
Zero-variance coordinates are deterministic. At order one the scalar trace $v$ replaces $C$ by $(v/n)I$ before the linear map. The propagated marginal variances are $(v/n)\|W_{i,:}\|^2$ and their nonlinear counterparts sum to the next trace. At order two use the full matrix. For higher orders use the connected diagram sum with the retained trace components.

**Growth and tameness.** A tensor sequence has $n^\rho$ growth if every finite $L^p$ norm of its entries is uniformly $O(n^\rho)$. Tameness requires the distinct-index power-cumulant remainder after Hermite truncation at total degree $k$ to have $n^{-(k+1)/4}$ growth, bounded growth of each matched Hermite coefficient and preservation of the input error order under changes in marginal means and variances.

**Cumulant bounds.** At fixed depth and polynomial activations with independent $N(0,2/n)$ weights,
$$
E_\theta|\kappa_r(Z^\ell)_{i_1\ldots i_r}|^2=
\begin{cases}O(n^{2-r})&\text{all multiplicities even},\\O(n^{1-r})&\text{otherwise}.\end{cases}
$$
Order-$K$ propagation gives coordinate mean squared error $O(n^{-K})$.

**Proof outline.** Wick-pair weight entries layer by layer. Each pair contributes $2/n$ and identifies row and column labels. A connected closed cumulant diagram has order at most $n$. Two copies with an odd multiplicity require a cross-pair, losing one free label. Harmonic decomposition removes the exceptional full-trace term for odd $K$. Subtracting the propagated diagrams leaves at least one input error or discarded component per term. Diagram Cauchy–Schwarz and induction give the $n^{-K/2}$ error scale. The same basic error bound holds for tame activations if every connected fully contracted diagram of layer cumulants has $O(n)$ growth.

**Width and runtime theorem.** For fixed $L$, polynomial activations and the preceding weights, if $n^{-c}\le\epsilon(n)\le1$ eventually for some constant $c$, all output means admit estimates with per-coordinate MSE $O(\epsilon^2)$ in $O(n^2/\epsilon^2)$ work. For $\epsilon^2=O(n^{-2})$ the factorized algorithm uses $O(n/\epsilon^2)$.

**Proof outline.** Choose bounded integer $K$ minimal with $n^{-K}\le\epsilon^2$. Mode-by-mode matrix multiplication costs $O(n^{K+1})$. For $K\ge3$ keep the highest rank as a sum of factored contractions of size $O(n^{K-1})$. Group diagonal slices by block multiplicities and partial trace pairings before matrix multiplication. The same retained output costs $O(n^K)$. At the boundary one can choose $K=3$. The minimality inequality gives both time bounds. The fixed-depth estimate permits constants depending on $L$.

**Depth conjecture.** The variance-normalized mean squared error at order $K$ is bounded by $c_K(L/n)^K$ with $c_K$ independent of depth and width.

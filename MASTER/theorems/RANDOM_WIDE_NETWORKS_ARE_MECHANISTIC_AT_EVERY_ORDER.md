# STATEMENT

**Theorem 22.** **(a)** For every $A\in\mathcal A^\circ_{\rm wide}$ and every integer $k\ge0$ there is an advice-free estimator for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. That is, there exists $K$ such that

$$
a_{N,m}\le K(1+\ln N)^K\frac{V_N}{N^{k+1}}
\quad\text{for all }N\ge1\text{ and }m\ge K(1+\ln N)^K N^{\lceil k/2\rceil}.
$$

The estimator and constants may depend on $A,k$, independently of $N,m$. Hence every $A\in\mathcal A^\circ_{\rm wide}$ is advice-free mechanistic at every order.

**(b)** The estimator computes a truncated Wick expansion. Let the public data $C$ be the model vectors and rows and the responses of the square model matrices to the parts of the inference vectors that the model determines, with $i$th entries $c_i$. Put $\varepsilon=N^{-1/2}$. Given $C$, the model is a function of $C$ and of independent standard Gaussian $N\times N$ matrices $G^{(1)},G^{(2)},\ldots$, one per square model matrix, independent of $C$. In real arithmetic the conditional mean of the clamped output given the model is $\operatorname{clip}_{[0,2]}(s_N)+\rho_Nf_C(G)$. Here $s_N$ is a constant, and $\rho_N=N^{-1/2}$ for a final mean and $\rho_N=1$ for a final row product. For $C$ outside an event of probability $O(N^{-k-2})$, $f_C(G)$ is, up to squared norm $\widetilde O(N^{-k-1})$, $\mathbb E[f_C(G)\mid C]$ plus boundedly many terms

$$
\varepsilon^{e+p}A_C\sum_{i_1,\ldots,i_v=1}^N\Big(\prod_{a=1}^vw_a(c_{i_a})\Big):\prod_{j=1}^eG^{(m_j)}_{i_{s_j}i_{t_j}}:,\qquad1\le e\le e_*,
$$

for a fixed $e_*$. Such a term is a multigraph. Its $v$ vertices are the summation labels, with weights $w_a$ that are fixed functions of the public data at their sites. Its $e$ edges are the Wick-ordered entries, edge $j$ joining $i_{s_j}$ to $i_{t_j}$ in $G^{(m_j)}$. The coefficient $A_C$ is computed from $C$, and $p\ge0$ counts the factors $\varepsilon$ beyond one per edge. Each vertex of degree one carries one of them, and the term has squared norm $\widetilde O(N^{-(e-v+p)})$. The estimator keeps exactly the terms with $e-v+p\le k$. Once Wick products are expanded into ordinary products, every connected component of a kept term has cycle rank at most $k+1$. All kept terms together contract in $O(N^{2+\lceil k/2\rceil})$ operations on numbers of polylogarithmic length for $k\ge1$. At $k=0$ the kept terms sum to zero, and the estimator computes only $\mathbb E[f_C(G)\mid C]$, at cost $\widetilde O(N^2)$, or $\widetilde O(N)$ when no square product is live.

# PROOF

Fix $A$ and $k$; constants may depend on both. Write $\varepsilon=N^{-1/2}$ and $L=1+\ln N$. A tilde on $O$ hides a fixed power of $L$, and an error is negligible if it is $O(N^{-q})$ for every fixed $q$. A function $g$ on some $\mathbb R^j$ is tame if $|g(x)|\le K_0(1+|x|)^{K_0}$ and $|g(x)-g(x')|\le K_0(1+|x|+|x'|)^{K_0}|x-x'|$ for a fixed $K_0$. For $N$-vectors and arrays of them put $[u,v]=u^\top v/N$, and let $\Pi_U$ project orthogonally onto the column span of $U$. Until the section on transfer, draws are real Gaussians, arithmetic is exact and $S$ is clamped to $[0,2]$. Admissibility and regularity are used only in the first paragraph below and from the section on the noise scale on.

## Normalisation

No inference instruction reads a scalar, so the output $S$ is the only live scalar. It is neither a scalar draw nor formed from coefficients alone: the pruned process would then have size polynomial in $b$, against $N\le K_A(t_T+t_I)$. After dead instructions are removed, inference draws Gaussian vectors and matrices and applies entrywise sums, products and maxima with rational coefficients, square products $\bar Mu,\bar M^\top u$ and one final reduction. A transposed row needs a scalar operand, so a row $a$ is read only by a final product $\bar au$, and $u$ does not depend on $a$. Hence $S=N^{-1}\sum_io_i$ or $S=\varepsilon\sum_io_i$ for a coordinatewise summand $o$, with $o_i=a_iu_i$ in the second case. With $\bar o=\mathbb E_0o$ defined below put

$$
T=\varepsilon\sum_{i=1}^N(o_i-\bar o),\qquad S=s_N+\rho_NT,\qquad(\rho_N,s_N)=\begin{cases}(\varepsilon,\bar o)&\text{mean},\\(1,0)&\text{row}.\end{cases}\tag{1}
$$

For a row $\bar o=0$, since $a$ is independent of $u$. With $\operatorname{clip}$ to $[0,2]$ the clamped output is $\operatorname{clip}(s_N)+\rho_NF$, where

$$
F=\psi_N(T),\qquad\psi_N(x)=\big(\operatorname{clip}(s_N+\rho_Nx)-\operatorname{clip}(s_N)\big)/\rho_N.\tag{2}
$$

$\psi_N$ is nondecreasing and $1$-Lipschitz, vanishes at $0$ and is at most $2\sqrt N$ in absolute value.

## Public and private queries

Use one reference site with two lists of independent standard normals. The public list $c$ starts with the entries of the model vectors and model row, the private list $z$ with those of the fresh vectors and fresh row, and each gains one normal per retained response below. Write $\mathbb E_0$ for this reference law and $Pf(c)=\mathbb E_0[f\mid c]$. At site $i$ of the actual computation the lists take values $c_i,z_i$, not necessarily independent across sites. Every vector of the program is $f(c_i,z_i)$ at site $i$ for a fixed function $f$ independent of $N$, called a field, built from the basic normals by rational constants, sums, products, maxima and $P$. At fixed $c$ a field is continuous and piecewise polynomial in the private variables, on pieces cut out by finitely many polynomial signs, with coefficients polynomial in $c$ and in finitely many values of $P$.

Process the matrix calls in program order, keeping separate lists of input functions for each matrix and orientation.
- For a model matrix and input $f$, split $f=Pf+(f-Pf)$. Gram–Schmidt $Pf$ against the earlier public inputs and $f-Pf$ against the earlier private inputs of this matrix and orientation, in the inner product $\mathbb E_0fg$, and retain each nonzero normalised remainder.
- For a fresh matrix keep one private list and Gram–Schmidt all of $f$ against it, with no centring.

Inputs of one orientation are orthonormal, and every private input $h$ of a model matrix has $Ph=0$. A remainder of zero norm vanishes identically, as fields are continuous of polynomial growth, $P$ preserves this and the reference law has full support. By induction through products, maxima and Gaussian integration, fields are tame. So $f$ is identically a combination of retained inputs, and its response is the same combination of their responses, at every width and realisation.

For a newly retained input $h_j$ write its actual response in the requested orientation as

$$
r_j+y_j,\qquad r_j=\sum_{j'}h_{j'}\,\mathbb E_0(h_jy_{j'}),\tag{3}
$$

summing over the earlier retained inputs $h_{j'}$ of the same matrix and list type in the opposite orientation, with responses $r_{j'}+y_{j'}$. In the reference law $y_j$ is a new standard normal, appended to $c$ for a public input and to $z$ otherwise; in the computation (3) defines $y_j$. Public inputs and responses are functions of $c$ and private functions ignore later public variables, so all public queries can be made first. This keeps (3): public opposite responses have zero inner product with private inputs and conversely, and $\mathbb E_0(h_jr_{j'})=0$ for earlier opposite queries. For a model matrix a private $h_j$ and its response $r_j+y_j$ have $P$-mean zero. Put $\bar o=\mathbb E_0o$ in (1). The public data are $C=(c_i)_{i\le N}$.

## Gaussian blocks

Let $\bar M$ have independent $\mathcal N(0,1/N)$ entries, forward inputs $U$ with answers $Y=\bar MU$ and transpose inputs $V$ with answers $Y'=\bar M^\top V$. Conditionally on these,

$$
\bar M=H+\varepsilon(I-\Pi_V)G(I-\Pi_U),\qquad H=Y(U^\top U)^{-1}U^\top+V(V^\top V)^{-1}Y'^\top(I-\Pi_U),\tag{4}
$$

with $G$ an independent standard Gaussian matrix. This is the conditioning formula in the proof of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]]: the blocks $\bar M\Pi_U$ and $\Pi_V\bar M(I-\Pi_U)$ are observed and the rest is independent. Each input is fixed given the past, so (4) holds for adaptive, interleaved queries. Under linear dependence use the actual span.

Condition on $C$. By (4) with its public inputs $U_0,V_0$, each square model matrix is $H+\varepsilon(I-\Pi_{V_0})G(I-\Pi_{U_0})$. Fill the unobserved blocks of $G$ with independent normals. The $G$ of different model matrices are then independent standard Gaussian matrices independent of $C$, and the model is a function of $(C,G)$. So $f_C(G)=\mathbb E[F\mid C,G]$, an average over fresh draws, is the normalised conditional mean of the output given the model.

## Two runs

To compare $f_C(G)$ with $f_C(tG+sG')$ for $t^2+s^2=1$ and either sign of $s$, run two copies with independent fresh draws.
- Give each model matrix with a private query two independent full Gaussian matrices $G,G'$. Copy one uses $G$ in (4) and copy two uses $tG+sG'$. Fresh matrices stay separate.
- Run the private queries of copy one, then those of copy two.
- At each private query of a model matrix observe both residual matrices on the same projected input. Copy one uses the basis $(G,G')$ and copy two the basis $(tG+sG',-sG+tG')$.
- The first response is active: add $Hh$ to it and subtract $r$ as in (3). The second is auxiliary: it gets neither and never enters a program input.
- Append both new $y$ as independent normals in the reference law, and rotate stored residual answers into the current basis at later queries.

A single run has one residual matrix and no auxiliary responses.

For the current matrix and orientation let $U_0,V_0$ be the same-side and opposite public inputs and $H$ the public mean of (4), transposed as needed; for a fresh matrix all three are empty. Put $X=(I-\Pi_{U_0})h$. Let $U,V$ be the earlier private inputs on the two sides, from both copies for a shared matrix, projected off $U_0$ and $V_0$, and $R_U,R_V$ their residual answers in the current component; an active one is $y+r-Hh$. These lists are taken before the current query, for both components of a reveal. Let $B$ list $V_0$ and the earlier unprojected opposite private inputs. With

$$
a=[U,U]^{-1}[U,X],\qquad X^\circ=X-Ua,\qquad\vartheta=[X^\circ,X^\circ],
$$

each component of the new response has the conditional law

$$
y=d+\sqrt\vartheta\,(I-\Pi_B)\xi,\quad\xi\sim\mathcal N(0,I_N),\qquad d=b_0-r+R_Ua+V[V,V]^{-1}[R_V,X^\circ].\tag{5}
$$

Here $b_0=Hh$ for the active component and $b_0=r=0$ for the auxiliary one. Indeed the residual $\tilde G=\varepsilon(I-\Pi_{V_0})G(I-\Pi_{U_0})$ of a component is observed as $\tilde GU=R_U$ and $\tilde G^\top V=R_V$; apply (4) to it at $X$, using $\tilde Gh=\tilde GX$ and $\operatorname{span}(V_0,V)=\operatorname{span}B$. The two components are independent Gaussian matrices observed on the same inputs, so their noises are conditionally independent. Nothing is divided by $1-t^2$.

**Population values.** Replace every empirical product $[f,g]$ by $\mathbb E_0fg$. The public and private inputs of each side of a model matrix, from both copies, are then orthonormal: across copies because the private variables of the copies are independent and centred given $c$, and within a fresh matrix by construction. So $a=0$, $\vartheta=1$, and $Hh$ has vanishing coefficients for a private $h$. For an active query the opposite term becomes $\sum_{j'}h_{j'}\mathbb E_0(hy_{j'})=r$ by (3) within the copy, as auxiliary responses are independent of $h$ and cross-copy products vanish by conditional centring. For an auxiliary query it is $0$. The public generation is the same calculation on its own list. Expanding $V$ into unprojected inputs and public columns, $d$ is a combination of a fixed list of earlier fields whose coefficients vanish at population values. These coefficients and $\vartheta$ are rational in empirical products, with denominators bounded away from zero near population values. The rotation enters only through stored answers, and the products needed before rotating form a list independent of $(t,s)$.

## Concentration

Let

$$
m_C(g)=\varepsilon\sum_i\big(Pg(c_i)-\mathbb E_0g\big),\qquad\Sigma_C(g)=\varepsilon\sum_i\big(g(c_i,z_i)-Pg(c_i)\big),
$$

and $\delta_C(f,g)=m_C(fg)+\Sigma_C(fg)$, so that the empirical mean of $fg$ is $\mathbb E_0(fg)+\varepsilon\delta_C(f,g)$. The $m_C(g)$ are the public deviations. In two runs $z$ holds both copies' private variables and the auxiliary responses, and $P$ averages all of them.

**Concentration.** Fix a finite list of tame functions and $q>0$. Outside a public event of probability $O(N^{-q})$, the public coordinates and the $m_C(g)$ are $O(\sqrt L)$, and the $m_C(g)$ are tight. On a suitable such good public set, conditionally, the private coordinates and the $\Sigma_C(g)$ are $O(\sqrt L)$ outside probability $O(N^{-q})$, uniformly in the rotation.

For independent reference rows, truncate the basic normals at a large multiple of $\sqrt L$. The summands are then bounded by a power of $L$ with total variance $O(N)$. Bernstein's inequality at a large multiple of $\sqrt{NL}$ bounds the sums, the truncation costs an arbitrarily small power of $N$, and second moments give tightness. Given $C$ the same argument uses a bounded empirical average of a high power of $1+|c_i|$.

Now couple (5) to its innovations $\xi$, starting with the public generation. Inductively each response at site $i$ differs from its innovation by at most $K_1\varepsilon\sqrt L(1+|\Xi_i|)^{K_1}$, where $\Xi_i$ lists all innovations at site $i$. This bound for earlier fields changes every needed empirical product by $O(\varepsilon\sqrt L)$, using a bounded average of a higher power. So Gram inverses are bounded, and $\vartheta-1$ and the coefficients of $d$ are $O(\varepsilon\sqrt L)$. By conditional Gaussianity so are the coefficients of $\Pi_B\xi$. This closes the induction with a larger exponent and transfers the bounds to all tame tests. With $O_P(1)$ in place of $O(\sqrt L)$ the same coupling gives tightness. Repeat for the private part given $C$, using the public bounds. There are finitely many stages and the rotation coefficients are at most one.

A good public set may require these bounds for any indicated finite list, with any failure exponent. Membership is never tested.

## Site sums

Fix $C$ and let the private rows be independent reference rows. Collect the following tame functions.
1. $o$ in each run and every local product needed in (5), with public projections and rotations expanded into scalar coefficients and unprojected columns.
2. For each new response field $y$, the products $yl$ with the earlier fields $l$ in $B$ and in the representation of $d$, and $(y^2-1)/\sqrt2$.
3. The products of earlier fields needed for their Gram matrices, and all pairwise products of the unprojected input and response columns of each matrix.

They are fields, so at fixed $c$ they are piecewise polynomial in the private variables, with the values of $P$ as continuous public parameters. None depends on the rotation.

Centre them by $P$, take an $\mathbb E_0$-orthonormal basis $g_1,\ldots,g_{n_0}$ of their span, adding functions in time order, and put $\Sigma=(\Sigma_C(g_j))_{j\le n_0}$. Linear relations hold pointwise by continuity. For a response first take the orthonormal block

$$
yl_1,\ldots,yl_{n_1},\qquad(y^2-1)/\sqrt2.\tag{6}
$$

Here $l_1,\ldots,l_{n_1}$ is an $\mathbb E_0$-orthonormal basis of the span of the columns of $B$ and the earlier coefficient fields of $d$, starting with the columns of $B$, which are orthonormal in population. These functions are $P$-centred and orthogonal to everything earlier, because $y$ is a new independent normal. Complete each stage by Gram–Schmidt.

In two runs the cross products pair private inputs, private responses or auxiliary responses of different copies, each with zero $P$-mean. Keep public factors with their own copy and list these individual products before taking combinations. The single-copy subspaces, the cross-copy subspace and the terms linear in an auxiliary normal are then mutually orthogonal, and (6) respects this splitting.

## Site expansion

A mark is a factor $u(c_i,z_i)$ at a specified site $i$, from a fixed tame list. Allow a bounded number of marks, possibly at equal sites. All bounds are uniform in the sites.

**Site expansion.** Fix $q,K_2$ and a good $C$. Consider tests supported in $|\Sigma|\le K_2\sqrt L$ with supremum and Lipschitz norms at most $N^{K_2}$. On them, up to $O(N^{-q})$, the law of $\Sigma$ weighted by the product of the marks equals

$$
\phi_{n_0}(\Sigma)\sum_{j=0}^J\varepsilon^jQ_j(\Sigma)\,d\Sigma.\tag{7}
$$

Here $\phi_{n_0}$ is the standard Gaussian density, $J$ depends on $q$, and the polynomials $Q_j$ have bounded degree and $\widetilde O(1)$ coefficients.
- The coefficients are built from empirical averages of conditional moments and their normalised deviations from population values.
- Their dependence on the marked sites is a sum over partitions of the marks. Each block forces its sites to be equal and contributes a local function of $c_i$ at its site. There is no inequality between blocks.
- A singleton block of a mark with $Pu=0$ costs at least one factor $\varepsilon$, additively over such singletons.
- At $j=0$ the weight is the reference moment of the marks given $C$, with equal sites respected.

Put $g=(g_1,\ldots,g_{n_0})$ and $\chi_i(\omega)=\mathbb E_0[e^{\mathrm i\omega^\top g(c_i,z)}\mid c_i]$.

*High frequencies.* For each unit $\theta$, $\theta^\top g(c,\cdot)$ is $P$-centred with unit norm, so by continuity it is nonconstant on an open set of $c$. There choose $c$ off the nowhere dense boundaries of the sets where a branch polynomial vanishes identically in $z$. Some private partial derivative of $\theta^\top g$ is nonzero at an interior point of a piece; otherwise restriction to generic lines would make the continuous piecewise polynomial constant. On a product box this derivative is bounded below and the next one is bounded, uniformly for nearby $\theta$ and public arguments. A smooth nonnegative subdensity of the Gaussian on the private box has fixed mass, and one integration by parts makes its Fourier transform $O(1/|\omega|)$ in such directions. On compact frequency annuli the same mass gives $|\chi_i(\omega)|$ a strict gap below $1$, by continuity and nonconstancy. Finitely many directions cover the sphere, and by concentration on a Lipschitz bump each public box holds a fixed fraction of the sites. Hence for each fixed $\omega_0>0$ some $K_3$ gives $\prod_i|\chi_i(\omega)|\le e^{-N/K_3}$ on $|\omega|\ge\omega_0$, also after dropping boundedly many sites.

*Low frequencies.* Expanding $|\chi_i|^2$ with an independent copy gives the decrease $\omega^\top\operatorname{Cov}_0(g(c_i,\cdot))\omega$, with remainder $O(|\omega|^3)$ times a local third moment. The covariances average to $I+O(\varepsilon\sqrt L)$ and the third moments to $O(1)$. So $1+x\le e^x$ gives $\prod_i|\chi_i(\omega)|\le e^{-N|\omega|^2/K_3}$ on $|\omega|\le\omega_0$ for a small fixed $\omega_0$. Dropping boundedly many sites changes these sums by $\widetilde O(1)$, and marked factors there cost a power of $L$.

*Expansion.* Put $\omega=\varepsilon\tau$. On $|\tau|\le K_4\sqrt L$ every $\chi_i$ is near one, and

$$
\sum_i\log\chi_i(\varepsilon\tau)=-\tfrac12|\tau|^2-\tfrac\varepsilon2\tau^\top M_C\tau+\sum_{n=3}^{J'}\frac{\varepsilon^{n-2}}{n!}\frac1N\sum_i\kappa_{n,i}(\mathrm i\tau^\top g)+\widetilde O(\varepsilon^{J'-1}).\tag{8}
$$

Here $M_C=\varepsilon^{-1}(N^{-1}\sum_i\operatorname{Cov}_0(g(c_i,\cdot))-I)$ and $\kappa_{n,i}$ is the $n$th cumulant at site $i$. Remainders follow from absolute moments and Taylor's formula. Exponentiate the terms after the first by finite series. For the marks, tilt row $i$ by $e^{\mathrm i\omega^\top g}/\chi_i(\omega)$. Under this complex product measure the moment of the marks is a sum over partitions of products of joint cumulants, by the formal logarithm of the moment generating series in nilpotent variables. A block vanishes unless its sites coincide, by independence. Otherwise it is a local Taylor series in $\varepsilon\tau$, and a singleton has constant term $Pu(c_i)$. Nothing forces distinct blocks to have distinct sites.

*Inversion.* Convolve with a centred Gaussian of standard deviation $N^{-K_5}$, at cost $\widetilde O(N^{K_2-K_5})$ on the tests; the convolved law has an integrable Fourier transform. Beyond $|\tau|=K_4\sqrt L$ the two bounds above give an arbitrarily small power of $N$ in $L^1$ for large $K_4$, as the Gaussian cutoff has integral $O(N^{n_0K_5})$. On the inner ball drop the smoothing at small cost, choosing $K_5$ first, and take $J'$ and the series order large. Inverting a polynomial times $e^{-|\tau|^2/2}$ gives a polynomial times $\phi_{n_0}$. Lower-order coefficients stabilise as the truncation orders grow.

## Change of measure

For a response block (6) put

$$
\Lambda=[B,B],\qquad u=\varepsilon B^\top y,\qquad w=\varepsilon B^\top d,\qquad P_B^\perp=I-\Pi_B,\qquad\zeta=\varepsilon(\|y\|^2-N)/\sqrt2.
$$

Then $u$ is the first $|B|$ coordinates of the block in $\Sigma$ and $\zeta$ its last. As $B^\top(I-\Pi_B)=0$, (5) forces $u=w$. Temporarily add $\varepsilon B\Lambda^{-1}\sigma\eta$ to (5), with $\eta$ an independent $|B|$-dimensional standard normal and $\sigma=N^{-K_6}$, and run (5) on the perturbed past. This recursion has a density. Decomposing along $B$ and its complement, where the reference variance is $1$ and the new one is $\vartheta$, its likelihood ratio given the past to the reference response $y\sim\mathcal N(0,I_N)$ is

$$
\frac{\phi_{\sigma^2I}(u-w)}{\phi_\Lambda(u)}\exp\Big\{-\frac{N-|B|}2\log\vartheta+\frac{1-\vartheta^{-1}}2\big(N+\sqrt{2N}\,\zeta-u^\top\Lambda^{-1}u\big)+\vartheta^{-1}\big(\langle P_B^\perp d,y\rangle-\tfrac12\|P_B^\perp d\|^2\big)\Big\}.\tag{9}
$$

Here $\phi_\Lambda$ is the centred Gaussian density with covariance $\Lambda$, and the first factor is $1$ if $B$ is empty. Every entry of (9) is a function of $\Sigma$ and public data, since $\|P_B^\perp y\|^2=\|y\|^2-u^\top\Lambda^{-1}u$ and $\langle l,y\rangle=\sqrt N\,\Sigma_C(yl)$ for the coefficient fields $l$ of $d$.

## Expansion

**Expansion.** Fix $J$. Given a good $C$, each of the following has an expansion $\sum_{j\le J}\varepsilon^j\beta_j$ with error $\widetilde O(\varepsilon^{J+1})$: in one run, the expectations of $F$, of $F^2$, and of $F$ times a fixed product of marks and of factors rational in listed empirical products, with denominators bounded away from zero near population values and the factors cut off outside that neighbourhood; in two runs, the expectation of $F_1F_2$. Moreover:
1. Marked terms keep the partition and singleton rules of (7). All coefficients are $\widetilde O(1)$ and are computed by finite polynomial operations and Gaussian expectations of a polynomial times $\psi_N$ of an affine form, or the two-copy analogue.
2. In two runs each $\beta_j$ is a polynomial in $(t,s)$ of bounded degree, and the error is uniform on $t^2+s^2=1$.
3. At order $0$ and without marks, $T$ has the law of $\mu_C+\lambda Z$, with $Z$ standard normal, $\mu_C$ linear in the public deviations and $\lambda\ge0$ a constant. In two runs the copies of $T$ are independent, each with this law.

The terms keep $\psi_N$ itself, which varies with $N$.

*Localisation.* Insert a Lipschitz cutoff equal to $1$ on $|\Sigma|\le K_7\sqrt L$ and $0$ beyond $2K_7\sqrt L$; by concentration this costs less than any power of $N$ for large $K_7$. Marks have polynomial moments everywhere, since responses are matrix products minus the corrections (3), polynomially bounded at fixed depth, and given a good $C$ by (4). On the support all Gram matrices to be inverted are near $I$, as past products are coordinates of $\Sigma$. In the perturbed recursion use independent normals wherever an inverse is unsafe, which never happens inside the support. Couple the perturbed and exact recursions through the same $\xi$. Outside an event of arbitrarily small polynomial probability all innovations are $O(\sqrt L)$ and the exact path stays in the inner window. There the maps in (5) and the marks are Lipschitz with polynomial constants, so induction bounds the perturbation by $N^{O(1)}\sigma$, and the fallback has polynomial moments. So for large $K_6$ the perturbation costs an arbitrarily small power of $N$. Perturbed answers need not be consistent matrix responses.

On the window $\vartheta-1$, $\Lambda-I$ and the coefficients of $d$ are $O(\varepsilon\sqrt L)$. The exponent in (9) is $O(L)$, since its two terms of order $N(\vartheta-1)$ cancel and $\langle l,y\rangle=O(\sqrt{NL})$. So all likelihood factors, the narrow kernels included, and their first derivatives are at most a fixed power of $N$. The actual expectation is thus the reference expectation of a test with polynomial norms, Lipschitz because $\psi_N$ is. Apply (7) to it with enough precision, before discarding any term of (9).

*Leading likelihood.* With the basis $l=(l_1,\ldots,l_{n_1})$ of (6) as a row of fields write

$$
d=\varepsilon lD+O_{\rm coef}(\varepsilon^2L),\qquad\vartheta=1+\varepsilon\vartheta_1+O(\varepsilon^2L).
$$

By the population cancellations, $D$ and $\vartheta_1$ are linear in the earlier normalised sums and public deviations and polynomial in the rotation entries. Split $D=(D_\parallel,D_\perp)$ after $|B|$ entries and call the other linear scores of the block $u'$. Since $[l,l]=I+O(\varepsilon\sqrt L)$, $w=D_\parallel+\widetilde O(\varepsilon)$, and to order zero the exponent in (9) is

$$
D_\perp^\top u'-\tfrac12|D_\perp|^2+\vartheta_1\zeta/\sqrt2-\vartheta_1^2/4.\tag{10}
$$

Projection off $B$ gives the first two terms. The last two come from $-\frac N2(\log\vartheta-1+\vartheta^{-1})=-\frac N4(\vartheta-1)^2+O(N|\vartheta-1|^3)$ and $\frac12(1-\vartheta^{-1})\sqrt{2N}\zeta$. Higher coefficients are polynomials in the sums, the public deviations and the rotation entries, since Gram inverses expand around $I$. The powers $N=\varepsilon^{-2}$ in (9) cost two extra Taylor orders. After any fixed order the remainder on the window is the next power of $\varepsilon$ times a power of $L$.

*Integration on the constraints.* Do not expand the narrow kernels. Substitute successively $u=w(\text{past})+\sigma\eta$ in the integral against (7). The map is triangular with Jacobian $\sigma^{|B|}$ per block, which cancels the normalisation of the kernel and leaves a standard Gaussian $\eta$. The factor of $\phi_{n_0}$ in $u$ divided by $\phi_\Lambda(u)$ is $1+\widetilde O(\varepsilon)$, with the same kind of expansion. Then let $\sigma\to0$. After truncating $|\eta|$ at a large multiple of $\sqrt L$, the integrand is at most a fixed power of $N$ on a domain of volume a power of $L$. The substitution maps are polynomially Lipschitz on a slightly larger window, and induction over blocks bounds the distance of substituted arguments by $N^{O(1)}\sigma$ whenever one of them lies in the support; this covers the cutoff and $\psi_N$. Choose $K_6$ large, and the order of (7) last, as its extra terms cost only powers of $L$. At $\sigma=0$ the constrained coordinates are $u=w$, with leading value $D_\parallel$, and smooth factors become composed finite series. The kink of $\psi_N$ is never expanded, as follows.

*Linear constraints.* For an earlier unprojected opposite private input $h_j$ in one run the constraint reads

$$
\varepsilon h_j^\top(y+r)=\varepsilon(y_j+r_j)^\top h,\tag{11}
$$

the identity $h_j^\top(\bar Mh)=(\bar M^\top h_j)^\top h$. For a public opposite query use its public response on the right. Both sides are normalised sums of local fields whose population constants cancel by (3). So (11) is affine in $\Sigma$, with a population linear part and a public constant.

In two runs, residuals from the other copy are rotated, which brings in empirical projection coefficients through $H$. The active equations (11) and the active public equations still hold within each copy. Once the earlier equations hold, the part $R_Ua$ of (5) has its opposite products fixed by earlier consistency, the part from $X^\circ$ has products $R_V^\top X^\circ$ by (5), and the residual has zero product with public columns. Conversely these products determine the constrained coordinates. Induct, including the auxiliary components.

This holds on the whole integration domain, also at points with no realising rows. Give each product of local fields its bracket $\mathbb E_0(fg)+\varepsilon\delta_C(f,g)$, computed from $\Sigma$, with public brackets from the actual public data. This is a symmetric bilinear pairing on the needed spans that respects every linear identity, and the projections in (5) use only this pairing and inverses on input spans. In the current component the earlier equations give $[V,R_U]=[R_V,U]$ and zero public products of residuals, so

$$
[V,R_Ua+V[V,V]^{-1}[R_V,X^\circ]]=[R_V,U]a+[R_V,X^\circ]=[R_V,X].
$$

By linearity this survives rotating the components. Reinstating the public block gives (11) in the active copy, since the pairing with $H$ and $H^\top$ agrees by the formula for $H$.

So in one run every constrained coordinate is exactly affine in the earlier single-copy sums. Every single-copy statistic, including $T$, lies in the single-copy part of the basis: insert single-copy functions as they become available, separately from mixed products. A product of centred private factors from both copies is orthogonal to all single-copy functions. Terms linear in an auxiliary normal are orthogonal to active functions, purely auxiliary quadratics are centred, and fresh matrices act within one copy. This covers the Gram matrices of the coefficient fields, which for a shared matrix are public or combinations of centred model inputs, responses and auxiliary normals. Hence the cross and auxiliary substitutions never change the argument of $\psi_N$, which is kept exactly.

*Gaussian integration.* After the substitutions, (10) times the standard densities of the free scores gives normal densities with means $D_\perp$ and $\vartheta_1/\sqrt2$ and identity covariance; other free coordinates keep standard densities. Equivalently, in time order and to leading order,

$$
u=D_\parallel,\qquad u'=D_\perp+\xi',\qquad\zeta=\vartheta_1/\sqrt2+\xi_0,\tag{12}
$$

with independent standard normals $\xi',\xi_0$, and one for every other free coordinate. Higher corrections to constrained coordinates enter as polynomials in the smooth factors. This is a triangular linear Gaussian construction with bounded coefficients, polynomial in $(t,s)$, and shifts $O(\sqrt L)$ from $C$. Exponentiating the logarithmic corrections gives a polynomial series with relative remainder $\widetilde O(\varepsilon^{J+1})$ after order $J$. The leading measure has mass one, so the higher terms of (7) can now be dropped.

The exact constrained sums differ from the leading ones by $\widetilde O(\varepsilon)$ on the window, starting from either side. Take the cutoff radius large compared with the linear amplification in (12) and the public deviations. The region where the cutoff is not one then has arbitrarily small polynomial mass under (12), even with polynomial weights, by Gaussian tails of the finitely many innovations. So term integrals extend to the whole free space. The public deviations needed for the leading shifts are fixed first, and then only finitely many further moment bounds are needed for (7).

*Decoupling.* The shifts of the active single-copy scores in (12) are those of a single run. Write dots for $\varepsilon$-coefficients and superscript $0$ for population values. Take an active query of copy two on a shared matrix. In (5) let $U^0,V^0$ be the earlier unprojected private input lists and $R_U^0,R_V^0$ the rotated answers at population values. Put $\gamma=\mathbb E_0((R_V^0)^\top h)$, whose entries vanish on copy one and give (3) on copy two. Public projections of private inputs start at order $\varepsilon$, so differentiating (5) gives $\dot\vartheta=\delta_C(h,h)$, $\dot a=\delta_C(U^0,h)$ and

$$
\dot d=\dot b_0+R_U^0\dot a+\dot V\gamma+V^0\big(\delta_C(R_V^0,h)+\mathbb E_0(\dot R_V^\top h+(R_V^0)^\top\dot X^\circ)-\delta_C(V^0,V^0)\gamma\big),
$$

with $\delta_C$ applied entrywise to lists. Here $\dot X^\circ$ is the first-order public subtraction from $h$ minus $U^0\dot a$. An expectation with a dotted field pairs its local fields with the other factor and keeps the summary coefficients fixed. Terms such as $\mathbb E_0((V^0)^\top\dot V)$ vanish because $\dot V$ uses only public columns.
- Fields in the span of copy one's centred inputs and responses are orthogonal in population to all copy-two and public fields.
- Among copy-two coefficients, $\dot V\gamma$ uses only copy two's columns, and so do copy two's rows of $\delta_C(V^0,V^0)\gamma$.
- The copy-one part of $U^0\dot a$ has zero population product with each copy-two response.
- The corrections $\dot R_V$ from $H$ are public, hence orthogonal to $h$, and $\dot b_0$ is unchanged.

So the projection of $\dot d$ on copy two's active and public coefficient fields is the single-run shift. The single-run basis may use the same enlarged set of own-copy fields, with zero shifts on the extra directions. Copy one and fresh matrices follow from (5) directly, and same-copy constraints are (11).

Thus the active parts of (12) use disjoint standard normals given the public data and do not depend on $(t,s)$. Every other leading coordinate is affine in independent normals with coefficients polynomial in $(t,s)$. The factors $\psi_N(T_1),\psi_N(T_2)$ use only the active parts, so integrating the remaining polynomial factors leaves a polynomial in $(t,s)$ of bounded degree. The likelihood and the substitutions carry no marked sites, so the partition rules of (7) survive. This proves the three assertions. In part 3, $T=m_C(o)+\Sigma_C(o)$ is a public constant plus a population linear functional of $\Sigma$. Composed with (11) and (12) it gives $\mu_C$ linear in the public deviations and $\lambda$ a population constant.

## Transfer

Couple each Gaussian draw of $A[N]$, model and fresh, to a real standard normal by the quantile coupling in the proof of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Outside tails of probability $O(2^{-b})$ per draw the coupled values differ by $O(2^{-b})$, and a union bound covers the $O(N^2)$ draws. On polynomial boxes, fixed-depth sums, products, maxima and reductions amplify errors by $N^{O(1)}$, without saturation for large $N$. Rounding costs $N^{O(1)}2^{-b}$ by [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]], and the clamp endpoints differ by $2^{-b}$. So the output of $A[N]$ and the real clamped output differ negligibly in $L^2$. The circuit reads the model only through its wired bits, so conditioning on $W$ is conditioning on all model draws. The noise is half the mean squared difference of two fresh runs sharing the model, so $V_N$ differs negligibly from the real noise $V_N^{\mathbb R}=\rho_N^2\,\mathbb E\operatorname{Var}(F\mid C,G)$. By Jensen over the fresh draws, $\mu_N(W)$ differs negligibly in $L^2$ from the real conditional mean $\operatorname{clip}(s_N)+\rho_Nf_C(G)$.

## The noise scale

*Dichotomy.* In one run the constraints (11) are exactly affine in the past with population linear parts, and by (12) the free standard normals map onto the free coordinates by a triangular map with unit diagonal. Eliminate the constrained coordinates in time order. On the affine space cut out by (11) for a given $C$, $T$ is then a public constant plus a fixed linear functional of the free coordinates. $\lambda$ is the norm of that functional composed with the unit triangular map, which annihilates no nonzero vector. So if $\lambda=0$, $T$ is constant on the affine space of (11) for each $C$. The coordinate identities and (11) hold at every realisation, so $T$, and with it the real output, is then a function of $C$, hence of the model, at every width.

*Variance identity.* Apply the expansion with $J=0$ to $F^2$ in one run and to $F_1F_2$ at $t=1$. There both copies use the same model, so $\mathbb E[F_1F_2\mid C]=\mathbb E[f_C(G)^2\mid C]$. By part 3, on good $C$,

$$
\mathbb E[\operatorname{Var}(F\mid C,G)\mid C]=\operatorname{Var}_Z\psi_N(\mu_C+\lambda Z)+\widetilde O(\varepsilon).
$$

*Lower bound.* Suppose $\lambda>0$ and $s_N\in[0,2]$. As $\rho_N\le1$, $\psi_N$ has slope one on $[0,1]$ or on $[-1,0]$. For $|\mu|\le K_8$ the law of $\mu+\lambda Z$ gives fixed positive mass to two separated subintervals there, so $\operatorname{Var}_Z\psi_N(\mu+\lambda Z)$ is at least a positive constant. By tightness $|\mu_C|\le K_8$ with probability at least $\frac12$ for a suitable $K_8$. Average over $C$, using $\operatorname{Var}(F\mid C,G)\ge0$ elsewhere, and apply the transfer. This gives $V_N\ge\rho_N^2/K_9$ for all large $N$.

*Regularity.* If $\lambda=0$ the real noise vanishes. If $S$ is a mean with $\bar o\notin[0,2]$, concentration puts $S$ within $\widetilde O(\varepsilon)$ of $\bar o$ outside a negligible event, where the clamped output is constant. In both cases the transfer makes $V_N$ negligible, which [[REGULAR|regularity]] excludes. Hence $\lambda>0$ and $s_N\in[0,2]$. As $V_N>0$ for the remaining $N$, $V_N\ge\rho_N^2/K$ for all $N$.

## Hermite tail

Let $f_{C,j}$ be the component of $f_C$ of total degree $j$ in the multivariate Hermite polynomials of the entries of $G$. For $0\le t\le1$ and $s=\pm\sqrt{1-t^2}$,

$$
\mathcal K_C(t)=\mathbb E_{G,G'}f_C(G)f_C(tG+sG')=\sum_{j\ge0}\|f_{C,j}\|^2t^j.\tag{13}
$$

Indeed $\mathbb E[e^{\langle y,tG+sG'\rangle-|y|^2/2}\mid G]=e^{\langle ty,G\rangle-t^2|y|^2/2}$. Comparing coefficients, Wick products of degree $j$ are eigenfunctions of $f\mapsto\mathbb E[f(tG+sG')\mid G]$ with eigenvalue $t^j$, and (13) follows by $L^2$ approximation. Polynomials are complete: a function orthogonal to all of them has zero Gaussian-weighted Fourier transform, which is entire by the exponential moment bound. At $t=1$ the series converges by Parseval.

The two-run expectation $\mathbb E[F_1F_2\mid C]$ equals $\mathcal K_C(t)$. By the expansion with $J=2k+1$ it is within $\widetilde O(N^{-k-1})$ of a polynomial in $(t,s)$, uniformly in $t$. Averaging the two signs of $s$ and putting $s^2=1-t^2$ leaves a polynomial in $t$ of degree at most a fixed $e_*$.

**Positivity lemma.** Let $\mathcal D$ be the divided difference of order $e_*+1$ at fixed nodes $1=t_0>t_1>\cdots>t_{e_*+1}\ge0$. It annihilates polynomials of degree at most $e_*$ and maps $(1-xt)^{-1}$ to $x^{e_*+1}/\prod_i(1-xt_i)$. So $\mathcal D[t^j]$ is the sum of all monomials of degree $j-e_*-1$ in the nodes, at least $t_0^{j-e_*-1}=1$ for $j>e_*$. As $\mathcal D$ is a fixed combination of values and $\|f_{C,j}\|^2\ge0$, on good $C$

$$
\sum_{j>e_*}\|f_{C,j}\|^2\le\mathcal D[\mathcal K_C]=\widetilde O(N^{-k-1}).\tag{14}
$$

This bounds all high degrees without smoothness of $f_C$. The degree $e_*$ is fixed before any marked expansion.

## Coefficients

For an ordered list $\alpha=(\alpha_1,\ldots,\alpha_e)$ of entries, each a matrix with a row and a column index, let $:G_\alpha:$ be the Wick product, the derivative of $e^{\langle x,G\rangle-|x|^2/2}$ in the listed coordinates at $x=0$. Then

$$
f_{C,e}(G)=\frac1{e!}\sum_\alpha M_\alpha:G_\alpha:,\qquad M_\alpha=\mathbb E[F:G_\alpha:\mid C].\tag{15}
$$

Since $\mathbb E:G_\alpha::G_\beta:$ counts the permutations taking $\alpha$ to $\beta$, Cauchy–Schwarz gives $\|\frac1{e!}\sum_\alpha D_\alpha:G_\alpha:\|^2\le\sum_\alpha|D_\alpha|^2/e!$ for every array $D$. So index sums need no restriction.

In a single run each private query of a model matrix observes $(I-\Pi_B)G$ on the unit direction $X^\circ/\sqrt{N\vartheta}$, by (5). In entry coordinates of $G$ it raises the conditional mean by $\Delta$ and lowers the covariance by $\Omega$, where

$$
\Delta_{ij}=\varepsilon(y-d)_iX^\circ_j/\vartheta,\qquad\Omega_{ij,i'j'}=\varepsilon^2\big(\delta_{ii'}-(\Pi_B)_{ii'}\big)X^\circ_jX^\circ_{j'}/\vartheta,\tag{16}
$$

with indices interchanged for a transpose query. Unobserved parts of $G$ stay independent, and fresh matrices contribute nothing. Each direction is known from the earlier transcript, so iterated Gaussian conditioning gives

$$
\mathbb E\big[e^{\langle x,G\rangle-|x|^2/2}\,\big|\,C,\text{private transcript}\big]=\exp\Big(\sum_{\rm queries}\big(\langle x,\Delta\rangle-\tfrac12x^\top\Omega x\big)\Big).\tag{17}
$$

$F$ is a function of $C$ and the private transcript. So, differentiating (17) as in (15), $M_\alpha$ is the expectation given $C$ of $F$ times a sum over the ways to distribute the entries of $\alpha$ among the queries and, at each query, to split them into singles, each giving $\Delta$, and pairs, each giving $-\Omega$.

These formulas are used on the good window, which is measurable in the transcript. By Cauchy–Schwarz, $|F|\le2\sqrt N$ and Gaussian moments of Wick products, the complement costs $O(N^{-q})$ per index list for any fixed $q$. Take $q$ so large that the $O(N^{2e})$ lists with $e\le e_*$ give total squared coefficient error $O(N^{-k-1})$.

## Labels and powers

Regard each entry of $\alpha$ as a directed edge with a matrix name and its row and column indices as labels in $[N]$. Each edge carries one factor $\varepsilon$, from a single or a pair. Before the marked expectation, expand as follows.
- $X^\circ$ is $h$ plus earlier fields with coefficients $O(\varepsilon)$, as same-side population overlaps vanish. Likewise $y-d$ is $y$ plus earlier fields with coefficients $O(\varepsilon)$. The leading $h$ and $y$ of a model query are $P$-centred.
- $\vartheta^{-1}$ has constant term $1$. The identity part of $\Omega$ joins two ends into one vertex of degree two. The projection part uses $\Pi_B=\varepsilon^2B[B,B]^{-1}B^\top$, so each of its two separate ends pays an extra $\varepsilon$.
- Each remaining endpoint field is a mark. The partition rule of (7), kept by the expansion, merges the ends in each block into one label. Distinct blocks have independent labels, which may coincide. A singleton block of a leading centred field costs an extra $\varepsilon$.

The coefficients of earlier fields are functions of unmarked summaries, expanded jointly with (9). A coefficient vanishing at population values has no constant term, also on the constraints. The result is a bounded number of terms

$$
\varepsilon^{e+p}A_C\sum_{i_1,\ldots,i_v=1}^N\Big(\prod_{a=1}^vw_a(c_{i_a})\Big):\prod_{j=1}^eG^{(m_j)}_{i_{s_j}i_{t_j}}:.\tag{18}
$$

Vertex $a$ carries label $i_a$, edge $j$ joins $i_{s_j}$ to $i_{t_j}$ in matrix $m_j$, the weights $w_a$ are local functions of public data, and $A_C$ and the averages of the $|w_a|^2$ are $\widetilde O(1)$ on good $C$. A bare delta vertex has weight one. Loops and parallel edges are allowed. With $\ell$ the number of vertices of degree one, a loop counting twice,

$$
p\ge\ell,\qquad\|\text{term}\|^2_{L^2(G)}=\widetilde O\big(N^{-(e-v+p)}\big).\tag{19}
$$

The first claim holds endpoint by endpoint by the three rules. For the second, every vertex has an incidence, so an ordered list of edge indices fixes all labels. The norm bound after (15) and $\sum_{i_1,\ldots,i_v}\prod_a|w_a(c_{i_a})|^2=\widetilde O(N^v)$ give $\widetilde O(\varepsilon^{2(e+p)}N^v)$. Distinctness of labels is never imposed; the partition form of (7) makes it unnecessary.

Discard the terms with $e-v+p\ge k+1$. There are boundedly many, so the discarded squared norm is $\widetilde O(N^{-k-1})$. Degree zero is $\mathbb E[F\mid C]$, given by the expansion.

## Order zero

There are no isolated vertices, so $2(e-v)\ge-\ell$, and for $p\ge1$, $e-v+p\ge p-\ell/2\ge p/2>0$. So at $k=0$ only terms with $p=0$ are kept, and their sum vanishes at every positive degree. Fix the distribution of entries among the queries in (17). At order zero the marked rule gives the reference moment of the marks at the specified sites times the same leading expectation of $F$. Without the per-edge factors, the leading factors in (16) are $y_ih_j$ and $\delta_{ii'}h_jh_{j'}$. Consider the last query with an assigned entry. Under the reference law its $y$ is a standard Gaussian vector independent of its input and of all earlier factors, and

$$
\mathbb E_0\exp\big\{\langle x,yh^\top\rangle-\tfrac12\|xh\|^2\big\}=1.
$$

So every derivative of positive degree at that query vanishes, also with coinciding indices. This cancels all terms with $p=0$, cycles included, and at $k=0$ the estimator is the degree-zero term alone.

## Contraction cost

A term (18) is a contraction: a diagonal tensor with its weight at each vertex and the table of entries of $G^{(m_j)}$ on each edge. For a multigraph $\Gamma$ put $\operatorname{ex}(\Gamma)=\sum_x(\deg x-2)_+$. Without isolated vertices, (19) gives for a kept term

$$
\operatorname{ex}(\Gamma)=2(e-v)+\ell\le2(e-v+p)-p\le2k.\tag{20}
$$

Expand the Wick product into ordinary products: choose disjoint pairs of factors, each replaced by minus its covariance. A pair with equal matrix names identifies the two row labels and the two column labels and deletes both edges. This does not increase $\operatorname{ex}$. For each matched pair of ends, remove one incidence from each label and merge the labels. For distinct labels of degrees $d_1,d_2$ use $(d_1+d_2-4)_+\le(d_1-2)_++(d_2-2)_+$; for one label just remove two incidences. Loops are covered too. Isolated vertices are summed separately.

A remaining connected component with $v'$ vertices and $e'$ edges has cycle rank $r=e'-v'+1\le1+\operatorname{ex}/2\le k+1$, since $2e'-2v'\le\operatorname{ex}$. Delete loops and merge parallel edges, then repeatedly eliminate a vertex of degree at most two by summing over its label for each pair of neighbour labels. Each step costs $O(N^3)$ operations, stores tables on at most two labels and never increases the cycle rank. A simple graph of minimum degree three has cycle rank at least three, so components with $r\le2$ cost $O(N^3)$. For $r>2$ remove $r-2$ non-tree edges, pin one endpoint of each and enumerate the at most $N^{r-2}$ values of the pinned labels. The removed edges become unary or constant factors and the rest costs $O(N^3)$. Each component costs $O(N^{\max(3,r+1)})=O(N^{\max(3,k+2)})$, components multiply, and their number is bounded. If no model matrix is queried privately, $f_C$ does not depend on $G$ and only degree zero occurs.

## Local integration

**Local integration.** Consider a fixed expression built from rational constants, its arguments, sums, products, maxima, integration against finitely many independent standard Gaussian variables, possibly nested, and reciprocals and square roots of positive constants formed at earlier stages. At dyadic arguments of bit length at most $\nu$ its value can be computed to error $2^{-\nu}$ in time polynomial in $\nu$.

Dimensions are fixed, and polynomial means polynomial in the counts, degrees and bit lengths of the polynomials involved. Cylindrical decomposition, ordered root sections and elimination of boundedly many real variables have polynomial bit cost, using the root tests, projection and cells in the proof of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Sample points are towers of boundedly many real roots of polynomial degree and height, isolated at polynomial precision by root separation, and ordered roots are described by derivative signs. Functions are given piecewise by polynomial signs and rational polynomials.

*Approximation.* Let $f$ on $[-1,1]^d$ be semialgebraic, given by its graph with rational polynomial tests, with $|f|\le2^{\nu_0}$. In time polynomial in the description, $\nu_0$ and $\nu$ we find a piecewise polynomial with rational coefficients, bounded by $2^{\nu_0}$, within $L^1$ distance $2^{-\nu}$ of $f$. Induct on $d$; for $d=0$ bisect. Write the variables as $(x,t)$. Multiplying the graph tests of positive degree in the value variable, removing repeated factors over $\mathbb Q(x,t)$ and clearing denominators gives $\mathcal P(x,t,Y_0)$. Off an exceptional set the value is a root of $\mathcal P$, since tests locally constant in $Y_0$ cannot fix a unique value. Let $\mathcal E(x,t)$ be the product of the nonzero base tests, the relevant leading coefficients and denominators, the leading coefficient $\operatorname{lc}$ of $\mathcal P$ in $Y_0$, its discriminant and the projection polynomials of the graph tests. Where $\mathcal E\ne0$ the roots are simple, the selected root cannot switch along a real interval, and the branch extends holomorphically to complex discs in $t$ avoiding the zeros of $\mathcal E$.

Outside $x$-measure $2^{-\nu_1}$ the top coefficient in $t$ of $\operatorname{lc}$ is at least $2^{-\nu_2}$ in absolute value, with $\nu_2$ polynomial in the parameters and $\nu_1$. Indeed a univariate polynomial is at least its leading coefficient times $r^{\deg}$ off radius $r$ of the real parts of its roots; iterate on leading coefficients with $r$ a small multiple of $2^{-\nu_1}/(1+\deg)$, using Fubini, until a nonzero integer remains. Discard that set, and the bases where a needed polynomial vanishes identically. For other $x$ cut $[-1,1]$ at its endpoints and at the real parts of the complex roots in $t$ of $\mathcal E$, roots of a resultant of half-sums, sorted by cylindrical decomposition. In each gap halve from the midpoint towards both ends until the end pieces have length at most $2^{-\nu_1}$, discard those, and cut each retained band into $32$ equal intervals $I$. Then $|I|\ge2^{-\nu_1}/128$, and the disc of radius $4|I|$ about the midpoint of $I$ keeps distance $2^{-\nu_1}/128$ from the zeros of $\mathcal E$. There the root bound gives $|f|\le2^{\nu_3}$ with $\nu_3$ polynomial. By the contour formula, interpolation at $n+1$ equally spaced nodes of $I$ errs by at most $2^{\nu_3+1}(2/7)^{n+1}$. Choose $\nu_1$ and $n$ polynomial so that the discarded measure, $O((1+\deg\mathcal E)^22^{-\nu_1})$, and the interpolation each cost at most $2^{-\nu}/3$. The coefficients in $t$ of each Lagrange summand are semialgebraic in $x$, at most $2^{\rm poly}$, and built from two interval endpoints and one graph value. Approximate these polynomially many functions by induction with total error $2^{-\nu}/6$, keep the interval tests exact, add the pieces and clip at $\pm2^{\nu_0}$.

*Integration and Gaussian expressions.* A piecewise polynomial is integrated in one variable through antiderivatives at the algebraic section endpoints. Each endpoint evaluation, extended by zero off its cell, is a bounded semialgebraic function of the other variables, to which the approximation applies. Sums, products and maxima of piecewise polynomials are piecewise polynomials. For the expression, truncate the integration variables to $[-R,R]$ with $R$ a large polynomial in $\nu$, at cost $2^{-\nu-2}$ by polynomial growth and Gaussian tails. Replace the Gaussian densities by exponential series with $O(R^2+\nu)$ terms, with $\pi$ from the arctangent series. Clip after each operation at bounds whose logarithms are polynomial in $\nu$, so that each operation amplifies $L^1$ errors by at most $2^{{\rm poly}(\nu)}$. The final dimension is zero, so the value has error $2^{-\nu}$. Reciprocals and square roots of positive constants use bisection with fixed rational lower bounds.

All population projections, basis changes, conditional moments in (7) and local coefficients in (18) are such expressions. Gram–Schmidt inverts and takes square roots only of fixed positive quantities once zero remainders are omitted. The program for $(A,k)$ hardwires the omitted positions and rational lower bounds on the pivots, and no irrational constant. After (11) and (12) the integrals in the single-run expansion are Gaussian expectations of polynomials times $\psi_N$ of affine forms, with $\sqrt N$ by bisection. Series coefficients come from truncated polynomial arithmetic, derivatives of the Gaussian density in (7) and composition in time order, in fixed degrees and dimensions. At $\sigma=0$ there is no narrow kernel and no division by a small scale. The estimator uses only single-run series.

## The printed estimator

*Model bits.* The circuit sees only the wired model bits $W$. Identify the model words and bit positions by replaying the live templates as in the reduction in the proof of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]], in $\widetilde O(t_I)$ steps. Complete each partially wired Gaussian word independently from its conditional law given the wired bits, to negligible average total variation, and draw unseen words afresh. This leaves $\mu_N(W)$ unchanged and restores the law of the full model. To sample, weight each point $x$ of the fixed-point grid in $[-b,b]$ by a Taylor polynomial of $e^{-x^2/2}$ of degree polynomial in $b$, accurate to $2^{-4b}$ and raised by $2^{-4b}$. By normal tails, grid Riemann errors and the midpoint quantiles, this law is within $O(\operatorname{poly}(b)2^{-b})$ of $\gamma_b$ in total variation. For a bit mask, split the allowed range into $O(b)$ binary prefix intervals of fixed sign. On each the value is affine in the free digits, whose power sums follow digit by digit from the binomial formula in exact rational arithmetic. Sample the missing bits successively from these sums, with $O(b)$ random bits per comparison and any fallback at zero mass. Conditional laws averaged over the first marginal are within twice the joint total variation. So the error stays negligible after averaging over revealed bits, also for masks impossible under the replacement, and a union bound covers all words.

*Evaluation.* The circuit for $(A,k)$ does the following.
1. Compute the public queries and record $C$. Compute $s_N$, the public coefficients for (7)–(12) to the orders fixed below, all vertex weights, and the degree-zero term $\mathbb E[F\mid C]$ from the single-run expansion.
2. For each model matrix with a private query, form with independent standard normals $G_0$
$$
\hat G=\sqrt N(\bar M-H)+G_0-(I-\Pi_{V_0})G_0(I-\Pi_{U_0}).
$$
By (4), in real arithmetic $\hat G$ has the law of $G$ jointly with the model. Projections of bounded rank cost $O(N^2)$. At $k=0$ skip this step.
3. For $1\le e\le e_*$ evaluate the kept terms (18) at $\hat G$, expanding Wick products as above. Add the degree-zero term to get $\hat f$. Output $\hat\mu=\operatorname{clip}(s_N)+\rho_N\hat f$, clamped to $[0,2-2^{-b}]$ and rounded.

*Precision.* Use dyadic precision $2^{-K_{10}\lceil\log_2(N+1)\rceil}$ with guard bits in local routines. On good $C$ the normalised Gram inverses are bounded, and the functions approximated by local integration are tame with polynomial bounds; errors are measured against these functions. All other operations are fixed compositions of bounded inversions, sums of polynomial length with exact dyadic addition before rounding, and products of boundedly many factors, with a fixed number of elimination stages. On polynomial boxes with safe inverses, magnitudes and error amplification are $N^{O(1)}$, also for $\hat G$. Cutoffs with slack for overflow and unsafe inverses output any legal value on failure. Local routines run with fixed worst-case time bounds.

So for large $K_{10}$ the coupling of model words, the filler normals and the arithmetic change the squared error by less than any fixed power of $N$, outside an event of arbitrarily small polynomial probability, and outputs are bounded. The clamp endpoint and the last rounding cost $2^{-b}$, and clamping does not increase the distance to a target in $[0,2]$. Off good $C$ the squared error is at most $4$, with probability $O(N^{-q})$. On good $C$ the Hermite components are orthogonal, so (14), the discarded terms (19), the coefficient errors and the order-zero cancellation give $\mathbb E[(\hat f-f_C(G))^2\mid C]=\widetilde O(N^{-k-1})$. With the transfer and the lower bound on $V_N$,

$$
\mathbb E(\hat\mu-\mu_N(W))^2=\widetilde O(\rho_N^2N^{-k-1})=\widetilde O(V_NN^{-k-1}).\tag{21}
$$

## Finite orders

Choose the truncations in this order.
1. Expand the two-run calculation through $J=2k+1$. Bound its degree in $(t,s)$ after averaging the signs of $s$ by carrying formal powers of $(t,s)$ through (12) and the higher terms, taking maxima for sums and adding for products without deciding cancellations. This gives $e_*$ in (14).
2. For every single-run marked calculation with $e\le e_*$, expand to order $2e_*+k$ and localise with error at most $\varepsilon^{2e_*+k+1}$ per index list. Even without the per-edge factors, the $O(N^{2e})$ lists then contribute squared error $\widetilde O(N^{2e}\varepsilon^{2(2e_*+k+1)})=\widetilde O(N^{-k-1})$. The extra precision of the Fourier inversion is used only inside the proof of the expansion.
3. In each term count $p$ after extracting the $e$ per-edge factors, and keep $e-v+p\le k$, applying the order-zero cancellation before summing. (20) uses $p\ge\ell$ even if labels take equal values.

## Size and budget

Local computations cost polynomially in $L$, bit lengths included, and a polynomial-time local routine unrolls into a circuit with polynomial overhead in $L$. The large loops have fixed label ranges and index formulas and print gates and wire numbers with polylogarithmic overhead per operation. Boolean operations become NAND gates and constants come from a private input. A backward pass removes unused nodes, and the output bits get final identity gates in the order of [[CIRCUIT|Definition 2]].

By the reduction in the proof of Theorem 8, a live square product gives $t_I=\Omega(N^2)$ and a live reduction $t_I=\Omega(N)$. Without a live square product there are no private model blocks and the estimator costs $\widetilde O(N)$. Otherwise the public pass and $\hat G$ cost $\widetilde O(N^2)$, and for $k\ge1$ the contractions cost $O(N^{k+2})$ operations. Replaying the printer and recovering the model wires takes $\widetilde O(t_I)$ steps. So size and printing time are at most $K_{11}t_IN^kL^{K_{12}}$. [[RANDOM_WIDE_NETWORKS_REACH_ORDER_K_AT_HALF_THE_BUDGET_EXPONENT|Lemma 5]] lowers this to $K_{11}t_IN^{\lceil k/2\rceil}L^{K_{12}}$: after the order-zero cancellation the components of every kept term have cycle rank at most $k$, and fixing one label removes at least two cycles. For $m$ below $K_{11}N^{\lceil k/2\rceil}L^{K_{12}}$ use the sampling estimator of [[SAMPLING_THEN_ENUMERATION|Theorem 5]], with error at most $2V_N$; otherwise use the construction and ignore surplus budget. Comparing $m$ with the threshold uses capped integer powers within the printing budget. Finitely many small $N$ may also use sampling. One constant $\kappa$ serves in [[ESTIMATOR|Definition 7]], and enlarging $K$ absorbs the powers of $L$, the threshold and the small widths.

# RELATION TO MOTIVATION

The third [[motivation|aim]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. On $\mathcal A^\circ_{\rm wide}$ this holds at every order without advice, already at the cost of about $N^{\lceil k/2\rceil}$ passes, for random networks with piecewise-polynomial activations such as ReLU and clipping, weight sharing, transposes, fresh matrices and a mean or row readout.

Order $k$ is loop order $k$: the kept diagrams have $e-v+p\le k$. After the order-zero cancellation their components have cycle rank at most $k$, and fixing one label removes at least two cycles, so for $k\ge1$ they contract in $O(N^{2+\lceil k/2\rceil})$ operations. For dense networks $t_I$ is $N^2$ up to logarithms, so this is the budget $N^{\lceil k/2\rceil}t_I$, below the budget $N^kt_I$ of [[MECHANISTIC_TO_ORDER_K|Definition 14]] for every $k\ge2$. At order zero the cycles cancel and one public pass suffices. No fast matrix multiplication or circuit lower bound is used, and the estimator never runs the network on a fresh input.

[[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|ARC’s cumulant propagation]] reaches error $O(n^{-(k+1)})$ in time $O(n^{k+2})$ for polynomial MLPs with linear output, $k\ge1$, in exact arithmetic. The theorem gives this error on the whole class in time $\widetilde O(N^{2+\lceil k/2\rceil})$, below $N^{k+2}$ for every $k\ge2$, in finite precision, relative to $V_N$, which [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE|Theorem 23]] puts at the natural scale $\rho_N^2$. It extends [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]], whose explicit order-one estimator costs $N^{9/4+\delta}$, to every order, at order-one cost $N^3$. Neither possible obstruction occurs: positivity of the Hermite weights rules out a mechanism broadcasting a few fresh numbers, and loop order bounds every needed contraction by $N^{2+\lceil k/2\rceil}$. This covers the cases that were open before: order two for ReLU, and order zero with a transpose or a fresh inference matrix.

The proof uses that every coordinate is a fixed continuous function of boundedly many order-one Gaussian site variables, the representation behind [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]], and piecewise polynomial in the private ones. Scalar operands and training at the critical rate break it ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). On ReLU networks forward-pass forms need about $N^{k+1}$ passes ([[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]]), so estimators separate from them at every order, and [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] proves such a separation for one dense layer with scalar operands. After training, one tuned step makes a sharp selection ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]), while below the critical rate the dichotomy of Theorem 11 survives ([[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]]). [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]] gives every order there when the loss has no maximum or the rate is $O(b^{-C})$. [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]] asks for the remaining lazy rates with a maximum in the loss, and [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] for every order from some order on.

For a model matrix $M$, fresh $x$, $h=\bar Mx$, $z=\bar M^\top(h\odot|h|)$ and $S=\operatorname{mean}(z_+)$ there are no public queries. The measured $N\operatorname{Var}_G\mathbb E[T\mid G]$, $N$ times the normalised squared error at order zero, was $4.32,4.02,3.91,3.38$ at $N=32,64,128,256$. The triangle $\operatorname{tr}(ABC)$ is a cycle and enters only with $p\ge1$. Its measured mean-square contribution was $0.87$ to $1.14$ times $V_N/N$ over $50\le N\le200$, the size of an order-one term.

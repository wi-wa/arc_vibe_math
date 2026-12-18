# Tensor geometry and arithmetic complexity

## Spectral prices on Euclidean sites

**Definitions.** A placed tensor $T\in\bigotimes_i V_i$ assigns each factor to a site $x_i$. A flattening across a cut is the matrix obtained by grouping all indices on each side. A restriction applies one linear map per site after grouping coincident indices. A spectral point $F$ is restriction-monotone, additive on block direct sums at every site, multiplicative on tensor products, with $F(0)=0,F(1)=1$. A price is $H=c\log_2F$. Compatible prices ignore trivial factors. A label shared by $S$ is $\Delta_S(q)=\sum_{i=1}^q\bigotimes_{s\in S}e_i$. A wire has two sites. Set
$$
d(x,y)=H(\Delta_{\{x,y\}}(2)),\qquad W(S)=\sqrt{2\pi}\,E\max_{x\in S}\langle g,x\rangle
$$
for standard Gaussian $g$ on the finite span. A spectral flat realizes Euclidean distances by $d$.

**Spectral comparison.** For nonzero tensors on a fixed set of sites, strict inequality $F(T)<F(U)$ for every spectral point implies that $T^{\otimes j}$ is a restriction of a direct sum of at most $C$ copies of $U^{\otimes j}$ for all $j\ge1$, with $C$ independent of $j$. Joint spectral values on tensors over the base field are preserved by field extension. Over an algebraically closed field price sublevel sets in a fixed format are Zariski closed.

**Proof outline.** Compactness gives a uniform strict gap. The asymptotic restriction criterion for the tensor semiring converts the gap into a restriction of a fixed tensor power. Divide $j$ by this power and pay a bounded direct sum for the remainder. Polynomial degeneration and interpolation control specialization at the boundary.

**Sum and transport bounds.** A sum of $m$ tensors on sites $S$ has price at most $\max_iH(T_i)+c\log_2m$, since addition at each site is a restriction of the block direct sum. A network obtained by local contractions of wires of dimensions $q_e$ has price at most $\sum_e d(x_e,y_e)\log_2 q_e$ by product additivity and monotonicity.

**Extension and convexity.** Wire distance is a pseudometric. A spectral point extends by a site splitting any wire distance into prescribed nonnegative parts. On geodesic extensions prices are jointly convex along simultaneous constant-speed motions. Moving one index of dimension $q$ costs at most $d(x,y)\log_2 q$.

**Proof outline.** Contract two wires to prove the triangle inequality. Transport the index by an additional wire and reverse the move for the Lipschitz estimate. Spectral comparison separates infeasible restrictions. Apply it to adjoining a site with complementary wire budgets and take closed limits to attain equality. Exterior powers distribute simultaneous moves over tensor copies. Rational interpolation followed by continuity gives convexity.

**Shifted crossing and curvature.** For wire dimensions $2^{nt+o(n)},2^{nu+o(n)}$, $t,u>0$, $S=t^2+u^2$, $|\delta|<S$, their product admits a sum of two tensors of respective ranks $\le2^{n\sqrt{S\pm\delta}+o(n)}$ on cuts $X_+Y_+\mid X_-Y_-$ and $X_+Y_-\mid X_-Y_+$, where $X_\pm,Y_\pm$ are the two endpoint pairs. The optimal common exponent is $\sqrt S$, also for border decompositions. Complete geodesic spectral spaces are CAT(0). In particular,
$$
d(z,m)^2\le[d(z,x)^2+d(z,y)^2]/2-d(x,y)^2/4,\qquad m=[x,y]_{1/2}.
$$

**Proof outline.** The graded symmetric and exterior constructions split the product by a shifted degree cutoff. Bounding the dimensions of the two tails gives the complementary squared exponents. Testing the two cuts at moving placements forces Euclidean norm rigidity in the tangent comparison and the midpoint inequality. Subdivision gives triangle comparison. Evaluating at the optimizing planar placement gives the reverse common-exponent bound by restriction monotonicity and closure.

**Mean width theorem.** Over every field and real Hilbert space there is an isometry-invariant compatible assignment on all finite placements. On positive-diameter $S$,
$$
H=W(S)\log_2F_S,\qquad H(\Delta_I(q))=W(I)\log_2 q\quad(\varnothing\ne I\subseteq S).
$$
Every flat has this label law. A planar polygon costs half its perimeter per shared bit. Appending a readable $q$-label at $z$ costs at most $(W(I\cup\{z\})-W(I))\log_2q$.

**Proof outline.** At an existing site copying is local. Convexity and deletion therefore make the diagonal cost depend only on the convex hull. Homogenize by dilation. Copying bounds give Minkowski additivity. Segment and triangle evaluations, then approximation by triangle support functions, identify the functional with normalized Gaussian width. Removing the homogenization gives the same value. Compactness and invariant averaging give compatible assignments once flats exist.

**Definitions for routing.** A bit network assigns a table over the field to each vertex, multiplies tables and sums over internal binary indices. Exterior indices remain free. It is trivalent when each table has at most three slots. The tagged permutation tensor $\operatorname{Tag}(h,w)$ takes $2^h$ pairs $(j_i,x_i)$ with $h$-bit tags and $w$-bit payloads and an output list $y$. Its value is one iff $i\mapsto j_i$ is bijective and $x_i=y_{j_i}$ for every $i$. For a data tensor $f$ placed at the origin, borrow $b_j$ binary wires from $-e_j$ to $e_j$, with product $I$. An approximation $X$ has gap $D$ if $H(X-f\otimes I)\le2\sum_jb_j-D$ on every isometric realization of the frame. The field has ports if fixed-degree regular graphs of unbounded order satisfy
$$
E_{u,v}d(x_u,x_v)^2\le C E_{uv\ {\rm edge}}d(x_u,x_v)^2
$$
uniformly for arbitrary placements into its complete CAT(0) spectral spaces. Here $u,v$ on the left are independent uniform vertices. CAT(0) means geodesic triangles are no thicker than their Euclidean comparison triangles.

**Flat existence.** Spectral flats exist in every finite dimension over every field.

**Proof outline.** Transfer finite obstructions to finite fields. Assume a largest flat dimension $k$. Spectral comparison either replaces a fixed demand motif by cheaper alternatives or supplies a probe forcing a change of distances. Subdivision and local flattening turn exclusion of dimension $k+1$ into multidirectional routing. Compaction, amplification and packing give trivalent approximations of logarithmic-width tagged permutations of size $O(2^h h^{1+r})$ for every $r>0$. The six-party identity saves quadratic wire energy. Replacing high degrees by bounded-degree graphs with the port inequality allow iteration, reducing remaining widths geometrically. Lift short sorting calls, simulate repeated stages with shared grids and descend in trivalent size. The resulting approximation violates the wire lower bound on the available flat. This excludes a largest dimension.

## Arithmetic tensor geometry

**Definitions.** Write $Y=\bigotimes_\nu\Delta_{I_\nu}(q_\nu)$, $w=\sum_\nu W(I_\nu)\log_2q_\nu$, $D_Y$ for the total number of entries and $P_k$ for the supremum of compatible ordinary prices on the whole $k$-flat. Use base-two logarithms. For $Y=Z+G+L$ assume $Z\in D^{-B}\mathbb Z$, $G\in D^Q\mathbb Z$ entrywise, $D$ even, $B\ge0,Q\ge1$. Set
$$
\epsilon=\|L\|_F/\|Y\|_F,\quad \alpha=\log_2(1+3\epsilon),\quad\beta=B/(B+Q),\quad\theta=1-\alpha-\beta.
$$

**Modular order.** For dyadic tensors write $X\preceq_M Y$ if for each $\varepsilon>0$ and integer $c>0$, for all sufficiently large $n$,
$$
X^{\otimes n}=P_n+G_n+L_n,\quad G_n\in 2^{cn}\mathbb Z,\quad \|L_n\|_\infty\le2^{-cn},
$$
where $P_n$ is a local restriction of at most $2^{\varepsilon n}$ direct copies of $Y^{\otimes n}$ by dyadic matrices with magnitudes and denominators at most $2^{O(n)}$. A modular spectral point is monotone for this order. A modular flat realizes its Euclidean wire prices with such points.

**Lemma.** This order contains rational restriction, respects products, sums, grouping and trivial factors, and is transitive.

**Proof outline.** Rescale rational tensors to integral representatives. Round local maps to linearly many binary places. For composition fix outer maps first. Their amplification, number of terms and denominator cost at most exponentially much in $n$, so increase the inner precision rate to absorb all three. Split the allowed copy exponent between stages. Products use the same substitution argument. For sums group the power expansion by multiplicities and absorb the polynomial number of types.

**Rank under two errors.** For $D=2$, $\epsilon<1$, any cut of rank $r$ for $Y$ has rank $R$ for $Z$ satisfying
$$
R\ge(1-\epsilon^2)r\,\frac{Q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{Q+B}.
$$

**Proof.** Delete inconsistent assignments. The remaining flattening consists of identity blocks of size $r$, indexed by internal labels. Some block has error norm $\le\epsilon\sqrt r$. There $Z_0+G_0=I-L_0$ has rank $s\ge(1-\epsilon^2)r$ by restriction to its kernel. Expand a nonzero $s$-minor by columns. At most $R$ columns can come from $Z_0$, giving magnitude at least $2^{Q(s-R)-BR}$ when $R<s$. The singular-value arithmetic–geometric mean bound gives at most $(1+\epsilon\sqrt{r/s})^s$. Compare logarithms.

**Modular approximation theorem.** For $\theta>0$ and real or complex prices, let $K_A=(P_k(A)-w)_+$ with $K_0=0$. Then
$$
\theta w-P_k(Z)\le\alpha K_L+\beta K_G+W(S)H_2(\theta,\alpha,\beta),
$$
where $H_2(p)=-\sum p_i\log_2p_i$. A common upper bound on the two $K$ terms is $\min_o\sum_\nu\log_2q_\nu\sum_{x\in I_\nu}\|x-o\|-w$. In particular integral congruence modulo two gives $P_k(Z)\ge w$. For the planar dyadic case this implies
$$
\theta w-P_2(Z)\le(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+W(S)\log_2 3.
$$
With $G=0$ take $\beta=0$ without grid restrictions.

**Proof outline.** Modular comparison permits restriction modulo an even radix with precision tracked separately from denominators. At superlinear precision a violating subsequence would contradict comparison for wire templates. Auxiliary wires penalize shortening by nonexpansive maps. Apply the boundary flux inequality to many copies subdivided into projection chambers. Group terms of equal error counts. Frobenius control permits a norm-error fraction $\alpha$ and divisibility absorbs the high-congruence terms at fraction $\beta$. Multinomial counts cost the displayed entropy. Contracting stars gives the common upper bound.

**High-precision bound.** For products $Y_m$ of $O(m)$ shared bits on fixed terminals and approximants $A_m$ of spectral bound $c_m\ge0$, entrywise error $2^{-\omega(m)}$ implies $c_m\ge w(Y_m)-o(m)$. If $Y_m=A_m+P_m+N_m$ with $P_m$ divisible by $D^{\lceil\lambda_m m\rceil}$, $\|N_m\|_\infty\le D^{-\lambda_m m}$, $D^{h_m}N_m$ integral and $\lambda_m\to\infty$, then $c_m+W(S)\log_2(2+h_m)\ge w(Y_m)-o(m)$.

**Proof outline.** Pass a violating subsequence to the modular comparison by grouping labels with the same supports and normalizing multiplicities. Decomposing the small error by denominator digits incurs the extra logarithmic direct-sum cost. Evaluate the resulting restriction on the assumed modular flat.

**Asymptotic wire bound.** If $Y^{\otimes n}=Z_n+G_n+L_n$, $B_n/Q_n\to0$ and relative norm error tends to zero, then $\liminf P_k(Z_n)/n\ge w$. In a sum of $2^{o(n)}$ restricted wire products some product has weighted length $\ge nw-o(n)$.

**Proof.** The star bound grows at most linearly. Divide by $n$. A sum is a restriction of the direct sum, priced at most the largest summand plus $W(S)\log_2$ of the number of summands.

**Correlation theorem.** For absolute Frobenius cosine $\gamma>0$ of $X,Y$,
$$
P_k(X)+W(S)\log_2(\gamma^{-2})\ge w.
$$

**Proof outline.** Average label-preserving transformations of a rescaled $X$ to isolate its projection onto $Y$. Averaging order $\gamma^{-2n}$ independent transformed copies at tensor power $n$, with subexponential overhead, makes relative error vanish. Apply the preceding sum bound. Keeping $r$ of $q$ diagonal entries gives equality since $\gamma^2=r/q$.

**Modular flats.** Modular spectral flats exist in all positive finite dimensions.

**Proof outline.** Normalize even radices and extend along segments, then fill cubes. At the first missing dimension, probes enforce distance changes on the available flat. Tagged routing, sparse compaction and lifting short sorters permit acceleration of independent elementary factors by dyadic programs. Iterate compression at prescribed precision, keeping denominator loss and divisible errors separate. Trivalent descent yields a wire implementation below the bound already proved in the available dimension.

### Arithmetic transfer

**Definitions.** Let $J\to\infty$ and write $\mathrm{poly}$ for a polynomial bound in $J$ with fixed exponents. Assume $P$ dominates every fixed power of $J$, $\log_2 P\le\mathrm{poly}$ and $1/\mathrm{poly}\le g=o(1)$. Use a nonempty product $X$ of shared labels on planar sites $S$, $1\le W(S)\le3$, $\log_2D_X\le\mathrm{poly}$, $w=P_2(X)$. A certificate of bound $u$ for $V$ is $V=\Phi(z)$ with $\Phi$ an integer polynomial tensor satisfying $P_2(\Phi(z'))\le u$ for every complex assignment $z'$. Degrees and $\log_2(1+\text{coefficient }\ell^1\text{ norm})$ per entry are polynomially bounded. The chosen parameters satisfy $\log_2^+|z_i|\le2^{\mathrm{poly}}$.

For a number field $K$ of degree $r$, assume $\log_2r$ and $\log_2|\operatorname{Disc}K|^{1/r}$ are polynomially bounded. For $v$ over $v_0$ on $\mathbb Q$ put $d_v=[K_v:\mathbb Q_{v_0}]/r$, using absolute values extending the usual ones. For a tuple $A$ define
$$
h_v(A)=\log_2\max(1,\max_{a\in A}|a|_v),\qquad \operatorname{size}(A)=\max_{v\mid\infty}h_v(A)+\sum_{v\nmid\infty}d_vh_v(A).
$$
A $b$-bit approximation has error at most $2^{-b}$ in Frobenius norm at infinity and maximum entry norm at finite places.

**Covering lemma.** Prescribe local balls of radii $2^{r_v}$, in the value group at finite places and equal to the integer rings almost everywhere. A common field element exists if $\sum_v d_vr_v\ge\log_2(r|\operatorname{Disc}K|^{1/r})$.

**Proof outline.** Finite congruences specify a coset of a fractional ideal. Scale its Minkowski lattice by the archimedean radii. The trace-dual ideal and the arithmetic–geometric mean bound the shortest dual vector from below. The lattice covering-radius inequality gives an element in the translated balls.

**Archimedean exclusion.** For $P\le H\le2^{\mathrm{poly}}$ there is no such sequence of tensors $T$ over $K$ of size at most $H$ satisfying all three conditions.

1. Every complex embedding of $T$ admits a certificate of bound $w+1$.
2. At one embedding $\iota$, $\|\iota(T)-X\|_F\le2^{-P^{1/5}}$.
3. At other archimedean places of total weight $\rho$, $T$ has $Q$-bit approximations with certificates of bound $w-g$, where $Q\le2^{\mathrm{poly}}$ and $\rho Q\ge H/g^4$.

The second condition may instead use integral $Y\equiv X\bmod 2^{\lfloor P^{1/10}\rfloor}$ of certificate bound $w+1$, with $\|Y\|_F\le2^{H_0}$ and $\|\iota(T)-Y\|_F\le2^{-H_0/g^4}$ for $P\le H_0\le H$.

**Finite-place exclusion.** Fix a prime and a number field $K_0\subset K$ with a chosen embedding at that prime. Fix a geometrically integral affine variety and a local generic point $\theta$ in a finite extension of $\mathbb Q_p$ such that evaluation on its coordinate ring is injective. Use a chart $F(a,b)=0$, $d(a)\ne0$, monic in $b$, with distinct roots over each base point and coordinates polynomial in $a,b,1/d$. For each complex embedding fix a closed base polydisc avoiding $d=0$ with normalized Lebesgue measure. Assume $P\le H\le P\,\mathrm{poly}$, $Q/P$ superpolynomial and $\log_2Q\le\mathrm{poly}$. No sequence of size $\le H$ satisfying condition 2 with target $X$ also satisfies both following requirements.

- At places above the chosen prime of weight at least $1/\mathrm{poly}$ in total, $h_v(T)\le H$ and $\|T-F_v(\theta_v)\|_v\le2^{-Q}$ for compatible local realizations of $\theta$ and polynomial tensors of degree $\le P$ with joint coefficient size $\le Q\,\mathrm{poly}$.
- For arbitrarily large fixed $C$ and sufficiently large $J$, on every complex embedding and every root over a subset of at least half the polydisc measure, each such $F_v$ admits $QJ^C$-bit approximations with certificates of bound $w-g$. The polynomials and certificate bounds are uniform in $C$.

**Proof outline.** Take $t=\lceil J^B\rceil$ copies for a large fixed $B$. A trace multiplier from the covering lemma isolates the special embedding and suppresses uncontrolled contributions. At a finite prime, interpolate on all roots over the positive-measure set to express coefficient tensors by small-price evaluations before lifting scalar coefficients. Truncate terms with too many errors. This yields $X^{\otimes t}=Z+G+L$ with divisibility exponent $\lfloor P^{1/10}\rfloor$ and superpolynomially small norm error. Round certificate parameters, encode their digits in a common Laurent variable, truncate below $-\lceil P^{1/20}\rceil$ and interpolate the truncation. Thus denominator loss is negligible while each product saves at least $tg/2$ and the logarithm of the number of terms costs at most $tg/100+\mathrm{poly}+O(\log t)$. Choosing $B$ large contradicts modular approximation. For one flattening replace the price by log rank and use the minor inequality. For collinear sites the modular line suffices.

**Two-phase circuit bound.** A memory of dimension $2^N$ has controller labels $C,D$, cyclic follower lists $E,F$ with $m$ scalar coordinates in total, and auxiliaries including output coordinates and an optional slot $k$. Write $n_i$ for log dimensions. For fixed outputs $y$ the slice is $L_{\rm out}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\rm in}$ with coordinate projections $P_j$. Each step preserves the labels up to a correction of rank $\le2^Ns^{-3000}$. In phase A the uncorrected action on auxiliaries preserves $k$ and depends only on $k,E+\mu(k,C),F+\nu(k,C,D)$ with fixed masks. In B it depends only on $C,E$. Take $s=J^\epsilon$ for fixed $\epsilon>0$, at most $s^5$ outputs and phase bit totals $b_A,b_B$. Endpoints $(0,0),(1,0)$ index $(h,x)$ with bit size in $[N-s^{-60},N]$, where $x$ ranges over output strings. Target slices send $e_{h,x}$ to $1_{x=y}e_{h,x}$. Place outputs in increasing order on $y=\eta(1-x)$ with $\eta^2=s^{-50}/N$, in intervals of length $s^{-3}$ starting at $1/3,2/3$ respectively with separations and endpoint margins $\ge s^{-9}$.

Assume polynomial step counts, log dimensions and prime factors of controller cardinalities and follower orders, with positive log norms of endpoint maps, steps and summands bounded by $2^{\mathrm{poly}}$. For each fixed $M\ge1$ some $c>0$ gives a certificate of bound $w-s^{-52}$ whenever
$$
n_{\rm aux}\le N/s^2,\quad n_D\ge N/s,\quad n_F\le Mn_D,\quad(1+m)\log J=o(n_D),\quad b_A\ge n_E+n_F-cn_D,\quad b_A+b_B\ge N-cn_D.
$$

**Proof outline.** Route the labels distinguishable in each phase through its outputs, sending unused information directly between endpoints. The phase-B restriction saves length on $D,F$. Select the consistent translations by polynomial degeneration. Factor low-rank corrections through smaller intermediate spaces. The resulting direct-sum and routing costs leave the displayed gap.

### Code tensors and scored exterior powers

**Gaussian cut formula.** For finite abelian $A_j$ and subgroup $C\le\prod_j A_j$, the group-code tensor $T_C=\sum_{c\in C}\bigotimes_j e_{c_j}$ with $r_T(A)$ the matrix rank across $A\mid A^c$ satisfies
$$
H(T_C;x)=\tfrac{\sqrt{2\pi}}2 E_g\int_\mathbb R\log_2r_T(\{j:g\cdot x_j>t\})\,dt.
$$
**Scored exterior-power theorem.** Let $v_1,\ldots,v_s$ span $K^r$. For $S_i\subseteq[n]$ use the determinant of the columns $v_i\otimes e_j$ in lexicographic order for $j\in S_i$, zero unless $\sum_i|S_i|=rn$. Restrict to $|S_i|=k_i$ to obtain $T_n(k)$. With positions $x_i$ and scores $t_i$ put
$$
M_n=\max_{T_n(k)\ne0}\left((\ln2)H(T_n(k);x)+\sum_i t_i k_i\right),\qquad F=E\max_{B\ \mathrm{column\ basis}}\sum_{i\in B}(t_i+x_i\cdot Z).
$$
Here $Z$ is rotationally invariant with $\Pr(v\cdot Z>u)=(1+e^u)^{-1}$ for every unit vector $v$. Then $0\le nF-M_n\le sW(\{x_i\})\ln(n+1)$, so $M_n/n\to F$.

**Proof outline.** The cut state is the quotient by subcodes supported on either side. Segment extrusion and successive digits reduce to sorted projections and their rank increments. Integrate over Gaussian directions. For exterior powers control the finite-length error, add common segments to columns, evaluate the scalar score and lift by projection.

## Height inequalities and the abc conjecture

**Definitions.** In this section logarithms are natural. For a point $x$ over a number field $K$, write $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$ and $h(x)=\sum_v n_v\log\max_i|x_i|_v$ for absolute logarithmic projective height. For a form take the height of its coefficient vector. Write $\delta_K=\log|\operatorname{Disc}K|/[K:\mathbb Q]$, and $N^{(1)}$ sums $\log N\mathfrak p/[K:\mathbb Q]$ once per finite prime of incidence after reduction. Put $\operatorname{rad}(m)=\prod_{p\mid m}p$, $T_0(x)=x$, $T_{j+1}(x)=2^{T_j(x)}$.

**Witt coordinates.** At prime $p$ a length-$s$ Witt vector has slots $X_0,\ldots,X_{s-1}$. Addition and multiplication reduce the integral polynomial laws making $w_j(X)=\sum_{i=0}^jp^iX_i^{p^{j-i}}$ additive and multiplicative in characteristic zero. Over $\mathbb F_p$ the resulting ring is $\mathbb Z/p^s\mathbb Z$. Give slot $j$ degree weight $p^j$ and energy $jp^j$, extended additively to monomials. The jet of a scalar polynomial $g$ at $z$ through weight $D$ is the formal expansion $g(z+\Delta)$ using Witt addition, modulo monomials of weight greater than $D$.

**Finite obstruction.** Fix Witt length $s\ge2$, probe count $b_0\ge2$, divisibility step $T_{\rm step}\ge1$, degree factor $C_*\ge1$, jet fraction $\rho>0$ and saving $0<\zeta\le1$. For sufficiently large $k$ and any fixed bounds on vector length and row-to-column ratio, there exist an integer $N\ge2$, $H_{\min}>0$ and $\Lambda>1$ such that $N$ heights with $H_1\ge H_{\min}$ and $H_{i+1}\ge\Lambda H_i$ cannot simultaneously support the following data over a totally imaginary field.

- Integer vectors $\|z_i\|_\infty\le e^{2H_i/k}$.
- For all sufficiently large multiples $T$ of the step, full-column-rank integral probes $S_{i,l}$ for $1\le l\le b_0$ on disjoint row blocks of polynomially bounded size, archimedean log norms $\le3TH_i$, and $\sum_v n_v\min_l\log\|S_{i,l}\|_v\le-\zeta TH_i$.
- At degree-one unramified places for arbitrarily large primes $p$, for each target $i_*$ a polynomial matrix $G$ of degree $\le C_*Tp^{s-1}$ killing $S_{i,1}-S_{i,l}$ at every $z_i$ and inverting $S_{i_*,1}$ at $z_{i_*}$ through Witt jet weight $\rho Tp^{s-1}$.

**Substitution lemma.** Substitution of Witt ring polynomials of ordinary degree at most $d$ for the input vectors multiplies the weighted degree of a scalar slot polynomial by at most $d$.

**Proof.** In the universal ghost equations each term for slot $j$ has weight $p^j$. Addition has slot weight at most $p^j$ and products of $d$ factors have slot weight at most $dp^j$ by homogeneity in the factors. Substitute monomial by monomial and reduce modulo $p$.

**Adelic comparison.** Over a totally imaginary number field, for $\theta>0$ a geometric price $H$ and distributions of local prices $P_v$ can be chosen with
$$
P_v(X)\le H(X)+\theta\log F_v(X),\qquad \sum_v n_v(EP_v(X)-H(X))\ge0,
$$
where $F_v$ is maximum entry norm at a finite place and Euclidean entry norm at infinity. Here $H$ ignores nonzero scalar multiplication. Each $P_v$ is additive on products and monotone under local maps of operator norm at most one. Scalar price is $\theta\log|a|_v$. Direct sums combine by $c\log(e^{x/c}+e^{y/c})$ with $c=W(S)$ at finite places and $W(S)+\theta/2$ at infinity.

**Proof outline of the obstruction.** Count weighted vanishing conditions, translate powers and project high-index loci to construct auxiliary polynomials. Witt substitution and equivariant polarization give packet coordinates. Coefficient pairing and box expansion yield robust decoding. The nonnegative local gaps $H(X)+\theta\log F_v(X)-P_v(X)$ have weighted expected sum at most $\theta\sum_v n_v\log F_v(X)$ by adelic comparison. Joint convexity and copying transport the probes to a distinguished position. Its saving produces a direct-sum gain of order $\log m$ in a test of $m$ copies. Group mismatches at each test position and control the two error flattenings. The gain exceeds the bounded overhead above $m$ times the one-copy price, a contradiction.

**Exceptional height ranges.** For $0<\eta<1$ at most $\exp\exp\exp(10^{12}/\eta)$ intervals $[2^{2^j},2^{2^{j+1}})$ contain primitive positive $a+b=c$ with $\log\operatorname{rad}(abc)\le(1-\eta)\log c$.

**Proof outline.** Encode a violating triple by small integer coordinates and three directions. Factor out prime powers to obtain local savings. The auxiliary-polynomial construction supplies the simultaneous jets. Selecting separated occupied intervals gives the forbidden list. If the obstruction forbids $N$ heights above $H_{\min}$ separated by ratio $\Lambda$, selecting every $1+\lceil\log_2\Lambda\rceil$-th occupied range after the threshold suffices. The quantitative bound requires explicit estimates for $N,H_{\min},\Lambda$ beyond the qualitative finite obstruction. Counting occupied ranges alone gives no bound on the last occupied index.

**Effective abc bound, assumed for the computability result.** For primitive positive $a+b=c$, $\epsilon>0$,
$$
c\le\max\{T_6(10^{15}(1+\lceil1/\epsilon\rceil)),\operatorname{rad}(abc)^{1+\epsilon}\}.
$$
**Corollary.** Given this cutoff, the least $K_\epsilon$ with $c\le K_\epsilon\operatorname{rad}(abc)^{1+\epsilon}$ for every such triple is computable for rational $\epsilon>0$.

**Proof outline.** Apply the assumed explicit threshold at $\epsilon/2$. Beyond both that cutoff and $2^{\lceil2+\epsilon\rceil}$ the ratio is at most $c^{-\epsilon/(2+\epsilon)}<2^{-\epsilon}$, already achieved by $(1,1,2)$. Enumerate smaller triples and compare integer powers after clearing the exponent denominator.

**Moving binary forms.** For $[K:\mathbb Q]\le d$, squarefree binary $F$ of degree $r\ge3$, $F(P)\ne0$ and $\eta>0$,
$$
(r-2-\eta)h(P)\le N_K^{(1)}(F,P)+O_{d,r,\eta}(1+h(F)+\delta_K).
$$

**Proof outline.** Failure supplies arbitrarily large separated heights with negligible coefficient and discriminant costs. Pass to splitting fields, control archimedean sizes of ideal factors and parameterize roots over integer coordinates. Impose vanishing on all branches and use Frobenius to isolate dependence on the roots. Pairwise determinants allow only one unusually small normalized factor per infinite place. Its cancellation gives the required local saving, contradicting the finite obstruction.

**Heights on marked curves.** For a smooth geometrically integral degree-$N$ genus-$g$ projective curve cut out scheme-theoretically by $F_i$, finite Galois-stable $D$, $P\in C(K)\setminus D$, put $H=1+\sum_i h(F_i)+\sum_{Q\in D}h(Q)$. Then
$$
((2g-2+|D|)/N-\eta)h(P)\le N_{D,K}^{(1)}(P)+O(H+\delta_K)
$$
uniformly for bounded field degree, ambient dimension, degrees, number of equations and marks, and fixed $\eta>0$.

**Proof outline.** Project finitely to the line, marking branch values and images of $D$. Apply the moving binary form inequality and remove the extra preimages using height bounds. Riemann–Hurwitz gives the stated coefficient. Exceptional fibers have height $O(H)$.

## Matrix multiplication and list distinctness

**Definitions.** $\omega_F$ is the infimum of exponents for formal arithmetic circuits multiplying square matrices over $F$. Gates compute identities of rational functions, with division only by nonzero rational functions. Network size counts vertices and external bits. Volume counts vertices and all wires. Write $\operatorname{vol}_k(T)$ for the minimum trivalent volume realizing $T$ over $k$. $D_w$ tests distinctness of $2^w$ words of $2w$ bits, $n_w=2w2^w$.

**Volume and compression bounds.** Over a finite field $k$, $\operatorname{vol}_k(D_w^{\otimes t})>tn_ww^\sigma$ for some $\sigma>0$, large $w$ and $1\le t\le2^w$. If $\omega_k<9/4$, each $\eta>0$ admits $\gamma>0$ such that a network of size $m\le n^{1.05}$ and $e\ge n$ external bits representing $V$ admits a network for $V^{\otimes d}$ of size
$$
\le d(mh^{-\gamma}+eh^\eta),\quad h=\lceil\log_2 n\rceil,\quad 1\le d\le n^{o(1)}.
$$

**Proof outline of the volume bound.** Put $h=w-1$, $N=2^h$. Two distinctness tests implement a tagged permutation. The first verifies distinct addresses $j_i$ by padding with disjoint dummy records. The second compares $(j_i,0,x_i,0)$ with a signed choice, at each $j$, between a reserve word of weight $1$ and $(j,0,y_j,0)$ of weight $-1$. Summing gives $\prod_j(1-1_{x_{\pi^{-1}(j)}\ne y_j})$. The cost for $t$ lists is $\le2V+O(tNh)$.

In the absence of ports, a fixed topology realizing permutations of $r$ bits with each destination uniform over $q$ choices has size $\Omega(r\sqrt{\log q})$. Pin the tags to independent uniform permutations, so $r=tNh$ and $q=N$. This yields $\Omega(tNh\sqrt h)$.

For fields with ports the argument uses the following lower-bound input. There is a family $U_\ell$ with $\ell$ external bits encoding signed sums of accepting paths of a polynomial-time universal verifier. It has polynomial single-copy size and $\operatorname{vol}_k(U_\ell^{\otimes j})>j\ell^{1+\delta}$ for some $\delta,\xi>0$ and $1\le j\le2^{\ell^\xi}$. Descent with tagged tests converts size $s$ and $e$ exterior bits to $d$ copies of size $O(d(sh^{-a}+e(\log h)^C))$ with $\log_2d=O((\log h)^2)$ for some $a>0$. Substitute batches of $t$ tests, padding the last at cost $O(tNh^{1+\sigma})$. Begin with $N^2$ copies and $\ell=\lceil h^b\rceil$ for $b>\max(2,2/\xi)$. If distinctness volume were $\le tn_ww^\sigma$, size per external bit would satisfy
$$
x'\le C'(h^{-a+\sigma}x+h^\sigma(\log h)^C+h^{1+\sigma-b}).
$$
For $0<\sigma<\min(a/4,b\delta/4,1/4)$ a fixed number of iterations brings this below $\ell^\delta$ while $j=N^{2+o(1)}$, contradicting the lower-bound input.

**Valued price.** For an additive nonarchimedean valuation $\nu$, integral maps have entries of valuation $\ge0$. At fixed scale $D>0$ require $p(0)=-\infty$, $p(1)=0$, monotonicity under integral restriction, $p(cT)=p(T)-\nu(c)$, product additivity and $p(\bigoplus T_i)=D\ln\sum_i e^{p(T_i)/D}$. An extension preserves prices on old sites with trivial added legs.

**Price extension.** For an old price $p$, let $\beta_p(T)$ be the supremum per copy of the old price after applying one integral linear functional per new site jointly across copies on tensor powers. Then $\beta_p(T)=\min_{\hat p}\hat p(T)$ over extensions. One extension satisfies all $\hat p(T_i)\le h_i$ iff $\beta_p(\bigotimes_j T_{i_j})\le\sum_jh_{i_j}$ for every finite list allowing repetitions.

**Proof outline.** Restriction and additivity give necessity. Separate an infeasible finite set of constraints by a weighted combination, approximate weights by multiplicities and contract the combined tensor power to contradict the list bound. Compactness passes to arbitrary families.

**Specialization and star inequality.** For a valued polynomial family let $P(u)$ be its price at a fresh generic parameter with the Gauss valuation (the minimum valuation of the coefficients). For a specialization $c$ in the valuation ring, $P(c)\le P(u)$. For centers $c_j$ with distinct residues, rational radii exponents $s_j,s_\infty>0$ and a uniformizing parameter $t$ of valuation one, the comparison used for analytic site motions is
$$
\sum_j\frac{P(c_j+t^{s_j}u)-P(u)}{s_j}+\frac{P(t^{-s_\infty}u)-P(u)}{s_\infty}\ge0.
$$
All endpoints must belong to the motion domain. The displayed expression bounds the center price by a weighted mean of prices on the branches.

**Tripod bound.** Over an algebraically closed field, for three points with distances $a_i+a_j$ and nonnegative arm lengths, the common-label price per unit log dimension satisfies
$$
D(a)\ge\sum_i a_i-\left(\sum_i a_i^{-1}\right)^{-1},
$$
where the reciprocal term is zero if any arm is zero. For a homogeneous tripod of rays, equality at one positive triple implies equality at every positive triple.

**Synchronization.** Under $\omega_F<9/4$, take polynomial tensor families $U_i(s)$ on the same affine parameter space, old sites and new sites. Let $\beta_H^{\rm gen}$ be the supremum assisted price on a dense open set of parameter choices. Jointly contracting the factors at each new site gives
$$
\beta_H^{\rm gen}\left(\bigotimes_i U_i(s_i)\right)=\beta_H^{\rm gen}\left(\bigotimes_i U_i(s)\right).
$$
The left side allows independent parameters. The right side uses one common parameter.

**Proof outline of compression.** Extend prices, lift by Gauss valuations and compare specialization with generic values by the star inequality. A nonconstant continuous translation-invariant analytic motion satisfying these inequalities forces rank $\ge n^{9/4}$ by displacement at its first moving scale and the tripod bound. Fusion and the sphere-price estimates give the incidence inequality below. Apply it to affine links for permutation routing. Stable sorting of $2^h$ records of $O(h)$ bits costs $O(2^hh^p)$ for some $1<p<2$, and of $w\ge h^a$ bits costs $O_\zeta(2^hwh^\zeta)$ for suitable $a>1$. Batch table evaluations, transpose at seams, bound auxiliary marks and reduce core width. Encoding the resulting transcript with unique consistency checks preserves its contraction. Descent gives the size inequality.

**Incidence inequality.** Under $\omega_F<9/4$ over algebraically closed $F$, place finite affine-plane points at sites $x_i$ with masses $a_i>0$, squared-distance barycenter $o=\arg\min_y\sum_i a_i d(y,x_i)^2$, $r_i=d(o,x_i)$ and $t_i$ incident secants (lines containing at least two of the points). For $K_L=\sup_{y\ne o}(\sum_{i\in L}a_ir_i\cos\angle_o(x_i,y))_+$,
$$
\sum_L K_L^2\le\sum_i(t_i-1)a_i^2r_i^2.
$$

**Proof outline.** Project the affine point $(u_i,v_i)$ to $u_is+v_i$. At a secant direction the corresponding slots coalesce. Apply simultaneous sphere pricing and optimize the first variation of each coalesced group. On a line the identity follows by expanding squares since each distinct pair occurs once and the weighted labels are centered.

**Conditional conclusion.** Assume the two network bounds and the upper bound that for every $\epsilon>0$ square multiplication has circuits of size $O_{F,\epsilon}(n^{9/4+\epsilon})$. Then $\omega_F=9/4$ over every field and every formal circuit at side $n\ge2$ needs at least $\lceil n^{9/4}/2\rceil$ nonscalar multiplications or divisions.

**Proof.** Sorting and checking neighbors gives size $O(n_ww^2)$ with one consistent witness per accepted input. Assume $\omega_k<9/4$, choose $0<\eta<\sigma$ and apply compression $J>2/\gamma$ times at fixed $n=n_w$. Size per external bit obeys $x_{j+1}\le h^{-\gamma}x_j+h^\eta$. Replication remains $n^{o(1)}$ and all sizes stay below $n^{1.05}$. Thus $x_J=O(w^\eta)$, contradicting the uniform volume lower bound. Finite specialization transfers a hypothetical shorter bilinear decomposition to a finite field. Expanding at a regular point on $A+uX,B+vY$ modulo $u^2=v^2=0$ shows each nonlinear gate adds at most two bilinear products. Hence rank $\le2q$ for $q$ such gates. Tensor powering a rank below $n^{9/4}$ would lower the exponent.

# STATEMENT

**Lemma 3.** This proves the analytic part of the argument for [[CLASSES|scalar-free wide networks]]. It uses the public and private decomposition of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]]. A rotation fixing the public observations lets us use affine constraints throughout the calculation. The only approximation lemma needed here is [[MARKED_SITE_SUMS]].

Take independent real standard Gaussian draws, exact arithmetic, and the final clamp $\operatorname{cl}(x)=\max(0,\min(2,x))$. Write $\varepsilon=N^{-1/2}$, $L=1+\ln N$, and let $\widetilde O$ allow powers of $L$. For arrays with $N$ rows put $[U,V]=U^\top V/N$, and let $\Pi_U$ project onto the column span of $U$.

# PROOF

## 1. Reference fields and the public data

The live operations before the final mean or row readout are vector draws, square matrix calls in either orientation, and coordinatewise additions, products and maxima with fixed rational coefficients. Treat the final row as a vector. Every square matrix in a call has been scaled by $\varepsilon$.

At one reference site let $c,z$ be two lists of independent standard normal variables. Initially $c$ contains model vector and row entries, and $z$ contains fresh vector and row entries. We append variables to these lists. Use $E_0$ for expectation at the reference site and $P$ for integration over $z$ alone. A field is a fixed function of these variables, evaluated at the actual site values $c_i,z_i$ when running the program. The actual site values need not be independent. For the reference inner product write $(f,g)_0=E_0(fg)$, also entrywise for lists of fields.

For each square matrix and orientation maintain input lists. At a model matrix split the input field $f$ into $Pf$ and $f-Pf$. Orthogonalise the two parts in the reference inner product against the earlier public and earlier private inputs, respectively. Retain each nonzero remainder divided by its norm. At a fresh matrix orthogonalise $f$ against one private list, without centring. Thus inputs of a fixed matrix and orientation are orthonormal. At a model matrix every private input satisfies $Ph=0$.

For a retained input $h$, write its response in the form
$$
r+y,\qquad r=\sum_j h_j E_0(h y_j).
\tag{1}
$$
Here $h_j$ are the earlier inputs on the opposite side of the same matrix, of the same kind (public or private), with corresponding responses $r_j+y_j$. Append a new reference normal $y$ to $c$ for a public input and to $z$ otherwise. In the actual run $y$ means the actual response minus $r$. Any discarded remainder vanishes pointwise because its field is continuous and the reference distribution has full support. Thus reassembling the responses by the Gram–Schmidt coefficients is an identity for every numerical realisation. By induction all fields are tame in the sense of [[MARKED_SITE_SUMS]], since $P$ preserves the growth and difference bounds. At fixed $c$ they are continuous piecewise polynomials in $z$ with the sign tests and continuous coefficients required there.

Public inputs depend only on earlier public variables, so make all public queries first. This leaves the identities unchanged. Each private response at a model matrix has zero $P$-mean in the reference law by (1). In particular, opposite public and private inputs and responses have zero cross inner products. Also $E_0(h r_j)=0$ for an earlier opposite response, because $r_j$ uses only earlier inputs on the side of $h$. These facts explain the coefficients in (1).

Write $C=(c_i)_{i\le N}$ for the actual public data. This is a function of the model. For a mean let $o$ be the field being averaged, and for a row readout let $o$ be the row entry times the input field. Put $\bar o=E_0o$, which is zero for a row because the row is used only in the final readout. Then
$$
T=\varepsilon\sum_i(o_i-\bar o),\qquad
S=s_N+\rho_N T,\qquad
(s_N,\rho_N)=
\begin{cases}
(\bar o,\varepsilon)&\text{mean},\\
(0,1)&\text{row}.
\end{cases}
$$
Set
$$
F=\psi_N(T),\qquad
\psi_N(x)=\frac{\operatorname{cl}(s_N+\rho_N x)-\operatorname{cl}(s_N)}{\rho_N}.
\tag{2}
$$
In particular $|\psi_N(x)|\le\min(|x|,2\sqrt N)$ and $\psi_N$ is $1$-Lipschitz. The output equals $\operatorname{cl}(s_N)+\rho_N F$.

## 2. What is left after conditioning

For a scaled Gaussian matrix $A$ let $Y=AU$, $Z=A^\top V$ be the already known answers. Its conditional law is
$$
A=H+\varepsilon(I-\Pi_V)G(I-\Pi_U),\qquad
H=Y(U^\top U)^{-1}U^\top+V(V^\top V)^{-1}Z^\top(I-\Pi_U),
\tag{3}
$$
with $G$ a new standard Gaussian matrix. Use actual spans if a list is dependent, and omit empty terms. The observations fix $A\Pi_U$ and $\Pi_V A(I-\Pi_U)$. The remaining block is independent by Gaussian orthogonality. This is the conditioning calculation of Lemma K.9 in [[resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md|Tensor Programs III]]. For adaptive calls, condition in time order. Given the past, the next direction is fixed and only a further orthogonal part of the remaining Gaussian block is revealed. This also proves conditional independence of the remaining blocks of interleaved matrices.

Use (3) after all public calls, writing $U_0,V_0$ for the public input lists. Given $C$, the residual matrices $G$ for all model matrices can be taken independent of one another and of $C$. Write $G$ also for the whole tuple. Then
$$
f_C(G)=E[F\mid C,G]
$$
is the conditional mean of $F$ given the model. The extra entries filling the projected-out parts of $G$ do not enter this mean.

### Coupling two runs

For $0\le t\le1$ take either sign of $s$ with $s^2=2t(1-t)$. Use the orthogonal matrix
$$
R=
\begin{pmatrix}
t&1-t&s\\
1-t&t&-s\\
-s&s&2t-1
\end{pmatrix},\qquad
p=(1,1,0)^\top .
\tag{4}
$$
Direct multiplication gives $RR^\top=I$ and $Rp=p$. For each shared matrix draw three independent residuals $G_1,G_2,G_3$ and form the triple
$$
D_j=p_j H+\varepsilon(I-\Pi_{V_0})G_j(I-\Pi_{U_0}).
$$
Here $H$ uses the public observations only. Run one uses the first component of $D$, run two the first of $RD$. Both have the correct public answers. In the two frames the entire list of public answers has the same form, namely $p$ times each public answer. The active residuals are $G_1$ and $tG_1+(1-t)G_2+sG_3$. Thus their entrywise correlation is $t$ since $(1-t)^2+s^2=1-t^2$.

Use independent fresh data and matrices in the two runs. Make all private calls of run one, then all those of run two. At each private call to a shared matrix reveal the answer of **all three** components on the same input, in the current frame. Only the first component enters the program. The other two answers are auxiliary fields with $r=0$, each represented by its own independent normal in the reference law. When changing frames apply $R$ to all three earlier answers. This works for transpose calls as well. Observing the same directions in all components makes the remaining Gaussian blocks conditionally independent in either frame, by (3) and orthogonality. This remains valid at $t=1$.

For a single run use just (3), with no auxiliary observations. For either run a fresh matrix has no public block and no auxiliary observations.

### One step in either calculation

Orient the current matrix so the new call is forward, and let $h$ be its input. Let $U,V$ include all previous inputs on the same and opposite sides, including the public ones. Let $Y,Z$ be the previous full answers for the component now observed, in its current frame. For a simultaneous triple use the lists from before the triple for all three components. Write
$$
\begin{aligned}
\Lambda&=[V,V],& a&=[U,U]^{-1}[U,h],&
h^\circ&=h-Ua,& v&=[h^\circ,h^\circ],\\
w&=\varepsilon^{-1}\big([Z,h]-[V,r]\big),&
b&=(I-\Pi_V)Ya,&
d&=\varepsilon V\Lambda^{-1}w+b.
\end{aligned}
\tag{5}
$$
The conditional response variable satisfies
$$
y=d+\sqrt v\,(I-\Pi_V)\xi,\qquad \xi\sim\mathcal N(0,I_N).
\tag{6}
$$
Indeed (3) gives mean $Ya+V\Lambda^{-1}[Z,h^\circ]$ for the raw answer. Use $[Z,U]=[V,Y]$ and $r\in\operatorname{span}V$, then subtract $r$. The covariance in (6) follows from the residual block. The new $\xi$'s for a triple are independent. Public generation obeys the same formula with only earlier public queries.

Population brackets mean $E_0$ in place of site averages. With these brackets $[U,U]=[V,V]=I$, $[U,h]=0$ and $[h,h]=1$. In two runs the private inputs to a shared matrix are orthogonal across runs by conditional centring and independence given the public variables. At a fresh matrix only one run occurs. The population value of $[Z,h]-[V,r]$ is zero. For active same-run answers this follows from (1) and the orthogonality of $h$ to earlier same-side inputs. Opposite answers from the other run are rotated combinations of conditionally centred fields, hence orthogonal to $h$. A same-run auxiliary answer is a reference normal unused in $h$, and public terms against a private model input vanish by conditional centring.

The exact constraint on the new answer is
$$
u:=\varepsilon V^\top y=w.
\tag{7}
$$
This is $V^\top(y+r)=Z^\top h$, valid even for dependent input lists. Because we stored full answers in both frames, $w$ is a linear combination of **earlier centred sums**, with coefficients polynomial in $t,s$. There are no empirical inverses in (7).

## 3. The finite list of sums

For any listed field $g$ write
$$
m_C(g)=\varepsilon\sum_i\big(Pg(c_i)-E_0g\big),\qquad
X(g)=\varepsilon\sum_i\big(g(c_i,z_i)-Pg(c_i)\big).
$$
In two runs $z$ includes both runs and the auxiliary variables. Put $\delta(g)=m_C(g)+X(g)$, so every bracket of fields $f,g$ equals $E_0(fg)+\varepsilon\delta(fg)$. Use $\delta(U,h)$ for the column of deviations of products of the fields of $U$ with $h$, and the same notation for other lists. In particular $T=m_C(o)+X(o)$.

**Concentration.** For any fixed finite list of tame tests and any fixed $q>0$, there is a good set of $C$ of probability $1-O(N^{-q})$ on which the public coordinates and the $m_C(g)$ are $O(\sqrt L)$. The public deviations are also tight as $N$ varies. For such $C$ all private coordinates and $X(g)$ are $O(\sqrt L)$ except on conditional probability $O(N^{-q})$, with the constants uniform over (4). The requirement is a uniform probability bound for each rotation.

Here are the details. For independent standard normal rows, truncate all coordinates at $A\sqrt L$. Gaussian tails and polynomial growth make the truncation errors smaller than any prescribed power of $N^{-1}$ for large fixed $A$. For a fixed centred test the truncated summands are bounded by a power of $L$ and their total variance is $O(N)$. Bernstein's inequality at $A'\sqrt{NL}$ proves the asserted bounds for independent rows. Chebyshev gives tightness. Given good public rows the same argument applies to independent reference private rows since empirical averages of sufficiently high powers of $1+\|c_i\|$ are bounded. For the finitely many required powers include those powers among the public tests.

For the actual law first use (6) in public generation, coupling each response with its innovation $\xi$. At every stage, with $\Xi_i$ the list of independent initial normals and innovations at site $i$, the difference between a response variable and its innovation is bounded by
$$
K\varepsilon\sqrt L(1+\|\Xi_i\|)^K
\tag{8}
$$
except on probability $O(N^{-q})$. Indeed this estimate at earlier stages and the tame difference bounds change each needed empirical average by $O(\varepsilon\sqrt L)$, using bounded empirical averages of higher powers of the independent rows. The independent-row bounds and the population values in (5) thus give bounded inverses, $a=O(\varepsilon\sqrt L)$, $v=1+O(\varepsilon\sqrt L)$ and $w=O(\sqrt L)$. The coefficients of $d$ in earlier columns are $O(\varepsilon\sqrt L)$. Conditionally the coefficients of $\Pi_V\xi$ in $V$ have covariance $\Lambda^{-1}/N$, so satisfy the same bound outside the required tails. Substitution in (6) proves (8) at the new stage with a larger $K$. The induction involves only finitely many tests, stages and powers because the program is fixed. Using tight random constants instead of the factors $O(\sqrt L)$ in the estimates for deviations and projection coefficients gives tightness of the public deviations by the same induction.

Apply this argument conditionally to the private stages, including $c_i$ in the growth envelope in (8). Use the good public estimates on the conditional means of every test. All rotation coefficients have magnitude at most one. This proves the concentration claim. Additional finitely many public tests can be required with their own constants while retaining the earlier bounds. In particular the public box and conditional moment conditions in [[MARKED_SITE_SUMS]] hold.

**Choice of coordinates.** Collect $o$ in each run, the local products for (5), and the products needed for the norms and inner products below. Expand rotations into coefficients and unrotated columns before listing these functions. Include each product as soon as both its factors are available. Centre all functions by $P$, and use an orthonormal basis of their span in $E_0$, extending it in chronological order. Relations are pointwise by continuity. Denote the resulting vector of $X$-coordinates by $\mathcal X$. Every bracket of fixed fields needed at a step is its population value plus $\varepsilon$ times an affine function of earlier $\mathcal X$-coordinates. Brackets involving projections are rational in these, for instance
$$
v=[h,h]-[U,h]^\top[U,U]^{-1}[U,h].
$$

At each new response variable $y$, take a population orthonormal basis $(V,B)$ of the span of $V$ and all possible unrotated columns supplying $Y$, starting with $V$. Also include all pairwise products of these earlier fields before the response. At the response, insert first the block
$$
u=X(yV),\qquad u'=X(yB),\qquad
\zeta=X\big((y^2-1)/\sqrt2\big).
\tag{9}
$$
Column products here are taken entrywise with $y$. These scores already form an orthonormal block orthogonal to the past, since $y$ is a new independent normal in the reference law. They are $P$-centred, so $u$ is exactly (7), $u'=\varepsilon B^\top y$ and $\zeta=\varepsilon(\|y\|^2-N)/\sqrt2$. Complete the basis with each stage's other products by Gram–Schmidt. For a triple the three initial blocks use only pre-triple columns, so they may be inserted successively. The list of basis functions is fixed independently of the rotation.

For two runs choose the basis to respect the following orthogonal decomposition after centring by $P$. Each run has a subspace consisting of its own active functions of the public and private variables. These two subspaces are orthogonal by conditional independence in the reference law. A product of conditionally centred inputs or responses from different runs is orthogonal to both. Terms containing an auxiliary normal linearly with an active factor, and centred products of auxiliary normals, are orthogonal to both as well. This exhausts the needed products. Indeed for a shared matrix, each column in the unrotated lists is public, conditionally centred in one active run, or a single auxiliary normal. Fresh matrix products occur only within a run. Thus in constructing $(V,B)$ keep the public columns, the two runs' centred columns and the auxiliary columns in their separate subspaces. For an active $y$ its products with public and own-run columns are single-run scores. The other products in (9) are orthogonal to the two active subspaces, apart from the active quadratic score which belongs to its own run. For an auxiliary $y$ the entire new block is orthogonal to both active subspaces.

## 4. Expansion lemma

Fix any nonnegative integer $J$. On good $C$ the following conditional expectations have expansions
$$
\sum_{j=0}^J\varepsilon^j A_j+\widetilde O(\varepsilon^{J+1}).
\tag{10}
$$

- In one run take $F$, $F^2$, or $F$ times finitely many site marks as in [[MARKED_SITE_SUMS]] and a fixed rational function of the listed brackets with denominators nonzero near their population values. Use a bounded cutoff for the rational function away from that neighbourhood.
- In two runs take $F_1F_2$. The error is uniform over (4), and every $A_j$ is a polynomial in $t,s$ of bounded degree, with $\widetilde O(1)$ coefficients.

In one run the coefficients are $\widetilde O(1)$ and the mark partition and singleton rules of [[MARKED_SITE_SUMS]] apply without alteration. At order zero the rational function takes its population value and the marks give their joint product-law moment given $C$. The factor contributed by $F$ or $F^2$ is the expectation of $\psi_N$ or $\psi_N^2$ at
$$
\mu_C+\lambda Z_*,\qquad Z_*\sim\mathcal N(0,1),
\tag{11}
$$
where $\mu_C$ is a fixed linear combination of public deviations and $\lambda\ge0$ is constant. In two runs the leading expectation uses two independent copies of (11) given $C$.

The one-run coefficients are computable by finite power series arithmetic, empirical sums of conditional moments, and fixed-dimensional Gaussian integrals of polynomials times the unchanged factors $\psi_N$ or $\psi_N^2$ of affine forms. This description includes the local coefficients attached to marked labels.

### Proof by a change of measure

Fix $C$. In the product reference law the private site variables, including all response variables $y$, are independent standard normals. In the true law enforce the conditional responses (6) in their time order. The initial vector and row draws have the reference law in both cases.

Use a Lipschitz cutoff equal to one on $\|\mathcal X\|\le K\sqrt L$ and zero beyond $2K\sqrt L$. Concentration makes the omitted contribution smaller than any prescribed power of $N^{-1}$ for large $K$, by Cauchy–Schwarz. To justify this for marks, the actual responses before subtracting (1) are ordinary matrix products, including for the auxiliary observations. For good $C$, (3) and bounded public Gram inverses give polynomial bounds in $N$ on any fixed moment of every field. On the cutoff support all needed Gram matrices are near $I$ and $v$ is near one.

Temporarily perturb (6) by adding $\varepsilon V\Lambda^{-1}\sigma\eta$, with $\sigma=N^{-D}$ and $\eta$ a new independent standard normal vector of dimension the number of columns of $V$. Use (5) as written on this perturbed past. If a required Gram eigenvalue or $v$ leaves $[1/2,2]$, use an independent reference response instead. This fallback never applies on the support for large $N$. The perturbed process has polynomial bounds on fixed moments uniformly for $\sigma\le1$, by induction using the bounded inverses and polynomial growth. Couple the two processes using the same innovations. On the inner window, with all initial normals, innovations and perturbing normals bounded by a large multiple of $\sqrt L$, the maps in (5)–(6) are Lipschitz with constants polynomial in $N$ on a slightly larger neighbourhood. Induction bounds the total change by $N^{O(1)}\sigma$. The complementary probability can be made arbitrarily small polynomially as just shown. Thus taking $D$ sufficiently large gives the specified accuracy for all the expectations, cutoffs included.

Let $\phi_{\Gamma}$ denote a centred Gaussian density of covariance $\Gamma$ and let $a_V$ be the column count of $V$. In the reference law $u$ has covariance $\Lambda$ conditionally on the past. In the perturbed law $u=w+\sigma\eta$. In both laws $u$ is conditionally independent of the orthogonal part of $y$, whose mean and variance on this subspace change from $0,I$ to $b,v I$. The conditional likelihood ratio is therefore
$$
\frac{\phi_{\sigma^2 I}(u-w)}{\phi_\Lambda(u)}
\exp\left(
-\frac{N-a_V}{2}\log v
+\frac{1-v^{-1}}2\big(N+\sqrt{2N}\,\zeta-u^\top\Lambda^{-1}u\big)
+\frac{\langle b,y\rangle-\|b\|^2/2}{v}
\right).
\tag{12}
$$
Omit the density ratio for empty $V$. The identity $\|(I-\Pi_V)y\|^2=\|y\|^2-u^\top\Lambda^{-1}u$ gives the middle term. All quantities are functions of $\mathcal X$ and $C$, since $b$ is in the span of $(V,B)$ with coefficients given by earlier brackets.

On the support, $v-1$, $\Lambda-I$ and $a$ are $O(\varepsilon\sqrt L)$, and $w$ and the scores are $O(\sqrt L)$. The exponent is $O(L)$. In fact the terms linear in $N(v-1)$ cancel, while $\langle b,y\rangle=O(L)$ by (9) and the coefficient bound on $b$. Each factor in (12), with its first derivatives, is bounded by a power of $N$ there, including the narrow density for fixed $D$. Hence the product of the ratios, cutoff, rational factors and output tests is a test of the allowed size and Lipschitz constant in [[MARKED_SITE_SUMS]]. The marks are handled by the weighted law in that lemma. Apply it to sufficiently high accuracy **before** expanding any likelihood. The likelihood formula on the support also suffices for the fallback recursion, since on that support all the earlier bracket tests pass.

### Removing the constraints

The density supplied by [[MARKED_SITE_SUMS]] contains a standard normal density for each $u$. In the integral substitute successively
$$
u=w(\mathcal X_{\mathrm{earlier}},C)+\sigma\eta .
$$
This is triangular. The Jacobian $\sigma^{a_V}$ at each block cancels the narrow density's normalisation, leaving the standard density of $\eta$ and the ratio $\phi_I(u)/\phi_\Lambda(u)$. The latter has logarithm
$$
\tfrac12\log\det\Lambda+\tfrac12u^\top(\Lambda^{-1}-I)u.
\tag{13}
$$

We can now set $\sigma=0$ to the required accuracy. In fact $w$ is affine with bounded coefficients on the earlier coordinates, so the arguments of all remaining factors move by at most $O(\sigma\sum\|\eta\|)$. After removing the narrow densities the integrand on the slightly enlarged window has supremum and Lipschitz constant at most $N^{C_0}$ for some $C_0$ independent of $D$, up to fixed powers of $L$. This follows from (12)–(13) and the polynomial bounds for the $Q_j$ of [[MARKED_SITE_SUMS]]. The unconstrained coordinates range over a box of volume a power of $L$ on the support. Truncating $\eta$ at a sufficiently large multiple of $\sqrt L$ costs arbitrarily little by Gaussian tails. For the other $\eta$ the Lipschitz estimate applies whenever either integrand is nonzero. One can thus choose the window first, then $D$ large, then the accuracy of the marked expansion. Its finite additional polynomial factors cost only powers of $L$. The constrained coordinates are now **exactly** $u=w$, with no powers of $\varepsilon$ left to expand in that substitution.

### The leading measure

Let $Y$ denote the full earlier answers for the current component as in (5), and set
$$
D_*=(B,Y)_0\,\delta(U,h),\qquad v_1=\delta(h^2).
$$
Here $(B,Y)_0$ is the matrix of reference inner products. These are linear in the earlier sums and public deviations, with coefficients polynomial in the rotation entries. From (5),
$$
a=\varepsilon\delta(U,h)+\widetilde O(\varepsilon^2),\qquad
v=1+\varepsilon v_1+\widetilde O(\varepsilon^2),\qquad
b=\varepsilon B D_*+\widetilde O_{\mathrm{coef}}(\varepsilon^2).
\tag{14}
$$
The last error is in the coefficients in the $(V,B)$ basis. It follows by projecting $Y$ off $V$ at population values. All Gram inverses here expand about $I$.

The order zero term of (13) is zero. The order zero term of the exponent in (12) is
$$
D_*^\top u'-\tfrac12\|D_*\|^2+
v_1\zeta/\sqrt2-v_1^2/4 .
\tag{15}
$$
Indeed (9) and (14) give the first two terms. For the others use
$$
-\tfrac N2(\log v-1+v^{-1})=-\tfrac N4(v-1)^2+O(N|v-1|^3).
$$
The remaining coefficients through any fixed order are polynomials in the sums, public deviations and rotation entries. The analytic functions of $v$ and $\Lambda$ have bounded derivatives on the window about $1$ and $I$. Taking two extra Taylor orders covers the prefactors $N=\varepsilon^{-2}$. After extracting (15), exponentiating the other terms gives a relative remainder $\widetilde O(\varepsilon^{J+1})$ through order $J$, uniformly on the window, since the correction to (15) is $\widetilde O(\varepsilon)$.

Combine (15) with the reference standard densities of the free coordinates. It translates their conditional means, with unit conditional variances. Equivalently, the leading integral is evaluation in chronological order by the rules
$$
u=w,\qquad u'=D_*+\xi',\qquad \zeta=v_1/\sqrt2+\xi_0,
\tag{16}
$$
with fresh independent standard normals $\xi',\xi_0$ at each step. Every other free coordinate is a new standard normal. This is a probability measure because each translation depends only on earlier coordinates. The triangular affine map on the free coordinates has unit diagonal. Its coefficients are bounded and polynomial in the rotation entries, and its shifts are linear in the public deviations.

Consequently all terms can be integrated without the cutoff at the stated accuracy. Choose the cutoff radius larger than the bound on the leading shifts and the fixed linear amplification of the Gaussian innovations, by a sufficiently large constant factor. Gaussian tails then dominate any required power of $N^{-1}$ times the fixed powers of $L$ from the correction polynomials. This choice only involves the leading shifts and the desired accuracy. The leading measure has mass one, so terms above $J$ and the relative remainders contribute $\widetilde O(\varepsilon^{J+1})$. The mark rules follow because the likelihood and substitutions have no dependence on marked labels. At order zero the joint reference moment of the marks is constant in the free scores.

### Independence of the active parts at leading order

For an active query of run two on a shared matrix, consider (16) in the single-run subspace of run two.

- For each column of $V$ that is public or from run two, the corresponding component of $w$ in (5) involves the public or own-run opposite answer, $h$ and $r$. These have the same expressions as in a single run because $Rp=p$.
- In $D_*$ take a row of $B$'s inner-product matrix arising from a public or own-run field. Every column of $Y$ belonging to run one is a rotated combination of conditionally centred run-one and auxiliary fields. Its reference inner product with this row is zero. The other columns of $Y$ and their $\delta(U,h)$ use only the public and own-run fields.
- The shift $v_1$ uses $h$ alone.

Thus the active single-run scores use only earlier scores from the same subspace and the fixed public data. The argument for run one uses the original frame, and a fresh matrix is internal to its own run. Other free single-run coordinates in (16) are independent reference normals. The active subspaces can be chosen with exactly the single-run bases, since the extra columns from the other run and the auxiliary columns are orthogonal to them. Therefore the two active parts use disjoint innovations and have the same leading law as a single run, independently of $t,s$.

In particular $T=m_C(o)+X(o)$ has (11) as its leading law, since it is affine in the active scores. All other coordinates in (16) are affine in independent normals with coefficients polynomial in $t,s$. The factors $\psi_N(T_i)$ are left unchanged and their arguments in this representation are independent of $t,s$ as functions of the innovations. Thus integrating the polynomial corrections against them gives polynomials in $t,s$ of bounded degree. In one run these are exactly the fixed-dimensional Gaussian integrals described after (11). This proves (10). $\square$

# RELATION TO MOTIVATION

This lemma is part of the proof of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]].

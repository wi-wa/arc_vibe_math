# STATEMENT

**Theorem 46.** Take the depth-one ReLU network of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]]. In the [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|sign experiment]] with any fixed dyadic $0<p<1$, draw one training input $T$ from the hidden environment. From independent unscaled Gaussian weights $A,a$ take one simultaneous unit step
$$
 S_{A,a}(x)=a^\top( Ax/\sqrt N)_+/\sqrt N,\qquad
 \ell(A,a)=\tfrac12(S_{A,a}(T)-1)^2,\qquad
 (A',a')=(A,a)-\nabla_{A,a}\ell .
$$
Use [[GRADIENT_ARCHITECTURE|gradient arithmetic]] with $\max(t,0)$, derivative zero at a tie, and the [[LOOP_PROGRAM|final clamp]] at inference.

The reference architecture is [[REGULAR|regular]]. For every fixed $k\ge0$ one advice-free record of $O_k(N^2\log(N+1))$ bits computed from the trained weights serves the reference, matched and independent tests. On each test $V_e$ has a positive limit and $a_e=\widetilde O(V_eN^{-k-1})$. The total work including printing is
$$
 c+s+d =
 \begin{cases}
 \widetilde O(N^2) & k=0,1,\\
 \widetilde O(N^{2+\lceil k/2\rceil})\ \text{or}\quad
 \widetilde O(N^{9/4+\lfloor(k-1)/2\rfloor+\delta}) & k\ge2
 \end{cases}
$$
for any fixed $\delta>0$. The same upper bounds hold at initialization and for the readout-only step. For the simultaneous step, omitting the disclosure leaves a positive limiting lower bound on risk on both nonreference tests, even with full access to the trained weights. On the matched test this holds even given $T$ and the initial weights.

**Decoder budget.** The displayed costs also bound $d$ since the public responses and contractions are computed after disclosure. This gives short decoding at $k=0,1$ and total-budget transfer at every order. The initialization case is a control.

# PROOF

The decoder applies an initialization estimate directly to the supplied weights. The training example appears only in the proof. Section 1 transports sufficiently strong tails through the update. Sections 2–3 obtain such tails for a cheap scalar calculation. Section 4 obtains them for the Wick expansion by comparing two truncations. Sections 5–6 check noise, numerical errors and cost.

## 1. Comparing the trained and initialized laws

Let $A\in\mathbb R^{N\times N}$ and $a\in\mathbb R^N$ have independent standard Gaussian entries. Write $Y$ for any one of the three disclosures and $T$ for the training example. Given $Y=y$, the coordinates of $T$ are independent, each a standard normal or a prescribed sign times an absolute standard normal, independently of $(A,a)$. In the independent and reference tests all are standard normal. Indeed there is just one training draw. Equivalently, in the matched test draw the training signs $\tau$ first, then independent $J_i\sim{\rm Bernoulli}(p)$ and report $(J_i,J_i\tau_i)$. Conditioned on the whole training example the $J_i$ still have this product law. These descriptions hold on the quantile tape as well, with the sign taken before rounding.

For $\rho(x)=x_+$ put
$$
 h=\rho(AT/\sqrt N),\qquad I_i=\mathbf1_{\{(AT)_i>0\}},\qquad
 R=a^\top h/\sqrt N-1.
$$
For exact real arithmetic the updated pair is $W_R$, where for deterministic $r$
$$
 W_r=(A_r,a_r),\qquad
 A_r=A-\frac rN(a\odot I)T^\top,\qquad
 a_r=a-\frac r{\sqrt N}h. \tag{1}
$$
This follows from the two derivatives of the same unupdated score, using the zero derivative at a tie. Thus
$$
 S_{W_R}(x)=\frac1{\sqrt N}\left(a-\frac R{\sqrt N}h\right)^\top
 \rho\left(\frac{Ax}{\sqrt N}-\frac R{\sqrt N}(a\odot I)\frac{T^\top x}{N}\right).
 \tag{2}
$$

Let $E_N(w,y,\xi)$ be a discrepancy with independent auxiliary randomness $\xi$. Suppose under initialization independent of $Y$, for each fixed $B>0$,
$$
 \Pr\{|E_N((A,a),Y,\xi)|>C_B(1+\log N)^{C_B}N^{-\gamma}\}
 \le C_B N^{-B} \tag{3}
$$
for a fixed $\gamma>0$. An averaged bound over $Y$ suffices. Suppose further that at each good point of (3) the discrepancy is polynomially Lipschitz in $w$ at fixed $y,\xi$, within an inverse-polynomial radius. The two polynomial exponents must be fixed independently of $B$. One can include failures of this continuity condition in the exceptional set of (3).

Then (3) holds with $W_R$ in place of $(A,a)$, with new constants. In particular a bounded discrepancy retains a squared error of $\widetilde O(N^{-2\gamma})$. No algorithm needs access to $T,R,h$ or $I$.

### The averaged likelihood

Write $P$ for the joint initialized Gaussian law. For fixed $r,y$ let $Q_{r,y}$ be the subprobability law of (1) conditional on $Y=y$, restricted to $\mathcal T=\{1/2\le\|T\|/\sqrt N\le2\}$. For absolute $c,C>0$ and $|r|\le c\sqrt N$,
$$
 \int\left(\frac{dQ_{r,y}}{dP}\right)^2\,dP
 \le \exp(Cr^2)+\exp(-cN) \tag{4}
$$
uniformly over all descriptions for sufficiently large $N$.

Fix $T$ in the restriction, put $v=T/\|T\|$ and $\lambda=r\|T\|/N$. In a row take the parallel coordinate $z=A_i v$ and the readout $b=a_i$. The orthogonal coordinates stay fixed. For $z\le0$ the map is the identity. For $z>0$ it multiplies the column $(z,b)$ by
$$
 L_\lambda=\begin{pmatrix}1&-\lambda\\-\lambda&1\end{pmatrix}.
$$
The two images can overlap or leave a gap. At the **output** coordinates $x=(z,b)$ the likelihood relative to a standard Gaussian pair is
$$
 \ell_\lambda(z,b)=\mathbf1_{z\le0}
  +\mathbf1_{z+\lambda b>0}\,(1-\lambda^2)^{-1}
     \exp\big((\|x\|^2-\|L_\lambda^{-1}x\|^2)/2\big).
 \tag{5}
$$
Both preimages contribute when present. For sufficiently small absolute $\lambda_0$ and $|\lambda|\le\lambda_0$,
$$
 |\ell_\lambda(z,b)-1|\le
 \mathbf1_{|z|\le|\lambda||b|}+C|\lambda|(1+\|x\|^2)
                                    \exp(\|x\|^2/32). \tag{6}
$$
Indeed $L_\lambda^{-1}$ and its derivative are bounded near zero, the quadratic exponent is $O(|\lambda|\|x\|^2)$ and the changed indicator can differ from $\mathbf1_{z>0}$ only in the displayed strip. Shrink $\lambda_0$ before applying the mean value bound. It follows that $\mathbb E(\ell_\lambda-1)^2\le C|\lambda|$ since the strip has probability at most $2|\lambda|\mathbb E|b|/\sqrt{2\pi}$.

For a second direction $v'$ with $\eta=v^\top v'$, the two parallel coordinates $z,z'$ in the same base row are standard bivariate normals of correlation $\eta$, independent of the **common** $b$. If $|\eta|\le9/10$, then
$$
 \left|\mathbb E[\ell_\lambda(z,b)\ell_{\lambda'}(z',b)]-1\right|
 \le C|\lambda\lambda'|. \tag{7}
$$
Each likelihood has mean one, so center both. The joint density is bounded by $C\exp[-(z^2+{z'}^2+b^2)/4]$ since the two eigenvalues of the pair covariance lie in $[1/10,19/10]$. In (6) the product of the smooth bounds is integrable with the claimed factors. For one strip integrate its coordinate over an interval of length $2|\lambda||b|$, keeping the other smooth bound. For two strips use the product of their lengths. This proves (7). For all $\eta$, including the singular endpoints, Cauchy–Schwarz gives $C\sqrt{|\lambda\lambda'|}$ on the right. In particular, squaring at a single fixed training input can lose a first-order boundary term per row.

Take independent copies $T,T'$ conditional on $y$. Both lengths concentrate, since the squares of their coordinates are iid Gaussian squares. Also
$$
 0\le N^{-1}\mathbb E[T^\top T'\mid y]\le2/\pi<9/10.
$$
The variables $T_iT'_i$ are independent across $i$ and have uniformly bounded exponential moments of the absolute value near zero, by $2|T_iT'_i|\le T_i^2+{T'_i}^2$. Their centered moment generating functions are at most $e^{Ct^2}$ for small $|t|$ by Taylor's inequality. The same holds for the squares. Applying the exponential bound to the three averages at sufficiently small fixed tolerance shows that $\mathcal T$ fails or $|\eta|>9/10$ with probability at most $Ce^{-c_1 N}$, uniformly in $y$.

Conditional on each fixed input the rows are independent for the frozen map. By Tonelli the squared norm of the averaged subdensity equals the expectation over $T,T'$ of the two restriction indicators times the $N$th power of the single-row overlap in (7). On the separated event this power is bounded by $(1+Cr^2/N)^N$. On its complement the unrestricted overlap bound gives at most $\exp(C|r|\sqrt N)$ inside the expectation. Choosing $c$ small absorbs this in the exponential probability and ensures both $|\lambda|,|\lambda'|\le\lambda_0$. This proves (4). The readout-only update has matrix $\left(\begin{smallmatrix}1&0\\-\lambda&1\end{smallmatrix}\right)$ on the positive half. The branch condition stays $z>0$ and the same proof applies without a changed strip.

### Substitution of the random residual

Fix a desired failure exponent $D$. On $\mathcal T$, $\|h\|/\sqrt N\le4$ except with probability $Ce^{-cN}$ by conditioning on $T$ and using independent row normals. Given $A,T$, $R+1$ is normal of variance $\|h\|^2/N$. Thus $|R|\le C_D\sqrt{1+\log N}$ except with probability $O_D(N^{-D})$. Also restrict the entries of $A,a,T$ to $[-N,N]$ with exponentially small failure. The speed in Euclidean norm of (1) over this interval is bounded by a fixed power of $N$. The two speeds are $\|a\odot I\|\|T\|/N$ and $\|h\|/\sqrt N$.

Choose a mesh of spacing at most $N^{-M}$ on the residual interval, with fixed $M$ large enough to make the weight movement smaller than the allowed radius and the discrepancy change at most $N^{-\gamma}$. For any bad event $\mathcal B$ on weights, auxiliary randomness and disclosure, (4) and Cauchy–Schwarz yield at every fixed mesh point
$$
 \Pr\big((W_r,Y,\xi)\in\mathcal B,\mathcal T\big)
 \le N^{C'_D}\Pr\big(((A,a),Y,\xi)\in\mathcal B\big)^{1/2}. \tag{8}
$$
Indeed one integrates the uniform conditional bound over the marginal law of $Y$, using independence of $\xi$. Use (3) with $B>2(D+C'_D+M+3)$ and take the union over at most $O_D(N^{M+1})$ points. With failure $O_D(N^{-D})$ all mesh points are good on the same sample of $(A,a,T,Y,\xi)$. Compare the nearest one to $R$ by continuity. No independence between $R$ and the initialization is needed. This proves the claim.

## 2. Projection with high probability

Write $L=1+\log N$. A bound $\widetilde O(N^{-\alpha})$ **with high probability** means that for each $B>0$ the bound $C_B L^{C_B}N^{-\alpha}$ fails with probability at most $C_B N^{-B}$, for some $C_B$ independent of width. This permits polynomial-size unions.

Let $H\in\mathbb R^N$ be an $L_0$-Lipschitz function of a standard Gaussian of any finite dimension. Suppose
$$
 \mathbb E\|H\|^2\le KN,\qquad m=\mathbb EH,\qquad C=\operatorname{Cov}(H),
 \qquad r=\operatorname{tr}(C)/N\ge c>0.
$$
Let $\Delta=\operatorname{law}(H)-\mathcal N(m,C)$. Take a fixed number $l$ of independent standard normal rows $g_j$ of length $N$. For every fixed measurable $\Psi\colon\mathbb R^l\to\mathbb R$ with $|\Psi(t)|\le K'(1+\|t\|^{K'})$, the discrepancy
$$
 D(g)=\int\Psi\big((g_j^\top h/\sqrt N)_{1\le j\le l}\big)\,d\Delta(h)
$$
is $\widetilde O(N^{-1})$ with high probability over the rows. Constants are uniform in the stated bounds and $l$. The clamp, a ReLU, its square and a product of two ReLUs are included.

### Concentration of parameters

Let $u=m/\|m\|$ if $m\ne0$, choosing any fixed unit vector otherwise, and put $P=I-uu^\top$. Given $z_j=g_j^\top u$, the residual rows are independent standard normals on $u^\perp$. Write
$$
 b(h)=u^\top h/\sqrt N,\quad q(h)=\|Ph\|^2/N,\quad
 s(h,h')=h^\top P h'/N.
$$
For independent draws $h,h'$ from either of the two laws the five parameters $(b,q,b',q',s)$ have center
$$
 \big(\|m\|/\sqrt N,\ \operatorname{tr}(PC)/N,\
      \|m\|/\sqrt N,\ \operatorname{tr}(PC)/N,\ 0\big).
$$
Each centered entry is $O_{L^p}(N^{-1/2})$ for every fixed finite $p\ge2$. Indeed Gaussian Poincaré gives $\|C\|_{\rm op}\le L_0^2$, so the matched normal is also an $L_0$-Lipschitz image, and the variance center is at least $c-L_0^2/N$. For a locally Lipschitz scalar $F$ of the underlying normals with polynomial growth and gradients, Poincaré implies $\|F-\mathbb EF\|_p\le C_p\|\|\nabla F\|\|_p$ at dyadic $p$ by induction. Apply it to $|F-\mathbb EF|^{p/2}$ and use Hölder to obtain
$x_p^p\le x_{p/2}^p+(p^2/4)x_p^{p-2}\|\|\nabla F\|\|_p^2$ with $x_p=\|F-\mathbb EF\|_p$. Apply this first to the norm to get $\|\|h\|\|_p=O_p(\sqrt N)$. Gradients of $b,q,s$ have respective norms at most $L_0/\sqrt N$, $2L_0\|h\|/N$, $L_0(\|h\|+\|h'\|)/N$. Larger dyadic exponents give all required moment bounds.

### Conditional second moment

At fixed $z=(z_j)$ the squared discrepancy averaged over residual rows integrates a kernel against $\Delta\otimes\Delta$. The kernel is the expectation of the product of $\Psi$ on two $l$-vectors. At each row $j$ the pair of arguments has means $z_jb,z_jb'$, variances $q,q'$ and covariance $s$, with distinct rows independent. In a fixed neighbourhood of the center the covariance eigenvalues lie in a fixed compact subinterval of $(0,\infty)$. Differentiating the Gaussian density bounds derivatives through order four by a fixed polynomial in $1+\|z\|$. This uses only polynomial growth of $\Psi$, since the density derivatives are polynomials times that density in standardized variables, with bounded inverse covariance. Globally, including singular pairs, Gaussian moments bound the kernel by a fixed polynomial in $1+\|z\|+|b|+|b'|+q+q'$. Thus the integrated absolute remainder of the cubic Taylor polynomial is $O((1+\|z\|)^{C_1}N^{-2})$. Inside use the fourth moments. Outside use Cauchy–Schwarz and an eighth or larger moment for the probability of departure. The sum of the two laws dominates $|\Delta|$.

Every monomial of degree at most two in $h$ or at most two in $h'$ integrates to zero by matching. The total degree in $(h,h')$ through cubic order is at most six. To survive, the degree must be three in each copy. Consequently only $s^3$ and $qq's$ can contribute. Write $U=P(H-m)$ and $T_3=\mathbb E U^{\otimes3}$. The corresponding integrals are
$$
 N^{-3}\|T_3\|_F^2,\qquad
 N^{-3}\|\mathbb E[U\|U\|^2]\|^2
$$
since the centered matched normal has zero third moment. The map $\mathcal R(B)=\mathbb E[U(U^\top BU)]$ from matrices with Frobenius norm to vectors has operator norm at most $2L_0^3$. To see this, symmetrize $B$ and apply Poincaré to get
$\operatorname{Var}(U^\top BU)\le4L_0^2\mathbb E\|BU\|^2\le4L_0^4\|B\|_F^2$.
Test against any unit vector and use Cauchy–Schwarz. Its rank is at most $N$, so $\|T_3\|_F^2=\|\mathcal R\|_F^2=O(N)$, and $\|\mathcal R(I)\|^2=O(N)$. We conclude
$$
 \mathbb E[D^2\mid z]\le C(1+\|z\|)^{C_2}N^{-2}. \tag{9}
$$
The conditioning on the mean direction is important. Without it the residual correlation between two inputs could have a nonzero limit.

### Tail in the remaining Gaussian variables

Project $D$ in the residual rows onto total Hermite degrees $\le d$, where $d$ is fixed for now. Conditional expectation and integration against $\Delta$ commute with this projection by integrability. For a fixed $h$ with $q>0$ the integrand before the $\Delta$ integral is the function
$$
 \Psi_h(t)=\Psi(bz+\sqrt q\,t)
$$
of a standard $l$-vector, obtained by taking the residual row coordinates along $Ph/\|Ph\|$. Its expansion in these variables is also its Hermite expansion on the residual rows, by extending each direction to an orthonormal basis. If $q=0$ the function is constant. For two such vectors from $h,h'$ with positive variances the correlation is $\omega=s/\sqrt{qq'}$ on each matching coordinate and zero elsewhere. By the generating function of normalized Hermites, the inner product of degrees $>d$ in the two integrands is bounded in absolute value by
$$
 |\omega|^{d+1}\|\Psi_h\|_2\|\Psi_{h'}\|_2 .
$$
Indeed matching multiindices pair with weight $\omega^{|\alpha|}$ and distinct multiindices pair to zero. The statement holds also at $\omega=\pm1$ by square summability. The two norms are bounded by a polynomial in $1+\|z\|+|b|+|b'|+q+q'$.

Integrate the bound in both copies. When $q,q'\ge c/2$ use the moments of $s$ and Cauchy–Schwarz. When one is smaller, use $|\omega|\le1$ and an arbitrarily high moment bound for that departure. This gives for the orthogonal remainder
$$
 \mathbb E[D_{>d}^2\mid z]\le C_d(1+\|z\|)^{C_d} N^{-(d+1)/2}. \tag{10}
$$
Take $\|z\|\le C_B\sqrt L$ at cost $O_B(N^{-B-1})$. Choosing $d>2B+8$, (10) and Markov show $|D_{>d}|\le N^{-1}$ outside probability $O_B(N^{-B})$.

For completeness a degree-$d$ Gaussian polynomial $Q$ satisfies
$$
 \|Q\|_{2j}\le C_d j^{d/2}\|Q\|_2,\qquad j\ge1\ \text{an integer}. \tag{11}
$$
For a homogeneous chaos of degree $h\le d$ use a symmetric coefficient tensor $B$ against the degree-$h$ Wick product, so its squared norm is $h!\|B\|_F^2$. In a product of $2j$ copies the joint Gaussian generating function pairs indices only between distinct copies. There are at most $(2jh)^{jh}$ pairings for $h>0$. Each contraction is bounded by $\|B\|_F^{2j}$. Indeed merge two tensors by contracting all their common paired indices, bounding the new Frobenius norm by the product of their norms by Cauchy–Schwarz, and continue. Tensor products between disconnected parts obey the same bound. Take roots and sum the finitely many degrees, with constants immediate at $h=0$. This proves (11).

Apply (11) and (9) to $D_{\le d}$ at $j=\lceil(B+1)L\rceil$. Markov at twice the $2j$-norm gives the claimed high-probability bound. The argument changes the degree in the proof for each $B$. The Gaussian moment decoder is unchanged.

## 3. A quadratic form for orders zero and one

Let $\rho(t)=t_+$, $f(t)=\min(2,t_+)$, and write
$$
 g(t,v)=\mathbb E \rho(t+\sqrt v Z),\quad
 w(t,v)=\operatorname{Var}\rho(t+\sqrt v Z),\quad
 d(t,v)=\Phi(t/\sqrt v),\quad
 g_2(t,v)=g(t,v)-g(t-2,v)
$$
for $Z$ standard normal. Let $\Pi$ project onto $[10^{-4},10^3]$. The record copies the necessary high bits of the trained model visible at inference. The following decoder uses only this record and the description of the test. We first give its real form on any weight pair. Write $B=A'/\sqrt N$, $u=a'/\sqrt N$ for the supplied normalized matrix and column readout. Put $z_i=0$ for a fresh sign and $z_i=\pm1$ for a prescribed sign. The reference test has all $z_i=0$. Write
$$
 m_i=\sqrt{2/\pi}\,z_i,\qquad v_j=1-m_j^2,\qquad V=\operatorname{diag}(v_j).
$$
In the real law these are the input mean and variances for either disclosure and for the reference law. In particular the conditional distribution of a *fresh* example uses its disclosed law even though the matched weights are correlated with the description.

Compute
$$
 \begin{split}
 t&=Bm,\qquad q_i=\sum_j B_{ij}^2 v_j,\qquad \widehat q_i=\Pi(q_i),\\
 M_i&=g(t_i,\widehat q_i),\quad W_i=w(t_i,\widehat q_i),\quad
 D_i=d(t_i,\widehat q_i),\qquad l_i=u_iD_i,\\
 Q&=\sum_i u_i^2(W_i-D_i^2 q_i)+\sum_j v_j\big((B^\top l)_j\big)^2,\\
 \widehat\mu&=g_2(u^\top M,\Pi(Q)).
 \end{split} \tag{12}
$$
Indeed, with $U=BVB^\top$, the matrix $\widehat C$ with diagonal $W_i$ and off-diagonals $D_iD_jU_{ij}$ satisfies $u^\top\widehat C u=Q$. The subtracted diagonal uses the *raw* $q_i$. Only the diagonal and one transposed matrix-vector product are needed. The decoder never materializes $U$ or $\widehat C$. The record and the same formula serve all three tests.

### Initialization at a fixed disclosure

For the initialization estimate, $B,u$ are independent Gaussian initialization with entry variance $1/N$. All bounds with high probability have the meaning in §2, uniformly over each fixed description. The input $X$ is a 1-Lipschitz image of independent normals with some coordinates folded and signed. It has $\mathbb E\|X\|^2=N$ and $v_j\in[1-2/\pi,1]$. Let
$$
 H=\rho(BX),\qquad m_H=\mathbb E_X H,\qquad C_H=\operatorname{Cov}_X(H)
$$
at fixed $B$. The following events hold with high probability.

* $\|B\|_{\rm op}\le10$. Indeed two $1/4$-nets of size at most $9^N$ approximate the two unit spheres with total loss at most half the norm, and a fixed bilinear form has law $\mathcal N(0,1/N)$.
* Each $q_i$ lies in $[(1-2/\pi)/2,2]$ by Gaussian square tails for the row lengths. Each $|t_i|$ is $\widetilde O(1)$ by its normal law. For $i\ne j$, $|U_{ij}|=\widetilde O(N^{-1/2})$ by conditioning on one row and bounding its length.
* $\|C_H\|_{\rm op}\le100$ by Gaussian Poincaré on the operator norm event. Also $\operatorname{tr}(C_H)/N\ge(1-2/\pi)/8$ with high probability. Indeed individual variances depend on their own rows and are independent. For a row $b$, $\rho(t)-\rho(-t)=t$ gives
$$
 \operatorname{Var}_X\rho(bX)+\operatorname{Var}_X\rho(-bX)
 \ge \tfrac12\operatorname{Var}_X(bX).
$$
By symmetry the expected row variance is at least $(1-2/\pi)/4$. The row variances are at most $\|b\|^2$ by Poincaré, with all fixed moments bounded. In the $2j$th moment of the average of their centered versions only tuples with each index used at least twice contribute, giving $O_j(N^{-j})$. Take arbitrarily large $j$.

Apply §2 to $X$ with tests $\rho,\rho^2$ and $(x,y)\mapsto\rho(x)\rho(y)$ for two different rows. All $N$ means and $N^2$ raw second moments agree with those from replacing $X$ by the normal with moments $(m,V)$ within $\widetilde O(N^{-1})$ entrywise with high probability. Subtracting mean products costs only logarithms. For the Gaussian replacement the covariance diagonal is $W_i$. For distinct rows the covariance differs from $D_iD_jU_{ij}$ by at most $U_{ij}^2/\sqrt{q_iq_j}$. Indeed expand the two centered ReLUs in normalized Hermites of their standardized arguments. Integration by parts gives first coefficients $\sqrt{q_i}D_i$ and $\sqrt{q_j}D_j$. All higher degrees carry at least the squared correlation and the two variances are bounded by $q_i,q_j$. Apply Cauchy–Schwarz. This proves
$$
 \max_i|(m_H)_i-M_i|+\max_{ij}|(C_H)_{ij}-\widehat C_{ij}|
 =\widetilde O(N^{-1}) \tag{13}
$$
with high probability.

At fixed successful $B$, (13) gives $\|m_H-M\|\le\widetilde O(N^{-1/2})$ and $|\operatorname{tr} E|+\|E\|_F\le\widetilde O(1)$ for $E=C_H-\widehat C$. The independent readout has
$$
 u^\top(m_H-M)=\widetilde O(N^{-1}),\qquad
 u^\top E u=\widetilde O(N^{-1})
$$
with high probability. The first is Gaussian, the second has mean $\operatorname{tr} E/N$ and variance $2\|E\|_F^2/N^2$. Use the degree-two polynomial moment bound (11) of §2 on the centered form. The same bound applied to $C_H$ gives $u^\top C_Hu=\operatorname{tr}(C_H)/N+\widetilde O(N^{-1/2})$ inside the clipping strip with high probability.

Finally $H$ is 10-Lipschitz on this matrix event with $\mathbb E\|H\|^2\le100N$ and the stated lower trace bound. Apply §2 at fixed $B$ with test $f$ on the independent readout. The target agrees with $g_2(u^\top m_H,u^\top C_Hu)$ within $\widetilde O(N^{-1})$ with high probability. The function $g_2$ is Lipschitz on the strip by coupling with the same normal. Projection onto the strip cannot increase variance error when the true variance is there. Thus (12) has discrepancy $\widetilde O(N^{-1})$ with high probability under initialization.

### Transport through the update

On weight boxes of entry magnitude at most $2N^2$, formula (12) has polynomial Lipschitz constant. All linear operations, products and sums do, and the scalar normal formulas have polynomial growth and bounded derivatives on bounded variance strips up to polynomial factors in $|t|$. For example $w=(t^2+v)\Phi(t/\sqrt v)+t\sqrt v\,\phi(t/\sqrt v)-g^2$ there. The true fresh mean also has polynomial Lipschitz constant by the product inequality for $u^\top\rho(BX)$, nonexpansiveness of clipping, and $\mathbb E\|X\|\le\sqrt N$. Apply §1 with $\gamma=1$ to their difference. All three real tests now have squared error $\widetilde O(N^{-2})$. We use the actual updated weights, including their common dependence on the example. No posterior estimate of the unobserved update is required.

## 4. The Wick expansion at every fixed order

Fix an independent test or the reference law at initialization, and for now use real inputs and weights. Take the public data $C$ in [[GAUSSIAN_TRANSCRIPTS]] enlarged by the atoms as in [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]]. In particular for this network the model row is public, and if there is a nonzero public input direction the matrix response on that direction is public. The normalized public Gram matrix on retained inputs is close to identity except with arbitrarily small polynomial probability. A direction of zero population norm is removed. Neither the public query list nor the coordinate decomposition depends on the expansion order.

At every fixed order $j$ the **unclamped estimate** in the real proof, before a final projection back to $[0,2]$, is a polynomial $P_{j,C}(G)$ of fixed degree in the independent standard normal residual matrices conditional on $C$. The integrand for the target still contains the output clamp. [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]], equations (6)–(13), and Theorem 45 with public symbols give
$$
 \|P_{j,C}-f_C\|_{L^2(G)}
 \le C_j L^{C_j}N^{-(j+1)/2},\qquad L=1+\log N, \tag{14}
$$
on the corresponding good public data, where $f_C$ is the actual conditional mean function. The final row has scale one and shift zero in the theorem. The good data can be chosen to fail with probability $O(N^{-B})$ for any fixed $B$. The low-order polynomial used in (14) can be held fixed while $B$ changes. Indeed the coefficient calculation uses the same population pivots and fixed-order series. The concentration windows, extra terms needed to justify a truncated series against a narrow density, and tail cutoffs in the proof are absent from the retained coefficients. In particular increasing the justification order in [[MARKED_SITE_SUMS]] preserves its earlier coefficients. One may also fix the divided-difference degree once from the expansion through $2j+1$.

For given $B>0$ choose an integer $j>k+B+3$ and take the intersection of the two good public sets for $j$ and $k$, with failure at most $O(N^{-B-1})$. On this intersection (14) and Markov give
$$
 \Pr_G\big(|P_{j,C}-f_C|>N^{-(k+1)/2}\big)=O(N^{-B}).
$$
The difference $P_{j,C}-P_{k,C}$ has bounded degree depending on $j,k$ and conditional second norm $\widetilde O(N^{-(k+1)/2})$. Apply (11) of §2 with moment exponent of order $(B+1)L$. Markov at twice the resulting high-moment norm yields
$$
 \Pr_G\big(|P_{k,C}-f_C|>C_B L^{C_B}N^{-(k+1)/2}\big)
 \le C_B N^{-B}. \tag{15}
$$
This argument includes order zero and needs no boundedness of the unclamped polynomial. The bounded-degree property is essential. A general initial-law mean squared error inequality would not yield (15).

In the estimator, given a normalized matrix $B_0$ and the public observations with known part $H$ and projectors $P_L,P_R$, use a fresh independent Gaussian matrix $\xi$ and evaluate on
$$
 \widehat G=\sqrt N(B_0-H)+\xi-(I-P_L)\xi(I-P_R).
$$
At initialization its joint law with $C$ and the supplied matrix is exactly the one in the conditional proof, by independent orthogonal blocks. The target depends on $\widehat G$ only through its doubly projected block. Thus (15) holds jointly over the actual weights, the disclosure and $\xi$. The same holds after projecting the estimate onto $[0,2]$.

### Applying the comparison

For fixed $k$ the discrepancy between this real decoder and the real fresh mean obeys the local stability condition of §1. To check it, restrict the original weight entries and the fillers to $[-N,N]$ and require the normalized retained public Gram eigenvalues to lie in $[3/4,5/4]$. Add failures to the initial-law bad set. In this network the only possible public input is proportional to the disclosed mean, and hence is fixed at fixed disclosure. If nonzero its normalization uses the fixed positive population norm. The random empirical squared norm is a fixed multiple of the revealed fraction, which has exponential concentration. At reference there is no such input. On the good event the required small inversions have constant slack. The local operations have polynomial growth and polynomial difference bounds within each public atom by [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]], §§1 and 5. The public projections, computation of $\widehat G$, finite-order series, Gaussian integrals of polynomial factors against a Lipschitz clamp of affine forms, and fixed graph sums therefore have polynomial difference bounds on these boxes. A direct verification for a graph is to bound each of its polynomially many summands by the product rule with one factor varied at a time. The true fresh mean has the same type of bound by the argument in §3. The polynomial exponents are fixed by $k$, independently of the higher degree $j$ used only to prove (15).

Apply §1 with $\gamma=(k+1)/2$. For the matched test its initial-law benchmark is initialization with independent disclosure, which has exactly the needed disclosure marginal. For the other two tests the training example still has its unconditional standard normal law given the disclosure. Equation (15) thus holds for each trained-law discrepancy with adjusted constants. This use of the analytic polynomial does not assert Gaussianity of a projected trained residual. Take $B>k+2$ after projecting the estimate onto $[0,2]$ to obtain the claimed absolute squared error at every test. The proof for the readout-only step uses the last variant in (4)–(7) of §1.

## 5. Noise and the value of disclosure

To see why one cannot simply drop the hidden update, use the notation of (2) in §1. In the matched law $T^\top X/N\to r_*=2p/\pi$ in probability. Conditional on $T,X$ the original pairs of preactivations in distinct rows are independent Gaussian pairs with covariance given by the input Gram divided by $N$. Put $K_i=\mathbf1_{(AX)_i>0}$. Linearizing the hidden step in (2), its contribution with the original readout is
$$
 -R\frac{T^\top X}{N}\frac1N\sum_i a_i^2 I_iK_i+o_{\mathbb P}(1)
 =-R r_*\,\Pr(G>0,G'>0)+o_{\mathbb P}(1), \tag{16}
$$
where $(G,G')$ are standard normals of correlation $r_*$. On $|R T^\top X/N|\le M$ the absolute hinge remainder is bounded by
$M N^{-1}\sum_i a_i^2\mathbf1_{\{|(AX)_i/\sqrt N|\le M|a_i|/\sqrt N\}}$.
On $\|X\|^2/N\ge1/2$ its expected bound is $O(M^2/\sqrt N)$ using the conditional density given $X$ and independence of $a_i$. The omitted factor event has arbitrarily small probability for large fixed $M$ by tightness. The product of the feature change and readout update is $o_{\mathbb P}(1)$ by Cauchy–Schwarz since the readout increment and the change in preactivation have tight Euclidean norms and the score divides by $\sqrt N$. The average with $a_i^2-1$ vanishes in probability by its conditional variance $\le2/N$, and the gate average converges by row averaging. The same calculation for the independent and reference tests has $r_*=0$. The leading matched term in (16) is order one because $R$ tends to a normal with mean $-1$ and variance $1/2$. This leading approximation alone does not control the smaller error of (12). The comparison above transports the full nonlinear estimate.

### Limiting scores

For explicit constants in the limiting expression use two independent fresh replicas $X_1,X_2$ conditional on the disclosure. Let $\Gamma$ be the limiting normalized Gram of $(T,X_1,X_2)$ with diagonal one. In the reference test all off-diagonals are zero. In the matched test they are all $2p/\pi$. In the independent test only the $X_1,X_2$ off-diagonal is $2p/\pi$. This follows by coordinate independence and $\mathbb E|Z|=\sqrt{2/\pi}$. For $G\sim\mathcal N(0,\Gamma)$ put
$$
 K_{ij}=\mathbb E[\rho(G_i)\rho(G_j)],\qquad
 \lambda_j=K_{0j}+\Gamma_{0j}\Pr(G_0>0,G_j>0),\quad j=1,2 .
$$
Take $Z\sim\mathcal N(0,K)$. By (16), adding the readout update and using the conditional Gaussian law of the initial readout with its convergent hidden Gram, the pair of trained scores converges in distribution to
$$
 \big(Z_j-\lambda_j(Z_0-1)\big)_{j=1,2}.
$$
The simultaneous convergence follows by applying the same estimates to both replicas. More explicitly the original three scores are conditionally centered Gaussian given $A,T,X_1,X_2$. Their covariance is the Gram of the three vectors $\rho(Ax/\sqrt N)/\sqrt N$, converging to $K$ by conditional row averaging. The readout-only change in score $j$ equals $-R$ times the corresponding training-test Gram entry. This justifies the joint formula, including the shared training score. The matrix $\Gamma$ is positive definite, so each open orthant has positive probability. The three orthants with a single positive coordinate show $K$ is positive definite. The displayed pair is nondegenerate since its two linear forms are independent as vectors. Half the expected squared difference of the two clamped limits is strictly positive. Bounded continuity proves convergence of the noise to this value.

At initialization use $\lambda_j=0$ and for the readout-only update use $\lambda_j=K_{0j}$. Both give the same strict positivity argument.

For the simultaneous update set $r=2p/\pi$ and let $C(t,q)$ denote the expected product of the two clamped limiting scores with $\Gamma_{01}=\Gamma_{02}=t$, $\Gamma_{12}=q$. The limiting noise is $C(t,1)-C(t,q)$. At $q=1$ use identical test inputs. We now quantify the additional cost of omitting the query.

Let $H_e=\mathbb E\operatorname{Var}(\mu_e(W,Y_e)\mid W)$ be the optimal risk with no disclosure and unrestricted access to the trained weights, as in [[TRANSFER_UNDER_DISTRIBUTION_SHIFT]]. We have
$$
 \begin{aligned}
 H_{\rm ref}&=0,\\
 \lim_N H_{\rm independent}&=C(0,r)-C(0,0)>0,\\
 \liminf_N H_{\rm matched}&\ge C(r,r)-C(r,pr)>0 .
 \end{aligned} \tag{17}
$$
In fact the last expression on the right is the **limit** of the matched risk without disclosure when the entire training input with its quantile signs and even the initial weights are supplied as well.

For the independent test the identity follows from [[INFORMATION_IN_A_TRANSFER_RECORD]] by total variance. For the matched test grant the extra variables just specified. Extra information cannot increase the optimal risk. By §1, given these variables and the trained model the $J_i$ are still independent Bernoulli variables of mean $p$. The second moment of the actual conditional mean uses two fresh inputs drawn in the same environment. It tends to $C(r,r)$. To square the conditional expectation after averaging over the remaining disclosure, use two independent masks given the training tape. A coordinate of the two fresh inputs then shares its training sign twice with probability $p^2$. Thus the training-test correlations are $r$ and their mutual correlation is $2p^2/\pi=pr$. The Gram limit proof of this section applies verbatim with that change. This gives the second term and proves the lower bound.

For strictness at fixed $t$, $K_{12}$ increases strictly with $q$ in the ranges in (17). Its derivative is $\Pr(G_1>0,G_2>0)$ by the bivariate normal density identity $\partial_q \phi_q=\partial_1\partial_2\phi_q$ followed by two integrations by parts. All other entries and $\lambda$ stay fixed. These input Grams are positive definite on the relevant segments. This follows at the endpoints from the conditional sign construction, since every nonzero linear combination has positive variance given the signs by independent magnitudes, and then by convexity. The ReLU Gram is positive definite by the one-positive orthants. The two shifted scores have fixed means and variances and their covariance varies by the change in $K_{12}$. Differentiate their bivariate normal expectation in the covariance by the same density identity, now with the fixed marginal variances. The derivative equals the probability both scores lie in $(0,2)$, strictly positive. The integration by parts is justified by the Lipschitz functions and Gaussian tails, or by smooth approximation. This proves both strict inequalities. These are genuine costs of omitting the query even when the decoder has unlimited work.

## 6. Finite precision, access and cost

Use the midpoint coupling of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] with $b=\lceil\log_2(N+1)\rceil^2$. Generate each real normal by a uniform position in its quantile half, with the sign fixed according to the experiment. The leading bit is the same even if the rounded value is zero. The remaining bits are fresh. Outside quantile tails of probability $O(2^{-b})$ the inverse normal derivative on the cell of length $2^{-4b}$ is $O(2^b)$, so the total error per draw is $O(2^{-b})$. Shared signs cost at most a factor two in marginal tail probabilities. Union over $O(N^2)$ draws. On this event the inputs have polynomial bounds, in fact $O(\sqrt b)$ per entry. A fixed number of tensor instructions with polynomial-length sums and products propagates errors by at most a polynomial, and range clamps are inactive for large $N$, as in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]].

For the training derivative, given $\|T\|^2/N\ge1/2$ and $T$, the preactivations $(AT)_i/\sqrt N$ have bounded densities. A union bound at the forward tolerance $N^C2^{-b}$ costs $O(N^{C+1}2^{-b})$ plus an exponentially small length failure. Thus the strict gates agree, including the convention at zero off an event of negligible probability. All remaining gradient computations and the two simultaneous updates then agree to $N^{O(1)}2^{-b}$. The fresh scores and the final clamp do as well, including the $2^{-b}$ endpoint change. Bounded outputs and conditional Jensen at fixed coupled model histories and disclosure give negligible squared error between real and printed targets. The two-copy formula gives negligible change in the noise. The same weight comparison applies to (12) by its polynomial stability. No change of density on the printed lattice is used.

### Trained ports after pruning

One can identify the surviving bits of the two trained operands by replaying the live inference templates of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], or by replaying this fixed one-step printer in $\widetilde O(N^2)$ time. Replay identifies positions only. Here there is a direct sensitivity check for every site, including $i=j$. Before pruning, regard the two final trained arrays as formal inputs of the inference program. A change in one formal bit that changes the printed output on any valid assignment forces a path to the output. Such a path survives backward pruning, which only deletes unused nodes. The actual training law need not realize the witness assignment.

For a matrix digit $(i,j)$, take a fresh input with $X_j=1$ and all other entries zero, and the sole nonzero readout $a'_i=1$. Set other matrix entries to zero. Toggling a positive magnitude bit of $A'_{ij}$ from zero to $t$ gives real clamped outputs $0$ and $\min(2,t/N)$. For a readout digit use $A'_{ij}=1$ and toggle $a'_i$ instead. These assignments test each power-of-two digit in $[2^{-b/2},N^2]$. For a sign bit compare $1$ and $-1$ in the same setup. Every displayed gap exceeds the $N^{O(1)}2^{-b}$ arithmetic error for all sufficiently large $N$, uniformly in the band. Thus all those bits have paths. The test uses only zero and one from the fresh generator, both available for large $N$ by positivity of the normal density near those values. It applies in either order of normalizing the products in [[LOOP_PROGRAM]].

For the actual initialized and trained words, entries are below $N^2$ in magnitude on the good event. Indeed the quantile tails just used bound original coordinates by $O(\sqrt b)$, so $|h_i|=O(\sqrt N b)$ and $|R|=O(N b^{3/2}+1)$ even by direct summation. In (1) of §1 this yields $|a'_i|=O(N b^{5/2}+\sqrt b)$ and $|A'_{ij}|=O(b^{5/2}+\sqrt b)$ up to negligible rounding. The band contains the leading set digit. Omitted smaller digits cost at most $2^{-b/2}$ in magnitude up to a factor two. Set the sign of a reconstructed zero to the canonical one. Thus reconstruction is sufficiently accurate for (12), and there is no hidden diagonal. The same sensitivity check gives $t_I=\Omega(N^2)$ by counting distinct surviving operand positions and their edges. Equivalently the schoolbook template contains a live square product. We use no input from training other than the crossing bits of [[STAGED_PROCESS]].

### Printing the decoder

The projection check in §4 depends only on the disclosure. On the good event with normalized Gram eigenvalues in $[3/4,5/4]$, test inversions using the wider strip $[1/2,2]$. The forms in §§3–4 amplify errors by a polynomial on the stated boxes, including the local expectations, fillers and sums over labels. Choose a fixed integer $D_k$ large enough that retaining the signs and wired magnitude bits from $2^{-\lceil D_k\log_2(N+1)\rceil}$ through the first power of two above $N^2$ gives final error $O(N^{-k-3})$. The omitted digits change the Euclidean norm of the input by at most $O(N^{1-D_k})$. The sensitivity argument ensures all necessary positions are available for large $N$. Only $O_k(N^2\log(N+1))$ bits cross disclosure. The same record and decoder suffice for orders zero and one.

For (12), use the scalar normal routines of Theorem 10, the row sums and two matrix-vector products. For the higher orders use the independent fillers, fixed-dimensional integrals and contractions of Theorem 45, §5. Compute the public responses after disclosure. In each case choose guard precision for a further $O(N^{-k-3})$ error, with a bounded fallback on overflow or unsafe inversions. Clamp and round at the end. The failure probabilities above and bounded outputs give the required mean squared error. The auxiliary higher order in §4 is never printed.

Fixed loops, gate cleanup and addressing as in Theorem 22, §6 charge printing together with execution. For the faster bound take a rational slack smaller than both $\delta$ and $k-\lfloor(k-1)/2\rfloor-1/4$. Switch above the stated work divided by $t_I$ with a sufficiently large fixed dyadic logarithm factor. For smaller budgets and finitely many exceptional widths send a constant bit and output zero. Increase the order constant to cover finite exceptions. Noise is positive at every width. With positive probability all weights are one, no sign is fixed and the training draw is zero, so the update vanishes. Require an empty independent mask too. All-zero and all-one fresh inputs have different clamped outputs as in Theorem 10. The quantile grid contains zero and one even at $b=1$, by checking the sixteen midpoints, and for $b\ge4$ by the positive normal mass of each rounding interval compared to $2^{-4b}$.

For regularity on the reference test, $T$ is marginally standard Gaussian before rounding. Conditioning first on the input and then on the hidden features gives bounded moments of every fixed order for each preactivation, each hidden coordinate and the original score, hence also $R$. By (1), Hölder and the Gaussian norm bounds, both $\|a_R-a\|$ and $\|A_R-A\|_F$ have bounded moments of every fixed order. The reverse pass multiplies the scalar residual by $a/\sqrt N$, the bounded gates and the input divided by $\sqrt N$ in the hidden gradient, and by $h/\sqrt N$ in the readout gradient. Even the reverse product into the input has norm bounded by $|R|\|A/\sqrt N\|_{\rm op}\|a/\sqrt N\|$. Thus all required gradient moments are bounded. For fresh $X$, the hidden change has norm at most $\|A_R-A\|_F\|X\|/\sqrt N$. Pairing it with $a_R/\sqrt N$ and pairing the original hidden vector with $(a_R-a)/\sqrt N$ bounds the change of score in every fixed moment. The grid preserves the second-moment bounds since all rounded draws are $O(\sqrt b)$ and all intermediates have deterministic polynomial bounds even on the exceptional events. Dense templates print linearly in their size as in Theorem 10. Together with the noise and size checks this proves regularity.

# STATEMENT

**Theorem 47.** In the one-step experiment of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]] with both layers updated, let $b=\lceil\log_2(N+1)\rceil^2$ and allow any fixed dyadic reveal probability $0<p<1$, including $p=1/4$. For the matched test, every $s$-bit record satisfies, for all sufficiently large $N$,
$$
 \sqrt{a_{\rm matched}}+2^{-b/4}\ge c\,2^{-Cs/N^2}
 \tag{1}
$$
for fixed positive constants. Give both parties the training input with its signs and independent shared coins for free. The encoder may also see the initial and trained weights. There is no computational restriction.

In fact, for every sufficiently small root mean squared error tolerance $\epsilon\ge0$ the optimal record length is
$$
 \boxed{\ \Theta_p\!\left(N^2\min\{b,\log_2(1/\epsilon)\}\right)\ },
 \qquad \log_2(1/0)=+\infty .
 \tag{2}
$$
The upper record uses only the trained model ports and attains the same tolerance on all three tests separately. All retained coins count toward its length. The decoder uses unrestricted computation.

Thus even $O(N^2)$ bits leave a positive lower limit on the matched error. For any fixed inverse-polynomial tolerance the optimal length is $\Theta(N^2\log N)$.

# PROOF

We perturb the first matrix in directions that leave the training example's preactivations fixed. With positive probability the map from these perturbations to conditional means has order $N^2$ singular values of size at least $c/N$. A Gaussian perturbation then separates the functions available to a decoder with limited storage. Sections 6–8 construct a matching finite code.

## 1. Model, side information and the grid

Use the sign experiment of [[TRANSFER_UNDER_DISTRIBUTION_SHIFT]]. Generate a real training vector $T$ of iid standard normals. Given it draw independent indicators $J_i\sim\operatorname{Bern}(p)$ and set $Y=(J_i,J_i\tau_i)_i$ with $\tau_i=\operatorname{sgn}T_i$. A matched fresh vector $X$ uses the fixed signs and refreshes all other signs and all magnitudes. This has the required joint law since a single training sign is fair for either value of $J_i$. Real and finite versions use the same latent signs. In the other tests use the reference law or an independently drawn disclosure. In all tests initialization is independent of the inputs and disclosures.

Take independent standard Gaussian initial entries in $A=[U\ V]$ and $a$, splitting columns into halves $L,R$. In the real calculation write
$$
 t=AT/\sqrt N,\quad x=AX/\sqrt N,\quad v_T=t_+/\sqrt N,\quad v_X=x_+/\sqrt N,\quad
 I=\mathbf1_{\{t>0\}},\quad e=a^\top v_T-1,\quad \rho=T^\top X/N .
$$
The simultaneous update, inference preactivations and score are exactly
$$
 A'=A-e(a\odot I)T^\top/N,\qquad a'=a-e v_T,\qquad
 z=A'X/\sqrt N=x-e\rho(a\odot I)/\sqrt N,\qquad S=(a')^\top z_+/\sqrt N.
$$
Write $f(s)=\max(0,\min(2,s))$ and $h(V)(Y)=\mathbb E_{X\mid Y}f(S)$, holding the training variables fixed. For the matched test work in $\mathcal H_T=L^2(Y\mid T)$ with norm $\|\cdot\|_T$ and write $\|h\|_2^2=\mathbb E\|h\|_T^2$. Giving both parties the real $T$ only strengthens their access. Conditional on $T$ and independent coins, $Y$ is independent of the joint initialization, model and pre-disclosure message. Hence the matched risk is the averaged squared norm of the difference between the decoder function and the finite target $\mu$. This is the conditional version of the projection setting of [[INFORMATION_IN_A_TRANSFER_RECORD]].

The quantile coupling and gate estimates in Theorem 46, §6 give, with $b=\lceil\log_2(N+1)\rceil^2$,
$$
 \|\mu-h\|_2^2\le N^C 2^{-b}+Ce^{-cN},\qquad
 \|\mu-h\|_2\le 2^{-b/3}
 \tag{3}
$$
for all large $N$. Here and below the sign is taken before rounding. The same coupling holds on the reference and independent tests.

## 2. The exact score near the clamp

In the matched test we have
$$
 \Pr(0<S<2)\ge c,\qquad
 \Pr\{\operatorname{dist}(S,\{0,2\})\le d\}\le Cd+Ce^{-cN}\quad(d>0).
 \tag{4}
$$
Fix $T,X,A$ and put $u$ equal to the orthogonal projection of $v_X$ onto $v_T^\perp$. Except on an event of probability $Ce^{-cN}$,
$$
 \|u\|\ge c_3,\qquad \|v_T\|\le2,\qquad |\rho|\le4 .
$$
Indeed the normalized input Gram concentrates exponentially at the matrix with diagonal one and off-diagonal $2p/\pi<1$. Its entries are averages of iid site products with a moment generating function near zero by Gaussian marginals and $2|T_jX_j|\le T_j^2+X_j^2$. Given the inputs the rows $(t_j,x_j)$ are iid Gaussian of this Gram. On a small fixed neighbourhood of the limiting Gram the products of their positive parts have uniform exponential moments near zero by the same bound, so their empirical averages have exponential tails for fixed deviations. This follows by applying the exponential Markov inequality at small fixed parameters, using the uniform quadratic bound on the centred log moment generating functions. The population Gram of the positive parts is continuous there and positive definite at the limit, since each open one-positive orthant has positive probability. Its Schur complement gives the lower bound on $\|u\|^2$.

Set $w=u/\|u\|$ on this event. Decompose $a=a_\perp+s w$ and condition on $a_\perp$ as well, leaving $s$ standard normal. The residual $e$ is constant along the line. Restrict to $\|a\|\le2\sqrt N$ and $|e|\le c_4\sqrt N$ for a small fixed $c_4$. The omitted probability averaged over $a$ at these fixed inputs and matrix is exponentially small by Gaussian tails. The restrictions cut out an interval in $s$, possibly empty. On this interval, almost everywhere,
$$
 \frac{dS}{ds}
 =\frac{w^\top z_+}{\sqrt N}
   -\frac{e\rho}{N}\,(a')^\top(w\odot I\odot\mathbf1_{\{z>0\}})
 \ge \|u\|-\frac{|e\rho|}{N}(\|a\|+\|a'\|)
 \ge c_3/2 .
$$
The first inequality uses $w^\top v_X=\|u\|$ and $\|z_+-x_+\|\le |e\rho|\|a\|/\sqrt N$. The last follows by taking $c_4$ small since $\|a'\|\le(2+2c_4)\sqrt N$. The score is continuous piecewise quadratic along this line, so the preimage of the two intervals of radius $d$ around the thresholds has total length $O(d)$ within the restricted interval. The bounded density of $s$ proves the second inequality in (4), including the exceptional events.

For the first inequality take the same concentration event with $\|v_X\|\le2$ and the Gram of $(v_T,v_X)$ in a fixed compact set of positive definite matrices. Given the inputs and hidden matrix there, the Gaussian pair $(a^\top v_T,a^\top v_X)$ has probability bounded below of satisfying $|e|\le1/200$ and $|a^\top v_X-1|\le1/4$. Restricting also to $\|a\|\le2\sqrt N$ costs exponentially little. On this event
$$
 |S-a^\top v_X|
 \le |e|\|v_T\|\|v_X\|+\frac{|e\rho|}{N}\|a'\|\|a\|
 \le36|e| .
$$
This puts $S$ inside $(0,2)$ and proves (4).

## 3. A quadratic witness for the derivative

Let $Q$ be the orthogonal projection onto $T_R^\perp$ in the right block. Varying $V$ by $DQ$ keeps $t$, its derivative gates, $e$ and $a'$ fixed. The derivative extended by zero on the parallel subspace is
$$
 \mathcal J[D](Y)=
 \mathbb E_{X\mid Y}\left[\mathbf1_{\{0<S<2\}}\,
 \frac{(a'\odot\mathbf1_{\{z>0\}})^\top DQ X_R}{N}\right] .
 \tag{5}
$$
For fixed $X$ the clipped score is continuous piecewise affine in those directions. Its almost-everywhere derivative is as shown, including flat pieces at clamp boundaries. The integrable Lipschitz bound $\|a'\|\|X\|/N$ justifies differentiation along lines under the expectation by Fubini and dominated convergence. Since $\mathbb E[\|X\|^2\mid Y]=N$, conditional Jensen on the Frobenius norm of the coefficient matrix gives
$$
 \|\mathcal J\|_{\rm HS}\le \|a'\|/\sqrt N
$$
for this map from Frobenius space to $\mathcal H_T$.

The revealed mask has centred coordinates given the training input. Put
$$
 Z_j=\tau_j(J_j-p)/\sqrt{p(1-p)},\qquad P=Z_L Z_R^\top,\qquad
 \kappa=\mathbb E Z_j X_j=\sqrt{2/\pi}\sqrt{p(1-p)} .
$$
Indeed only $J_j=1$ contributes to the last correlation. Given $T$ the $Z_j$ are independent and centred with unit variance, so entries of $P$ are orthonormal. By the law of large numbers
$$
 \alpha_N=Z_L^\top X_L/N\to\kappa/2,\qquad
 \beta_N=Z_R^\top QX_R/N\to\kappa/2
$$
in probability. The projection term vanishes since $Z_R^\top T_R/N\to0$ by conditional centring, $T_R^\top X_R/N$ is tight and $\|T_R\|^2/N\to1/2$.

Put $\tilde a_i=a_i\mathbf1_{\{|a_i|\le1\}}$ and define
$$
 E=\{\|a\|\le2\sqrt N,\ \|U\|_{\rm op}\le10\sqrt N,\ \|v_T\|\le2\},\qquad
 \mathcal L[D]=\mathbf1_E
 \left\langle N^{-3/2}U^\top\operatorname{diag}(\tilde a)DQ,P\right\rangle_F .
$$
Here $\Pr(E)\to1$ by Gaussian norm concentration, the net estimate of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]] for $U$, and §2. Orthonormality gives $\|\mathcal L\|_{\rm op}\le10/N$ and hence $\|\mathcal L\|_{\rm HS}\le10$ by dimension. We claim
$$
 \mathbb E\langle\mathcal J,\mathcal L\rangle_{\rm HS}\ge c_0>0 .
 \tag{6}
$$

In fact let $G=UZ_L/\sqrt N$. Pairing the coefficient matrices of (5) and $\mathcal L$ and averaging over all variables gives exactly
$$
 \mathbb E\!\left[
 \mathbf1_E\mathbf1_{\{0<S<2\}}\beta_N
 \frac1N\sum_i a'_i\tilde a_i G_i\mathbf1_{\{z_i>0\}}
 \right] .
$$
To compute the limit of the average, first replace $a'_i$ by $a_i$. This costs at most $|e|\|v_T\|\|G\|/N=o_{\mathbb P}(1)$ by tightness of $e$ and the normalized norms. Replacing the positivity test of $z_i$ by that of $x_i$ also costs $o_{\mathbb P}(1)$. Indeed the fraction of differing gates tends to zero in probability by Markov, since for any one row $|z_i-x_i|=o_{\mathbb P}(1)$ and $x_i$ has a uniformly bounded density conditional on $X$ when $\|X\|^2/N\ge1/2$. Apply Cauchy–Schwarz to that fraction and the tight average of $G_i^2$, using $|a_i\tilde a_i|\le1$.

Now condition on $T,X,Y$. The rows are independent and the Gaussian pair $(G_i,x_i)$ has covariance $\alpha_N$ and second marginal variance $q_X=\|X\|^2/N$. Thus the conditional expectation of the revised average is
$$
 \mathbb E[a_1^2\mathbf1_{\{|a_1|\le1\}}]\,
 \frac{\alpha_N}{\sqrt{2\pi q_X}}
$$
by regression. Its conditional variance is $O(1/N)$ since $Z$ has uniformly bounded entries. Therefore the product of $\mathbf1_E\beta_N$ and the original average converges in probability to
$$
 \mathbb E[a_1^2\mathbf1_{\{|a_1|\le1\}}]\,
 \frac{\kappa^2}{4\sqrt{2\pi}}>0 .
$$
This convergence also holds in $L^1$. On $E$, $\|a'\|$ and $\|G\|$ are bounded by $C\sqrt N$, so that product is bounded by $C\|X\|/\sqrt N$ with bounded second moment. Multiplication by the remaining indicator $\mathbf1_{\{0<S<2\}}$ preserves the $L^1$ error. Equation (4) now proves (6) without any independence claim for that indicator.

The pairing in (6) vanishes off $E$ and is uniformly bounded on $E$ by the two Hilbert–Schmidt bounds. Thus with probability bounded below by a constant, the pairing exceeds $c_0/2$ and $\|\mathcal J\|_{\rm HS}\le C$. On this event the singular values satisfy
$$
 c_0/2\le (10/N)\sum_j \sigma_j,\qquad \sum_j\sigma_j^2\le C^2 .
$$
The first inequality follows from the singular value decomposition and $\|\mathcal L\|_{\rm op}\le10/N$. At most $N^2$ terms are nonzero. Those below $c_0/(40N)$ sum to at most $c_0 N/40$. The remaining terms sum to at least $c_0N/40$, so by Cauchy–Schwarz their number is at least $c_1 N^2$. This proves that with constant probability at least $m=\lfloor c_1N^2\rfloor$ singular values exceed or equal $c_2/N$.

## 4. Independent centred hidden remainders

At a standard Gaussian base matrix $V_0$ use an independent standard Gaussian matrix $G_*$ of the same shape, both independent of $T,Y,X,a,U$. For $0<\tau\le1/2$ set
$$
 V_\tau=V_0(\mathrm{Id}-Q)+\sqrt{1-\tau^2}\,V_0Q+\tau G_*Q .
$$
Given $T$ the perturbed matrix is standard Gaussian. Its law does not depend on the inputs or the disclosure. The training quantities agree exactly between $V_0$ and $V_\tau$. At the base point define $\eta=G_*QX_R/\sqrt N$ and $g=(a'\odot\mathbf1_{\{z>0\}})^\top\eta/\sqrt N$.

Condition on $T,X,a,U,V_0(\mathrm{Id}-Q)$. Each preactivation has the form $z_j=b_j+\xi_j$ at the base and $z'_j=b_j+\sqrt{1-\tau^2}\xi_j+\tau\eta_j$ after perturbation. Here the $b_j$ are fixed and the two vectors $\xi=V_0QX_R/\sqrt N,\eta$ have independent centred Gaussian entries of common variance $\sigma^2=\|QX_R\|^2/N$. The remainders
$$
 R_j=(z'_j)_+-(z_j)_+-\tau\eta_j\mathbf1_{\{z_j>0\}}
$$
are independent and **centred** under this conditioning. Indeed $z'_j$ and $z_j$ have identical conditional laws, and $\eta_j$ is independent of $z_j$. Their conditional second moments are at most $C\tau^3\sigma^2$. The drift contributes at most $C\tau^4\sigma^2$ by Lipschitz continuity. For the remaining part use the squared bound $\tau^2\eta_j^2\mathbf1_{\{|z_j|\le\tau|\eta_j|\}}$ and condition on $\eta_j$ to use the Gaussian density bound $C/\sigma$. At $\sigma=0$ the remainder vanishes. Thus
$$
 \mathbb E|S(V_\tau)-S(V_0)-\tau g|^2
 \le C\tau^3\mathbb E(\sigma^2\|a'\|^2/N)\le C'\tau^3.
$$
The last bound uses bounded fixed moments of $\|X\|/\sqrt N$ and $\|a'\|/\sqrt N$, immediate by conditioning successively on $T$ and $t$. Also $\mathbb E|g|^4\le C$ since given everything except $G_*$ the variance is at most $\sigma^2\|a'\|^2/N$.

The squared error in linearizing $f(S(V_0)+\tau g)$ is at most $\tau^2g^2\mathbf1_{\{\operatorname{dist}(S(V_0),\{0,2\})\le\tau|g|\}}$. For $|g|>\tau^{-1/2}$ the fourth moment bounds its expectation by $C\tau^3$. Otherwise use Cauchy–Schwarz and (4) at $d=\sqrt\tau$ to obtain $C\tau^2(\tau^{1/4}+e^{-cN})$. By Lipschitz continuity and conditional Jensen,
$$
 \|h(V_\tau)-h(V_0)-\tau\mathcal J[G_*]\|_2
 \le C\tau^{1+1/8}+Ce^{-cN}.
 \tag{7}
$$

## 5. From a Gaussian perturbation to bits

Use $V_\tau$ as the initial right block and grant $(T,a,U,V_0)$ and all independent coins for free. Given these variables the decoder has at most $2^s$ functions of $Y$ available, with the choice allowed to depend arbitrarily on $G_*$. The conditional disclosure law given these variables and $G_*$ is $Y\mid T$. Given the free variables alone, $G_*$ is still standard Gaussian.

On the positive-probability singular value event in §3 for $V_0$, project $h(V_0)+\tau\mathcal J[G_*]$ onto $m$ corresponding left singular directions. The coordinates are independent shifted Gaussians with standard deviations at least $c_2\tau/N$. Every ball of radius $u$ in $\mathcal H_T$ has probability at most
$$
 (CN/\tau)^m(Cu/\sqrt m)^m\le(C'u/\tau)^m
$$
by the product density bound and Euclidean ball volume. The latter follows by integrating a centred Gaussian with coordinate variance $u^2/m$ over that ball in the projected space. For $u=\tau\,2^{-s/m}/(2C')$ the union of all candidate balls has probability at most $2^{-m}$. Averaging over the singular value event, the root mean squared error relative to the affine response is at least $c\tau\,2^{-s/m}$.

The actual finite target differs from that response by at most $2^{-b/3}+C\tau^{1+1/8}+Ce^{-cN}$ in the averaged norm, by (3) and (7). Taking $\tau=c_*2^{-8s/m}$ with $c_*>0$ sufficiently small proves (1), since $m\ge c'N^2$ and $2^{-b/3}+Ce^{-cN}\le2^{-b/4}$ for large $N$. The distribution of all variables in the original experiment is unchanged for each choice of $\tau$. Taking logarithms in (1) and absorbing the additive constant by a fixed small $\epsilon_0$ proves the stated lower half of (2).

## 6. A stability estimate for the exact update

Return to the exact real update of §1 on any of the three tests. Write $t=AT/\sqrt N$, $x=AX/\sqrt N$, $v_T=t_+/\sqrt N$, $I=\mathbf1_{\{t>0\}}$, $e=a^\top v_T-1$, $\rho=T^\top X/N$, $a'=a-e v_T$ and $\Delta=e\rho(a\odot I)/\sqrt N$. Thus $A'X/\sqrt N=x-\Delta$.

Let $E$ be a random matrix such that each pair of distinct rows consists of independent centred entries bounded by $\delta\le1$, jointly independent of all initial weights and inputs. The whole matrix need not be independent of those data. Let $u$ be a vector of independent centred entries bounded by $\delta$, independent of the data and $E$. Then on each of the three tests,
$$
 \big\|S_{A'+E,a'+u}(X)-S_{A',a'}(X)\big\|_{L^2}\le C\delta .
 \tag{8}
$$
We prove this by a bound on the interaction of training and quantization near zero.

Put $\eta=EX/\sqrt N$ and $q_X=\|X\|^2/N$. Given all input and initialization data, $\mathbb E\eta_i^2\le\delta^2 q_X$. The readout noise term $u^\top(x-\Delta+\eta)_+/\sqrt N$ has squared norm at most $\delta^2\mathbb E\|(x-\Delta+\eta)_+\|^2/N=O(\delta^2)$. The normalized lengths of the Gaussian inputs and hidden vectors, as well as $e,\rho$, have bounded moments of every fixed order by conditioning first on the inputs in the hidden rows and then on the hidden matrix in the initial readout. The part of the hidden increment paired with $-e v_T$ is at most $|e|\|v_T\|\|\eta\|/\sqrt N$ in absolute value and so has squared norm $O(\delta^2)$.

For the part paired with $a$ first take the increment at the original hidden activations,
$$
 \frac1{\sqrt N}\sum_i a_i\big((x_i+\eta_i)_+-(x_i)_+\big).
$$
Each pair of the parenthesized factors is independent of $a$, so the cross terms vanish and the squared norm is at most $\mathbb E\|\eta\|^2/N\le\delta^2$. It remains to bound $N^{-1/2}\sum_i a_i D_i$ where
$$
 D_i=(x_i-\Delta_i+\eta_i)_+-(x_i-\Delta_i)_+
           -(x_i+\eta_i)_++(x_i)_+ .
$$
For fixed increments $d,h$ and a real variable $z$ the corresponding difference has absolute value at most
$$
 2\min(|d|,|h|)\mathbf1_{\{|z|\le |d|+|h|\}}
$$
by Lipschitz continuity and linearity away from zero. Its absolute integral in $z$ is at most $8|dh|$.

Condition on $T,X,t,a$ and on the two noise rows at distinct indices $i,j$. Because this pair is independent of the original data, $x_i,x_j$ remain conditionally independent Gaussian variables with variance
$$
 \sigma^2=\frac{\|X\|^2}{N}-\frac{\rho^2}{\|T\|^2/N}.
$$
This follows from Gaussian projection of the initial rows onto the training direction. Both increments at each of the two indices are now fixed. There is a constant $\sigma_0>0$ for which $\Pr(\sigma<\sigma_0)\le Ce^{-cN}$ on every test. Indeed the normalized input Gram concentrates exponentially at the positive definite matrix with diagonal ones and off-diagonal $2p/\pi$ on the matched test and zero on the other two. The exponential moment and fixed-deviation argument in §2 uses only the iid coordinate pairs and their Gaussian marginals.

On $\sigma\ge\sigma_0$ the density and integral bounds give conditional expectation of $|D_iD_j|$ at most $C|\Delta_i\Delta_j\eta_i\eta_j|$. Integrate the noise rows using $\mathbb E[|\eta_i\eta_j|\mid T,X,t,a]\le\delta^2 q_X$. Summing the off-diagonal terms in the squared norm therefore costs at most
$$
 \frac{C\delta^2}{N}\mathbb E\left[q_X\left(\sum_i |a_i\Delta_i|\right)^2\right]
 \le C\delta^2\mathbb E\left[q_X e^2\rho^2\frac{\|a\|^4}{N^2}\right]
 \le C'\delta^2 .
$$
For the diagonal terms use $|D_i|\le2|\eta_i|$ for a total at most $4\delta^2\mathbb E[q_X\|a\|^2/N]$. On the bad event $\sigma<\sigma_0$, the same bound on $D_i$ and Cauchy–Schwarz in the sum give an overall bound $4\delta^2\mathbb E[q_X\|a\|^2\mathbf1_{\{\sigma<\sigma_0\}}]\le C\delta^2$ by exponential rarity and bounded normalized moments. This proves (8).

## 7. The trained weights accessible from the model bits

Write $h=2^{-b}$ and $d=N^2+N$. By Theorem 46, §6, the encoder can recover a grid tuple $z$ within $O(2^{-b/2})$ per trained entry by copying the sign and surviving magnitude digits. The bound on the largest digit holds deterministically for large $N$, since every finite quantile has magnitude $O(\sqrt b)$.

The grid coupling of §1 and the real moment bounds imply $\mathbb E\|z\|^2\le Cd$. On the coupling exceptions use the deterministic polynomial bound for the printed tuple. Even after adding any entrywise errors bounded by one, changing from this recovered tuple and printed fresh input to the real trained tuple and fresh input, keeping the additive errors the same, changes the clipped real formula by at most $2^{-b/4}$ in $L^2$ for all large $N$. On success the error is at most $N^{O(1)}2^{-b/2}$, and the squared error on the complement is at most $N^{O(1)}2^{-b}+Ce^{-cN}$ by boundedness of the clamp. The printed target has the same comparison to the unperturbed real formula.

## 8. The finite code

For $\epsilon\ge 2^{-b/8}$ take a dyadic power $\delta$ comparable to a sufficiently small fixed multiple of $\epsilon$. For large $N$ let $M=\delta/h=2^l$ with integer $0\le l\le b$. Each component receives a shift $D_j$ uniform on $\{0,h,\ldots,(M-1)h\}$. Send the integer index and reconstruct according to
$$
 k_j=\left\lfloor(z_j+D_j)/\delta\right\rfloor,\qquad
 \hat z_j=\delta k_j-D_j+(M-1)h/2 .
$$
For fixed data the residue of $z_j+D_j$ modulo $\delta$ is uniform on that grid, so $\hat z_j-z_j$ is centred, is bounded by $\delta/2$ and has a law independent of the data.

For the matrix shifts let $m=\lceil\log_2N\rceil$ and draw independent uniform bit strings $B_0,\ldots,B_m$ of length $Nl$. For row $i$ use the bitwise sum modulo two of $B_0$ and the $B_j$ corresponding to the ones in the binary expansion of $i-1$. Split into $N$ blocks of $l$ bits to index the shifts. Any two distinct rows have independent uniform bit strings. Indeed the difference includes at least one independent uniform $B_j$ with $j>0$, and $B_0$ makes the first row uniform independently of that difference. Use a separate independent $Nl$ bits for the readout shifts. Conditional on the original data the errors in any two matrix rows thus have the fixed independent law required by (8), and the readout errors have their fixed product law even conditional on all matrix shifts. The seed is sent in the record and uses $O(Nb\log N)=O(N^2)$ bits.

The decoder averages $f(\hat a^\top(\hat A X_{\rm grid})_+/N)$ over the disclosed finite test law and rounds down to a dyadic within $\delta$, using $2-\delta$ at the endpoint. This uses only rational arithmetic and finite enumeration. Before a length cutoff, (8), Lipschitz continuity, §7 and conditional Jensen give root mean squared error at most $C(\delta+2^{-b/4})$ separately on each test. This calculation averages over the compiler coins as required by [[TRANSFER_UNDER_DISTRIBUTION_SHIFT]].

If $\|z\|>\sqrt d/\delta$, send a fallback flag and output zero. This costs at most $C\delta^2$ in squared risk by the second moment of $z$. Otherwise $\|k\|\le(\delta^{-2}+2)\sqrt d$. Encode each signed integer in a self-delimiting binary code of length $O(1+\log_2(1+|k_j|))$, for example via a sign bit, unary length and binary digits of $1+|k_j|$. Jensen and $\sum_j|k_j|/d\le\|k\|/\sqrt d$ bound the total by $O(d(1+\log_2(1/\delta)))$. Pad all records including the fallback to a common fixed capacity. Choosing the multiplier in $\delta$ small gives the required tolerance for all sufficiently large $N$.

When $\epsilon<2^{-b/8}$ send a full printed tuple consistent with the model bits, found if necessary by enumerating the finite training tapes. This takes $O(N^2 b)$ bits, within the bound in the statement. The inference circuit agrees on every fresh tape since only omitted bits can differ. Exact averaging of this finite dyadic experiment gives exact means. This branch includes $\epsilon=0$. Both branches send the same record regardless of the test.

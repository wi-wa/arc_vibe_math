# STATEMENT

**Theorem 10.** For fixed $d\ge1$, $A_{{\rm relu},d}$ draws $N\times N$ matrices $A_1,\ldots,A_d$ and a row $a$ in training. Inference draws $x$ and computes

$$
h_0=x,\qquad h_\ell=(\bar A_\ell h_{\ell-1})_+,\qquad S=\bar a h_d.
$$

Then $A_{{\rm relu},d}\in\mathcal A^\circ_{\rm wide}$ and $V_N$ is bounded below by a positive constant. Advice-free estimators attain orders 0 and 1 with errors $O(1/N)$ and $O((1+\ln N)/N^2)$ at costs $\widetilde O(N^2)$ and $O_\delta(N^{9/4+\delta})$ for every fixed $\delta>0$.

For standard normal $Z$, let $\rho(z)=z_+$, $f(z)=\min(2,\rho(z))$, $t=b/\sqrt v$ and $\phi,\Phi$ be the normal density and distribution function. Here $b$ denotes a location. Define

$$
\begin{aligned}
g(b,v)&=\mathbb E\rho(b+\sqrt v Z)=b\Phi(t)+\sqrt v\phi(t),\\
w(b,v)&=\operatorname{Var}\rho(b+\sqrt v Z)=(b^2+v)\Phi(t)+b\sqrt v\phi(t)-g(b,v)^2,\\
D(b,v)&=\Phi(t),\qquad g_2(b,v)=g(b,v)-g(b-2,v).
\end{aligned}
$$

Clip variance arguments by $\Pi$ to a fixed positive interval $[c_0,C_0]$. Start $\hat m=0$. At each layer put $b=\bar A_\ell\hat m$ and update $\hat m_i'=g(b_i,v_i)$.

- **Order 0.** Start $\hat r=1$, take $v_i=\Pi(\hat r)$ and update $\hat r'=N^{-1}\sum_i w(b_i,v_i)$. Return $g_2(\bar a\hat m,\Pi(\hat r))$.
- **Order 1.** Start $\hat C=I$, form $\hat U=\bar A_\ell\hat C\bar A_\ell^\top$ and $v_i=\Pi(\hat U_{ii})$. Set $\hat C'_{ii}=w(b_i,v_i)$ and $\hat C'_{ij}=D(b_i,v_i)D(b_j,v_j)\hat U_{ij}$ for $i\ne j$. Return $g_2(\bar a\hat m,\Pi(\bar a\hat C\bar a^\top))$.

# PROOF

First work with real Gaussians. Absorb normalisation into matrices $A$ and readout $a^\top$, with independent entries of variance $1/N$. For hidden vector $H$ conditional on preceding matrices write $m,C$ for its input mean and covariance, $r=\operatorname{tr}(C)/N$ and $L_N=1+\ln N$.

## Projection lemma

Suppose $H$ is an $L$-Lipschitz function of a standard Gaussian, $\mathbb E\|H\|^2\le KN$ and $r\ge c>0$. Write $\Delta=\operatorname{law}(H)-\mathcal N(m,C)$. For a fresh row,

$$
\mathbb E_a\left|\int\psi(a^\top h)\,d\Delta(h)\right|^2=O(N^{-2})
$$

for $\psi=\rho,\rho^2,f$, and likewise for $\rho(a^\top h)\rho(b^\top h)$ with independent rows.

Set $u=\|h\|^2/N$, $v=\|h'\|^2/N$, $s=h^\top h'/N$, $q=\mathbb Eu$, $p=\|m\|^2/N$. Squaring integrates against $\Delta\otimes\Delta$ the kernel $\mathbb E\psi(G_1)\psi(G_2)$ of a centred Gaussian pair with variances $u,v$ and covariance $s$. Two rows give the squared ReLU kernel. Since $q-p=r\ge c$, density differentiation bounds derivatives through order four near $(q,q,p)$. Cauchy–Schwarz gives at most quadratic growth in $1+u+v$ globally. Outside that neighbourhood both kernel and cubic polynomial are bounded by a constant times the fourth power of distance from the centre. Thus the cubic Taylor remainder has this bound everywhere.

For independent draws from either law each centred entry $T$ has fourth moment $O(N^{-2})$. Gaussian Poincaré gives $\|C\|_{\rm op}\le L^2$, so both draws are Lipschitz images of Gaussians. Applying it to squared norms gives fourth norm moments $O(N^2)$. The chain rule gives $\mathbb E\|\nabla T\|^4=O(N^{-2})$. Apply Poincaré to $T,T^2$ and solve

$$
\mathbb ET^4\le(\mathbb ET^2)^2+4(\mathbb ET^4)^{1/2}(\mathbb E\|\nabla T\|^4)^{1/2}.
$$

Moment matching cancels every monomial $u^iv^js^k$ with $2i+k\le2$ or $2j+k\le2$. Through degree three only $s^3,uvs$ survive. For $Y=H-m$, $T_3=\mathbb EY^{\otimes3}$ their integrals are $N^{-3}\|T_3\|_F^2$ and $N^{-3}\|\operatorname{tr}_{12}T_3\|^2$. The map $R(B)=\mathbb E[Y(Y^\top BY)]$ has Frobenius-to-Euclidean norm at most $2L^3$. Indeed for symmetric $B$, Poincaré gives $\operatorname{Var}(Y^\top BY)\le4L^2\mathbb E\|BY\|^2\le4L^4\|B\|_F^2$ and Cauchy–Schwarz bounds directional covariances. Its rank is at most $N$, hence $\|T_3\|_F^2=\|R\|_F^2=O(N)$ and $\|R(I)\|^2=O(N)$. Both terms are $O(N^{-2})$.

## Controlling the good event

Require $\|A\|_{\rm op}\le10$ at each layer. A $1/4$-net on both spheres and Gaussian tails give exponentially small failure. The map from $X$ is then $10^d$-Lipschitz and vanishes at zero. Start with $r=1$. Row symmetry and $\rho(t)-\rho(-t)=t$ give $\mathbb E_{a_i}\operatorname{Var}_X\rho(a_i^\top H)\ge r/4$. Row variances are conditionally independent and bounded by $10^{2d}\|a_i\|^2$ by Poincaré. Their bounded fourth moments give fourth moment $O(N^{-2})$ for the centred average. Requiring $r'\ge r/8$ fails with probability $O(N^{-2})$ per layer. Thus $r\ge8^{-d}$ on success.

Choose rational $0<c_0<8^{-d}/2$ and $C_0>2\cdot10^{2d}$. Diagonalise $C$ and apply the Gaussian-square moment generating function to its bounded eigenvalues. Each $a_i^\top Ca_i$ lies in the interval except with exponentially small probability. Row means are Gaussian of bounded variance, so a large multiple of $\sqrt{L_N}$ bounds all of them with failure $O(N^{-3})$. Include the readout. Total failure is $O(N^{-2})$.

## Local errors and stability

Set $\beta=Am$, $U=ACA^\top$. Apply the stated order-one update with true $\beta,U$ to obtain $m^*,C^*$. For true next moments $m',C'$ the normalised expected squared errors on success satisfy

$$
\frac{\mathbb E\|m'-m^*\|^2}N=O(N^{-2}),\qquad
\frac{\mathbb E\|\operatorname{diag}(C'-C^*)\|^2}N+
\frac{\mathbb E\|C'-C^*\|_F^2}{N^2}=O(L_N N^{-2}).
$$

Here multiply errors by the success indicator and use unrestricted Gaussian rows in the row identities. The projection lemma controls means and raw moments including two-row products. Subtracting mean products costs the logarithmic factor since means are bounded by $|\beta_i|+\sqrt{U_{ii}}$.

For Gaussian preactivations expand centred ReLUs in normalised Hermite polynomials. Integration by parts gives linear coefficients $\sqrt{U_{ii}}D_i$. Higher terms carry at least squared correlation and variances are at most $U_{ii},U_{jj}$. Thus covariance differs from $D_iD_jU_{ij}$ by at most $|U_{ij}|^2/\sqrt{U_{ii}U_{jj}}$. For independent rows $\mathbb EU_{ij}^4=3\mathbb E\|Ca_i\|^4/N^2=O(N^{-2})$.

For errors $\delta$ define

$$
E_0=\|\delta m\|^2/N+|\delta r|^2,\quad
E_1=\|\delta m\|^2/N+\|\operatorname{diag}\delta C\|^2/N+\|\delta C\|_F^2/N^2.
$$

A fresh projected mean error has second moment $\|\delta m\|^2/N$. The projected variance error at order one has second moment $(\operatorname{tr}(\delta C)/N)^2+2\|\delta C\|_F^2/N^2\le2E_1$. At order zero it is $|\delta r|^2+2\|C\|_F^2/N^2\le E_0+O(1/N)$. Clipping reduces discrepancy on success. The functions $g,w,D,g_2$ are uniformly Lipschitz on the strip. For $w$ couple with the same normal, centre both outputs and use bounded standard deviations. Jensen handles the averaged diagonal.

For diagonal slope matrices insert $\hat D U\hat D$. Since slopes lie in $[0,1]$, the Frobenius error is at most $\|\hat U-U\|_F+2\|U\|_{\rm op}\|\hat D-D^*\|_F$, with first term bounded by $\|A\|_{\rm op}^2\|\delta C\|_F$. Thus for success through layer $\ell$,

$$
\mathbb E[\mathbf1_{G_\ell} E_{k,\ell}]
\le C_2\mathbb E[\mathbf1_{G_{\ell-1}}E_{k,\ell-1}]+C_2 b_k,\quad b_0=N^{-1},\quad b_1=L_NN^{-2}.
$$

Initial errors vanish, so fixed depth gives $O(b_k)$. The readout projection costs $O(N^{-2})$ and its estimated moments cost $O(b_k)$. On failure outputs are bounded. Two independent inputs sharing weights have a final Gram triple concentrating at $(q,q,p)$. The expected squared difference of clamped outputs over the readout is continuous and strictly positive on the compact set of centres with bounded $q$ and $q-p\ge8^{-d}$. Half the unconditional squared difference is the noise, hence bounded below.

## Printed circuit and regularity

Apply the coupling of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] to inputs and weights. On success the error is $N^{O(1)}2^{-b}$ with $b$ now the precision. On failure use bounded outputs or Hölder and polynomial intermediate moments. Jensen gives the conditional-mean transfer at fixed coupled weights. The clipped recursions have polynomial amplification at fixed depth. On $|t|\le C\sqrt{L_N}$ use $O(L_N)$ terms of the exponential series and its integral for any fixed inverse-polynomial accuracy by the factorial remainder. Outside use normal tails. Polynomial absolute term sums permit guard bits. Long division, bisection and constant series cost polylogarithmic time per operation. Clamp to the dyadic range.

Order zero uses $O(N^2)$ operations. Order one adds a fixed number of matrix products and $O(N^2)$ updates. Use the exact product construction of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] with slack $\delta/2$ and round after each product. The remaining $N^{\delta/2}$ absorbs logarithms. Taking $\delta<3/4$ and using $t_I=\Omega(N^2)$ gives the order-one budget. Use [[SAMPLING_THEN_ENUMERATION|Theorem 5]] below the thresholds, switching with a dyadic logarithm and enlarging $K$ for finite exceptions.

The last row only reads the last vector. Conditioning gives $\mathbb E\|H_\ell\|^2/N=2^{-\ell}$, so coordinates and readout have bounded second moments, also after coupling. Dense templates print linearly in their size. At every width take all weights one and compare all-zero and all-one inputs, both of positive mass. Normalised sums of ones reach at least one since $N\lfloor2^b/\sqrt N\rfloor2^{-b}\ge1$ for $N\ge2$ (check $2,3$ directly), and $N=1$ is immediate. The outputs differ. This covers finite widths and proves regularity.

# RELATION TO MOTIVATION

This extends [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|polynomial cumulant propagation]] to ReLU. At $d=2$ over $16\le N\le512$, the reported simulations give $Ne_0$ between $0.027$ and $0.038$, $N^2e_1$ between $0.059$ and $0.080$, and $V_N$ between $0.046$ and $0.057$. These tests leave the need for the logarithmic factor unresolved.

[[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] extends the result to every order on all of $\mathcal A^\circ_{\rm wide}$. The explicit formulas here remain useful, and the order-one cost $N^{9/4+\delta}$ lies below the order-one budget $N^3$.

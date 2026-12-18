# Point processes and prime products

**Conventions.** $A\lesssim B$ means $A\le CB$ for a constant independent of the varying scales. $A\asymp B$ means both bounds. For signed measures $\|\sigma\|_{\rm var}=\sup_{|f|\le1}|\int f\,d\sigma|$, and $d_{\rm TV}(P,Q)=\|P-Q\|_{\rm var}/2$. A determinantal point process with Hermitian locally trace-class kernel $0\le K\le I$ has factorial densities $\det[K(x_i,x_j)]$. For bounded compactly supported $v$ its multiplicative functional is $E\prod_{x\in X}(1+v(x))=\det(I+Kv)$ by expansion in factorial moments. Logarithms are natural except for information in bits.

## From pairs to the sine process

**Definitions.** For stationary unit-intensity $X$ on $\mathbb R$, let $N_h=X[0,h]$ and require $\liminf_{h\downarrow0}h^{-2}E[N_h(N_h-1)]=0$. Write $\tau_x$ for right translation by $x$. The reduced Palm law $P^0$ is the distribution relative to a typical particle after removing that particle. It satisfies
$$
E\sum_{x\in X}G(x,X-\delta_x)=\int E^0G(x,\tau_x\eta)\,dx.
$$
For $f=\int v(u)U(\tau_u\eta)\,du$ with $v$ smooth compactly supported, $U$ bounded continuous local and $\operatorname{supp}U-\operatorname{supp}v\subset(-R,R)$, $Df$ replaces $v$ by $-v'$. On their real span set
$$
I_R=\sup_f(2E^0Df-E^0f^2),\quad m(R)=\inf_P I_R(P),\quad I=\sup_R I_R.
$$
$S$ denotes the determinantal law with kernel $\sin(\pi(x-y))/(\pi(x-y))$ with diagonal value one.

**Pairing threshold.** $I_R$ is convex in the law and increasing in $R$. Minima exist. For the first eigenpair $-\phi''=\lambda_0(1-u)\phi$, $\phi(0)=\phi'(1)=0$, $\phi(1)=1$, put $A(R)=8\lambda_0(R-1)/R^3$, $r=6/5$. Then
$$
m(R)=0\ (R\le1),\qquad m(R)=A(R)\ (1<R\le r),\qquad m(r+s)-A(r+s)\asymp s^5\ (s\downarrow0).
$$
Joining neighbors at distance $<R$ gives only singles and pairs through $r$, exclusively pairs at $r$, and positive mass in larger components above $r$. The two-short-gap probability grows linearly just above $r$.

**Proof outline.** Taking suprema gives convexity and monotonicity. Riesz representation gives $E^0Df=E^0Hf$, $E^0H^2=I_R$. Disintegrating the Campbell measure on an interval of length $\le R$ gives $(\sqrt p)'=E[H\mid x,\zeta]\sqrt p/2$. Contact forces zero collision traces. Antisymmetrization bounds kinetic energy density by $I_R/4$. Local exclusion bounds count moments, giving compactness and lower semicontinuity. A shifted lattice suffices through one.

Scale gaps by $R$ and clip at one, obtaining $X_-,X_+$. Write $t=1-1/R$, $h=2\phi'/\phi$, $J=R^2I_R$, with normalized score $H_R$. Completing the square gives
$$
J-8\lambda_0t=8\lambda_0(E^0(1-X_+)-t)+2E^0[h(X_-)h(X_+)]+E^0(H_R-h(X_-)+h(X_+))^2.
$$
Equality requires disjoint short gaps, each marginal having mass $3t$ below one with density proportional to $\phi^2$. Thus $6t\le1$ and a stationary cell mixture realizes equality. Above threshold the overlap forced by the two marginals and the quadratic vanishing of $h$ at one give a fifth-power lower bound. Inserting triple cells with both gaps near one gives the matching cost. Varying the optimized pair density toward triples strictly improves it at every larger radius.

**Large-radius theorem.** $4\pi^2/3-m(R)\asymp R^{-2}$. Near-minimizers with excess $o(1)$ converge locally in total variation to $S$. For optimizers the separating-gap probability is at most $81/(8R^3)$ and $\sqrt{\operatorname{Var}N_a}\le5+6\lceil\log_2a\rceil$ for $1\le a\le R$. The size-biased mean companion count $EN_R^2/R-1$ crosses integer $k$ at $R=k+1-O(\log^2 k/k)$. The minimizer graph on $[1,\infty]$ is compact connected with endpoints the shifted lattice and $S$.

**Proof outline.** Localize the kinetic bound by a sine cutoff and fill the lowest Fourier modes subject to occupancy $\le1$. The cutoff gradient costs $O(R^{-2})$. A competing periodic law gives the reverse estimate. Vanishing excess forces occupation of $[-\pi,\pi]$ and depletion outside. Approximation by finitely many local orbitals upgrades convergence to local total variation. Applying exclusion at successive scales bounds count fluctuations. Continuity of the minimum and compactness give a closed graph with convex fibers, hence connectedness and the crossings. Truncating count constraints and the score tests gives finite linear bounds converging by compactness and density.

**Finite-program theorem.** For $R\ge1$ put $C=16+66R^2$. Enumerate rational piecewise linear product tests $f_j=\sum\int v(u)\prod_{x\in\eta}w(x+u)\,du$ with $0\le w\le1$, $w=1$ off a compact set and the strict unit support margin. Let $M_j,K_j$ bound the magnitude and displacement Lipschitz constant of $Z_j=2Df_j-f_j^2$. On words of $2n$ gaps in $\{1,\dots,n^4\}/n^4$ minimize $z\ge0$ over laws with equal length-$(2n-1)$ prefix and suffix marginals,
$$
EG_0\le R^{-1}+n^{-4},\qquad EG_0^{-2}\le C,\qquad z\ge EZ_{j,n}-4CM_j/n^2-K_jn(n+1)/n^4,\quad j\le n,
$$
where $Z_{j,n}$ uses $n$ neighbors on each side. For optimum $a_n$, $m(R)=R^{-2}\lim_n a_n=R^{-2}\sup_n a_n$.

**Proof outline.** The inverse moment gives $P(G_1+\cdots+G_n\le1)\le C/n^2$ by convexity. Truncate and round up, incurring the displayed errors. Consistent word laws extend to stationary chains. Subsequence limits obey every test, and the product tests are dense by separation and smoothing.

## Local stability of Fermi seas

**Definitions.** On a torus of volume $V=T^d$ use momenta $p\in(2\pi/T)\mathbb Z^d$. For number-preserving states the one-particle matrix is $\gamma_{pq}=E[a_q^\dagger a_p]$ in creation and annihilation notation. The Gaussian state with that matrix has higher correlations given by determinants. Write $\omega_{z,B}$ for the restriction to $z+B$ translated to $B$ and $\|\cdot\|_1$ for trace norm. Let $\omega_*$ fill $\Sigma$, let $\gamma$ be a gauge-invariant state's covariance and $G(\gamma)$ its Gaussian state. Set
$$
E=V^{-1}\sum_p w_p|\gamma_{pp}-1_\Sigma(p)|,\quad
D_B^2=V^{-1}\int\|\omega_{z,B}-\nu_{z,B}\|_1^2dz,\quad
\chi_T(u)=\sup_k V^{-1}\sum_{p-q=k,\ p\in K\setminus\Sigma,\ q\in\Sigma}(w_p+w_q+u)^{-1}.
$$

**Local energy theorem.** Suppose $\Sigma\subset K$ for a fixed momentum cube, $w\ge1$ outside and $\#\{w\le u\}\le AVu$ for $0<u\le1$. On a fixed spatial cube $B$, $D_B(\omega,G(\gamma))\lesssim\sqrt E$. If each side inside $K$ has $\ge aV$ modes of bounded cost, the maximum distance to $\omega_*$ at energy $\le e\le1$ is $\asymp\sqrt{e\chi_T(\sqrt e)}$, attained in order by the root-mean-square change of a small cube's void probability. Without this hypothesis replace $\chi$ by $1+\chi$ for the upper bound. Translation invariance gives $O(\sqrt E)$.

**Proof outline.** Remove high modes by their occupation bound. Interpolate with a Gaussian of equal two-point function so the quadratic discrepancy cancels. Two local fermionic derivatives and Cauchy–Schwarz control the remainder and same-side blocks. Parseval groups the cross terms by transfer $k$. Splitting at cost $\sqrt e$ leaves the displayed weighted sum. Translation invariance kills off-diagonal transfers. Rotations of occupied and empty modes of common transfer change the void determinant to first order. For spherical dispersion $||p|^2-\pi^2|$ in $d\ge2$ the regularized sum stays bounded with floor $1/T$, giving $O(\sqrt{E_0}+T^{-1})$ for unfloored energy $E_0$.

**Growing interval theorem.** In dimension one with odd $T$, filled $|p|<\pi$, unfloored costs and $1\le l\le T/100$, the maximum $D_B(\omega,\omega_*)$ over $E\le e$ on a length-$l$ interval is
$$
\asymp\min\{1,l\sqrt{e\log(2+1/[l(\sqrt e+1/T)])}\}.
$$
The Gaussian replacement error and translation-invariant comparison to the sea are $O(l\sqrt E)$.

**Proof outline.** Split frequencies at the inverse observation length. Sum high energies with their kinetic weights. Only transfers between opposite Fermi endpoints produce a harmonic sum. A local measurement against the corresponding coherent rotations realizes this sum.

**Sine stability and entropy decay.** For finite $I$ with $P^0(\eta[-r,r]>0)=o(r)$, $\delta=I-4\pi^2/3\ge0$, with equality exactly at $S$. Under $\delta\le e$, maximal total variation for the window $[-L,L]$, its reduced Palm version, or the first $L$ successive Palm gaps is $\asymp\min(1,L\sqrt e)$ for sufficiently large integer $L$. The upper bound holds for all $L\ge1$. For odd $T$, let $Q_T$ have density $q_T\propto\prod_{i<j}|e^{2\pi ix_i/T}-e^{2\pi ix_j/T}|^2$ for $T$ points on a circle of circumference $T$. Write $d_L$ for any of these observation distances with uniformly chosen position or root, and $H(M\mid Q)=\int\log(dM/dQ)\,dM$ for relative entropy. Circular Dyson evolution with generator $\mathcal L=\Delta+\nabla\log q_T\cdot\nabla$ from law $M$ satisfies $d_L(M_t,Q_T)\lesssim L\sqrt{H(M\mid Q_T)/(Tt)}$ for $t>0$ and $1\le L\le T$.

**Proof outline.** Antisymmetrize square roots of localized densities, periodize and average translations to obtain limiting excess energy $\le\delta/4$. Apply the invariant estimate. Sum local tests over roots and telescope gap events over doubling horizons, using low-count bounds for missing successors. The reverse estimate uses four wave packets per cell and a two-row Slater replacement with constructive contributions at both endpoints. In finite volume conjugation by the ground state identifies excess with Fisher information. Entropy dissipation gives the time bound. Integrating the equilibrium covariance gives the variance bound used for bounded local perturbations.

**Time-average concentration.** For a fixed bounded observation test of magnitude at most one, spatially averaged and centered as $\bar F$, the stationary circle process satisfies
$$
P\left(\left|t^{-1}\int_0^t\bar F(X_s)\,ds\right|\ge r\right)\le2\exp(-cTtr^2/L^2).
$$

**Proof.** The finite-volume energy inequality bounds the variational expression for the log moment generating function of $T\int_0^t\bar F$ by $CtT\lambda^2L^2$. Apply Feynman–Kac and optimize Chernoff bounds for both signs.

**Integrated variance.** For large $L$ and sufficiently large odd $T$ relative to $L$,
$$
\sup_F\int_0^\infty\operatorname{Cov}_{Q_T}(F(X_0),F(X_s))\,ds\asymp L^2/T
$$
over the same spatial averages.

**Proof outline.** The second derivative at zero of $T^{-1}\sup\operatorname{spec}(\mathcal L+\lambda T\bar F)$ equals $2T$ times the integral by spectral resolution. The exponential-moment bound gives the upper estimate. The packet trial state gives a lower variational bound $c\lambda u-Cu^2/L^2$ for small positive $u$. Optimize at $u\asymp\lambda L^2$.

## Spectral observation

**Definitions.** In the hard-edge problem $X$ is the increasing list of points measured from the last wall, $N(L)=\#(X\cap(0,L])$, and $X_{>L}$ is the unindexed tail. Write $\Delta(x)=\prod_{i<j}(x_j-x_i)$. For $\beta>0$ and $b=\beta/2$, the ordinary hard edge is the limit of ordered densities proportional to $\Delta^\beta\prod x_i^{b(a+1)-1}e^{-bx_i/N}$, $a>-1$. Set $h=a$, or $a-r$ for $r$ critical spikes $N\sigma_i\to c_i>0$ (one for general $\beta$, multiple for $\beta=1,2,4$). For fixed walls of powers $\alpha_j>-1$ with $K$ trapped particles use $h=(1+\sum\alpha_j)/b-1+2K$ on the right list at unit scale.

**Identification, deletion and remote equivalence.** For $Y_Z(u)=\sum_{z\in Z}e^u/(z+e^u)-e^{u/2}$ let $M,V$ be the limits of $T^{-1}\int_0^T Y_Z(u)\,du$ and $T^{-1}\int_0^T (Y_Z(u)-M_T)^2du$ through $T=j^2$, where $M_T$ denotes the first average. Almost surely
$$
V=1/(8\beta),\quad M(X)=-1/4+1/(2\beta)-h/2,\quad Q_L=N(L)+h/2=-1/4+1/(2\beta)-M(X_{>L}).
$$
Full laws are equivalent exactly for equal $(\beta,h)$, otherwise singular. Exterior laws have distance one unless $\beta$ agrees and $h-h'\in2\mathbb Z$, when distance tends to zero even jointly with $Q_L$. Known $\beta$ permits almost sure $o(1)$ error from $(L,L^{1+\epsilon}]$ for any $\epsilon>0$.

**Proof outline.** The Laguerre loop equation determines the resolvent bias and covariance. Integrated fluctuation estimates give summable errors along squares. Each deletion subtracts one from the mean. Positive Gram and chamber densities reduce perturbed lists after fixed deletions to equivalent ordinary laws. Tail triviality washes out the density difference. Average the field inside the available log band with endpoint margins and bound omitted points by resolvent tails.

**Finite-band statistic.** Choose $1<p<q<1+\epsilon$ and integer $m$ with $m(p-1)>1/2$, $m(1+\epsilon-q)>(1+\epsilon)/2$. Let $F$ be the beta$(m,m)$ distribution function, $A=\int_0^\infty F(1/(1+x))\,dx/(\pi\sqrt x)$, $a=p\log L$, $b'=q\log L$, $\ell=b'-a$. Then
$$
\widehat Q=-1/4+1/(2\beta)+\ell^{-1}\left[2A(e^{b'/2}-e^{a/2})-\sum_{L<x\le L^{1+\epsilon}}\int_a^{b'}F(e^u/(x+e^u))\,du\right].
$$
$\sqrt{\beta\ell}(\widehat Q-Q_L)$ tends in law to a standard normal.

**Proof outline.** Expand the polynomial $F$. Integrating the higher resolvent powers separates the ordinary resolvent integral and endpoint derivatives. The endpoint zeros suppress both omitted tails by the inequalities on $m$. Apply the integrated fluctuation limit.

**Unknown-model decision theorem.** For known $\beta$ and distinct candidate indices $h_j$ with prior probabilities $\pi_j$, put $i,j$ in the same class $C$ when $h_i-h_j\in2\mathbb Z$. Optimal prior success for recovering $N(L)$ tends to $\sum_C\max_{j\in C}\pi_j$. Worst-case success with a helper who knows the model, $B$ possible messages and shared randomness tends to $\min(1,B/\max_C|C|)$.

**Proof.** Round to the union of shifted integer lattices. Within a class the common limiting experiment assigns distinct targets to labels. Each message can select one. Randomly order labels and encode the first $B$.

### Hidden-count experiment

**Definition.** Observe $Y=X\cap W$ for deterministic exterior $W$, hide $N=\#(X\cap A)$, and set $U=(A\cup W)^c$. Use $K_{AB}=1_AK1_B$, $K_A=K_{AA}$, and $\|C\|_{HS}^2=\operatorname{tr}(C^*C)$. The optimal mean squared error is $E\operatorname{Var}(N\mid Y)$ by orthogonal projection. Exact success is $p_{\rm hit}=E\max_jP(N=j\mid Y)$. Mutual information in bits is $H_2(N)-E H_2(N\mid Y)$, where $H_2(p)=-\sum_j p_j\log_2 p_j$.

**Models and scales.**

- The Fermi ball has $K(x,y)=(2\pi)^{-d}\int_{|\xi|\le1}e^{i(x-y)\cdot\xi}d\xi$ and $A=\{|x|\le R\}$. The unit-density sine process is its one-dimensional dilation.
- On the half-filled lattice $K_{ij}=\sin(\pi(i-j)/2)/(\pi(i-j))$, $K_{ii}=1/2$. Hide $2R$ consecutive sites.
- For standard Bessel coordinates $\xi=4x>0$ use phase $\sqrt\xi$. For reflected Airy coordinates $x$ use phase $2(x_+)^{3/2}/3$. Hide through phase $R$. Shell widths are measured in phase units.
- The available exterior volume equals that of a shell of width $w$ adjacent to each exposed boundary. For a taper $f$, take $f=1$ on the hidden set and decrease linearly to zero over the shell. The rounded prediction is the nearest integer to $\int f(x)K(x,x)dx-\sum_{x\in Y}f(x)$.

**Count variance.** In the Fermi ball $S_A\sim c_dR^{d-1}\log R$ with $c_d=|\mathbb S^{d-1}|\operatorname{vol}(B_1^{d-1})/[\pi(2\pi)^d]$. For sine and the lattice $S_A\sim\log R/\pi^2$, and for either edge $S_A\sim\log R/(2\pi^2)$.

**Proof outline.** The determinantal two-point identity gives $S_A=\operatorname{tr}(K_A-K_A^2)$. For a projection this is the integral of $|K(x,y)|^2$ across the boundary. Angular integration for the ball leaves an inverse-distance integral on scales $1$ through $R$. The oscillatory component has bounded integral after rescaling. The edge coordinates give one boundary and the bulk interval two.

**Conditional variance and optimal observation.** For any such count with finite mean put
$$
B=S_A-\|K_{AW}\|_{HS}^2=\operatorname{tr}1_A(K-K^2)1_A+\|K_{AU}\|_{HS}^2.
$$
Conditional variance $V=\operatorname{Var}(N\mid Y)$ satisfies $EV\ge B$, $P(V<(1-\delta)^2B)\le1/(2\delta^2B)$ for $B>0$, $0<\delta<1$, and $1-p_{\rm hit}\ge B/(3+2B)$.

For Fermi balls, the half-filled lattice, sine and ordinary Bessel and Airy projections, budget the volume of an adjacent shell of width $R^\alpha$, $0<\alpha<1$, using the coordinates above. Optimal MSE, exact success and bits are respectively
$$
(1-\alpha)S_A(1+o(1)),\quad [2\pi(1-\alpha)S_A]^{-1/2}(1+o(1)),\quad-\tfrac12\log_2(1-\alpha)+o(1).
$$
The rounded linear taper simulates every allowed record jointly with the count to $o(1)$ in variation. Optimal success for testing $N>EN$ and for testing even parity tend to $1/2+\arcsin(\sqrt\alpha)/\pi$ and $1/2$.

**Proof outline.** Reveal occupations by rank-one kernel updates. For the block matrix $\left(\begin{smallmatrix}p&v^*\\v&D\end{smallmatrix}\right)$ the remaining kernel is $D-vv^*/p$ on presence and $D+vv^*/(1-p)$ on absence, excluding null outcomes. These formulas follow by taking the two coefficients of the single-site generating polynomial. The resulting martingale bounds variance loss, also under exhaustion by finite observations. Conditional count masses are coefficients of $\prod_j(1-p_j+p_jz)$ for conditional eigenvalues $p_j$. Fourier inversion gives a uniform local normal law and entropy $\frac12\log_2(2\pi eV)+o(1)$. For any weight $f=1$ on $A$ and zero on $U$, the unrounded linear prediction has error variance
$$
\tfrac12\iint(f(x)-f(y))^2|K(x,y)|^2dxdy+\operatorname{tr}f(K-K^2)f.
$$
Kernel asymptotics give matching bounds for the linear taper. Gaussian smoothing of the conditional means yields the simulation comparison and Gaussian sign formula.

**Finite-message theorem.** With $M$ messages, let $d_M=\inf_{a_1,\ldots,a_M}E\min_j|Z-a_j|^2$ for standard normal $Z$. Optimal MSE divided by $S_A$ tends to $1-\alpha+\alpha d_M$, equal to $1-2\alpha/\pi$ for two messages.

**Proof outline.** Orthogonal projection splits squared loss into conditional variance and quantization error of the posterior mean. The shell comparison gives the optimal Gaussian signal with variance fraction $\alpha$. The two normal centroids are $\pm\sqrt{2/\pi}$.

**Recovery thresholds.** In one dimension optimal success tends to zero iff $w/R\to0$, to one iff $w/R\to\infty$. In dimension $d\ge2$, volume $o(R^{d^2})$ forces failure for the Fermi ball. For multiplier $(1+\exp((|\xi|-1/2)/\tau))^{-1}$, success tends to one iff $w/R\to\infty$ and $R\tau\to0$. When $R\tau\to\infty$ even full exterior success vanishes, and when $R\tau\gg\log R$ information vanishes.

**Proof outline.** Integrate the unseen kernel over separated annuli. In higher dimension this gives $B\gtrsim R^d/\max(R,|W|^{1/d})$. In one dimension comparable widths have bounded taper variance and positive residual uncertainty. A logarithmic taper handles diverging ratios. Thermal variance adds order $R\tau$.

**Conditional chamber law.** Fix $0=p_0<\cdots<p_r=P$, wall exponents $\alpha_j>-1$ and chamber counts. Given all exterior points $P+y$ with $y\ge R$ and the count in $(P,P+R)$, the ordered remaining positions $X$ have conditional density proportional to $\Delta(X)^\beta\prod_{x\in X}\left[\prod_j|x-p_j|^{\alpha_j}\prod_{y\ge R}(1-(x-P)/y)^\beta\right]$. Assume reciprocal summability $\sum_{y\ge R}(1+y)^{-1}<\infty$. At prescribed positive scale the conditional specification determines the law.

**Proof outline.** Compare finite prefixes under rescaled tail boundary conditions. Summability of $(1+x)^{-1}$ bounds the log density ratio and gives uniqueness at fixed scale. Integration by parts with vector fields vanishing at the walls gives the normalized loop hierarchy. Localization at coincident atoms constrains their masses, and the boundary term fixes the scale.

**Scale and wall masses.** Fix chamber counts with total $K$, $\theta=\sum_j\alpha_j+\beta K$. The scale $d=\lim_{L\to\infty}\pi N(L)/(2\sqrt L)$ exists. At zero scale the last count is zero or a finite $l\ge1$ with $\theta+\beta(l-1)<-1$. For a positive Radon measure $\mu$ use $\mu f=\int f\,d\mu$, and evaluate divided differences at coincident points by differentiation. For prescribed scale $d_*\ge0$ put $\omega=(1+x)^{-1}$, $v=V(\omega)$ vanishing at the walls, $f=\omega g(\omega)$ with $V,g\in C^1[0,1]$, $g>0$. The equation is
$$
E e^{-\mu f}\left[(1-b)\mu v'+b\iint\frac{v(x)-v(y)}{x-y}\,d\mu(x)d\mu(y)+\sum_j\alpha_j\mu\left(\frac{v}{x-p_j}\right)-bd_*^2 V(0)-\mu(vf')\right]=0.
$$
With $\mu\omega<\infty$ its positive solutions are mixtures of chamber laws of scale $d_*$ with added wall masses $m_j\in\{0,1-(1+\alpha_j)/b\}\cap[0,\infty)$ and shifted exponents $\alpha_j+\beta m_j$. Counting measures have zero wall masses.

**Proof outline.** Integrability of the last particle gives the strict tail exponent. Localize the vector field at each wall to obtain the quadratic mass equation. Subtract the atoms, recover the chamber specification by integration by parts and determine the remaining scale from the boundary term.

## Edge response

**Kernels.** For standard Bessel and reflected Airy respectively,
$$
K_\nu(x,t)=\tfrac12\int_0^1 J_\nu(r\sqrt x)J_\nu(r\sqrt t)r\,dr,\qquad K_{\rm Ai}(x,t)=\int_0^\infty\mathrm{Ai}(r-x)\mathrm{Ai}(r-t)\,dr.
$$
Here $J_\nu$ is the Bessel function of the first kind. For the representation $(t-x)K=f(x)h(t)-h(x)f(t)$ use $(J_\nu(\sqrt x),\sqrt x J_{\nu+1}(\sqrt x))/\sqrt2$ or $(\mathrm{Ai}(-x),\mathrm{Ai}'(-x))$. The spectral cutoffs below use these coordinates directly. Write $P_A,P_B,P_{AB}$ for the two restrictions and their joint law.

**Leading signed response.** For standard Bessel order $\nu>-1$ or reflected Airy, let $A=(-\infty,M]$ within the domain, $B=(R,\infty)$, $1\le M\le R/2$. Let $\dot P_A$ differentiate the head law under $x/(1+t)^2$ or $x-t$. Let $(P_*,d)$ be Bessel order $\nu+2$ with $1/[2(\nu+1)]$, or reduced Airy Palm at zero with $K(0,0)/\mathrm{Ai}(0)^2$. Then
$$
\|P_{AB}-P_A\otimes P_B-d\dot P_A\otimes(P_{*,B}-P_B)\|_{\rm var}\lesssim M/R.
$$
Joint distance from independence and maximal event covariance are of order $\sqrt{M/R}$ as $M/R\to0$.

**Proof outline.** Expand the integrable kernel across the gap. The leading cross block is separable. Differentiating Fredholm determinants identifies its quadratic contribution with the two signed factors, of norms $\asymp\sqrt M$ and $\asymp R^{-1/2}$. Trace norm estimates bound the remaining terms.

**Conditional law.** Put $L=K+K_{\cdot A}(I-K_A)^{-1}K_{A\cdot}$, $l(x)=L(x,x)$ and $Z=\int_A l(x)dx$. The probability of one point in $A$ is $\det(I-K_A)Z$. Its conditional position has density $l/Z$. Given position $x$, the exterior kernel is $L_B-L_{Bx}L_{xB}/l(x)$.

**Proof.** Factor the generating determinant at the void multiplier $-1_A$. The remaining kernel is $L$ by block inversion. Differentiate once in the head multiplier and apply the rank-one determinant formula to the exterior block.

**One-position classification.** Condition on one head point $U$. Transform $f,h$ by $I+K_{\cdot A}(I-K_A)^{-1}1_A$ to $Q,H$. For bounded centered nonzero $b(U)$ take the least weight $\kappa$ among nonzero Lebesgue integrals on $A$ of $bx^j$ against $Q^2,QH,H^2$, weighted $j,j+1/2,j+1$. Then
$$
\sup_{|G|\le1}|E[b(U)G(X_B)]|\asymp_b R^{-\kappa-1/2}.
$$
For every nonconstant measurable record $D=\psi(U)$ in a standard Borel space, $d_{\rm TV}(\mathcal L(D,X_B),\mathcal L(D)\otimes\mathcal L(X_B))\asymp R^{-k/2}$ for some integer $k\ge1$. Every such rate occurs for balanced binary questions and for records uniform on $[0,1]$. For a balanced sign the displayed supremum is the distance between the two conditional exterior laws, so optimal success is one half times one plus this distance.

**Proof outline.** Conditioning gives a rank-one subtraction from the hole resolvent. Expand its denominators at infinity and test leading coefficients on three intervals. Vanishing of all $Q^2$ moments would annihilate the entire Laplace transform of $bQ^2$. Analyticity forces $b=0$. Split the nonatomic law preserving the lower moments while separating the next, then iterate for uniform digits.

**Transfer under a density change.** Tilt the ordinary Bessel law in $y=x/4$ by $F\in L^p$, $p>1$, with $F_T$ measurable from the points in $(0,T]$ and $\|F-F_T\|_p=O(T^{-1/2})$. Restore $m$ points before the first. Uniformly in records above $L$, joint count-record distance from the reference with count shifted by $m$ is $O_p(L^{-(1-1/p)/2})$. For the critical-spike and fixed-wall models with $\beta=2$ satisfying the approximation hypotheses with $p\ge2$, the fixed-exponent shell asymptotics persist for squared error, exact success and information.

**Proof outline.** Telescope approximants on doubling scales and interpolate the head-tail variation bound with Hölder's inequality. Control the restored points by the first-point tail. Conditional variance estimates and count truncation transfer the entropy asymptotics.

## Prime products and the GUE conjecture

**Definition.** Take $U$ uniform on $[T,2T]$ and put $\lambda_T=(\log T)/(2\pi)$. For a nontrivial zeta zero $\rho=\sigma+i\gamma$ the marked point is $z_\rho=\lambda_T(U-\gamma)+i\lambda_T(\sigma-1/2)$. The Gaussian unitary ensemble (GUE) conjecture for these zeros means convergence of the expected sums of continuous compactly supported tests over ordered distinct $k$-tuples of projected points to their integrals against $\det[S(x_i-x_j)]$, for every fixed $k$. Distinct labels count multiplicities. The mark tracks displacement from the critical line. Use $\widehat f(u)=\int f(x)e^{-2\pi iux}dx$.

**Equivalence with full GUE.** Fix $1/2<b<1$ and real $f$ with $\widehat f\in C_c^\infty(-b,b)$ using $2\pi$ frequencies. Put $a_p=(\log p)\widehat f(\log p/\log T)/(\sqrt p\log T)$ and $X_T=-2\Re\sum_{p\le T^b}a_pp^{iU}$. Full sine convergence of zeta ordinates with multiplicity is equivalent, without assuming the Riemann hypothesis, to
$$
Ee^{iX_T}\to D(f)=E_S\exp(i\sum_x f(x)-i\widehat f(0))
$$
for all such tests.

**Proof outline.** Keep horizontal offsets in the explicit formula. Density bounds give tight marked limits and control tails. Prime powers and the archimedean remainder vanish after centering. Equality of band data gives exponential decay for the difference transform. Split the two half-lines and use conditional absolute continuity of a movable sine point to identify the configuration. Take $\widehat g(u)=\exp(1-1/(1-(u/b)^2))$ for $|u|<b$ and zero elsewhere. Rational combinations of rational translates of $g$ determine the joint laws because any interior test is the convolution of $g$ with the inverse transform of $\widehat f/\widehat g$.

**Residual criterion and localization.** Set $V=\int_0^b u|\widehat f(u)|^2du$. Choose an even Schwartz probability density with angular transform $\varphi$ supported on $[-1,1]$. Set $M_T=\log\log T$, $K_T(v)=\varphi(v/M_T)\int_1^2e^{itv}dt$. For $T\le H_T=o(T\log T)$ sum over coprime squarefree positive $m,n$ with all prime factors $\le T^b$,
$$
R_T(f)=\sum_{\substack{\max(m,n)>H_T\\0<|\log(m/n)|\le M_T/T}}\prod_{p\mid m}(-ia_p)\prod_{p\mid n}(-i\overline{a_p})\,K_T(T\log(m/n)).
$$
Then $Ee^{iX_T}=e^{-V}(1+R_T(f))+o(1)$. Full GUE is equivalent to $R_T(f)\to e^V D(f)-1$ for every test. This limit is the unresolved arithmetic condition. One may retain only $|\log(m/n)|\lesssim(\log\log T)/T$, both products above $T(\log T)^{2-\epsilon}/2$ and $|m-n|>(\log T)^{1-\epsilon}$, $0<\epsilon<1$. The residual cannot vanish on all tests.

**Proof outline.** Expand $\prod_p(1-2i\Re(a_pp^{iU}))$. Its logarithm is $iX_T+V+o_P(1)$ by the prime number theorem and mean squares. Exact matches contribute one. Fourier smoothing localizes ratios. Mean-value bounds remove products through $o(T\log T)$, and grouping by differences removes the additional ranges. With $g=1_{u>0}\widehat f$ the sine determinant gives
$$
\log D(\lambda f)=-\lambda^2V-\tfrac14\lambda^4\int_1^{2b}(s-1)|(g*g)(s)|^2ds+O_f(|\lambda|^5).
$$
Positive mass above $1/2$ permits a nonzero quartic term. Independently, a Gaussian limit for every prime test would allow shifted band statistics inconsistent with the zero constraints. Changing prime signs preserves exact matches, so these alone cannot identify the target.

**Near-match lemma.** For $1/2<\alpha<b$ take products $a=pq$ of primes in $[T^\alpha,2T^\alpha]$, $p\le q$. Their number is $M\asymp T^{2\alpha}/(\log T)^2$. For $G_{ac}=\int_1^2 e^{itT\log(a/c)}dt$,
$$
\|G-I_M\|_F/\sqrt M\gtrsim\sqrt{M/T}\to\infty.
$$
Yet $G$ admits vanishing-error approximations of rank $O(T+\log M)$.

**Proof.** Partition the log-products into $O(T)$ intervals of length $\le1/(2T)$. Within a bin $|G_{ac}|\ge1/2$. Sum squared occupancies and subtract the diagonal. For the rank estimate center the logarithms and Taylor-expand the phase vectors to degree $C(T+\log M)$. The factorial remainder is $O(M^{-3})$ and the approximate Gram matrix factors through the polynomial coefficients.

**Uniform separation theorem.** For the countable determining family every subsequential joint law is singular to the centered Gaussian reference with one-test characteristic function $e^{-V(f)}$. For each $\epsilon>0$ some continuous cylinder test $0\le F\le1$ has limiting lower expectation $\ge1-\epsilon$ on the prime side and Gaussian expectation $\le\epsilon$. Thus some finite family has $\liminf_T\max_j|R_T(f_j)|>0$ for the residual sums.

**Proof outline.** For rational translates $f_j$ of the determining bump define $d(a)_j=f_j(a)-f_j(1)$ and $a_i=1+1/i$. Intensity excludes points projecting to $0,1,a_1,a_2,\ldots$ almost surely. No three admissible statistic vectors can be $v,v+d(a_i),v+d(a_j)$ for distinct positive $i,j$. Indeed, appending $a_i$ to the first configuration and $1$ to the second equates their band data, and the analogous equality for $a_j$ contradicts uniqueness under moving one point. The Gaussian law translated by $d(a_i)$ approaches the original in variation. A positive Gaussian mass of admissible configurations would force overlap with the forbidden translates. Tightness and cylinder approximation separate the families. At fixed height $U=T(1+\Phi(G))$ for standard normal $G$ with distribution function $\Phi$. Averaging $m$ independent copies of $e^{iX_T}$ has probability of error $>\eta$ at most $4e^{-m\eta^2/4}$ by Hoeffding on real and imaginary parts.

### Prime-indexed Frobenius maps

**Definition.** For a finite prime set $\mathcal P$ take finite free modules over $\mathbb Z[z^{\pm1}]$ with a matrix $A_p$ invertible after inverting $p$ for each $p\in\mathcal P$. The lifts $\phi_p(z)=z^p$ fix integers and satisfy $A_p\phi_p(A_q)=A_q\phi_q(A_p)$. A morphism to matrices $B_p$ is an integral matrix $C$ satisfying $CA_p=B_p\phi_p(C)$. A line has rank one, and is effective when all prime exponents are nonnegative.

**Line classification.** When $2$ is included, lines are classified by exponents $d_p\in\mathbb Z$ and signs $\epsilon_p$. Morphisms are integers for equal labels and zero otherwise. Positive lines have additive degree $\sum d_p\log p$. The averaged multiplier at a product ratio $m/n$ is $\int_1^2 e^{itT\log(m/n)}dt$.

**Proof.** Units are $\epsilon_pp^{d_p}z^{u_p}$. Commutation forces $u_p=(p-1)u_2$, removable by a common basis change. A finite set of Laurent exponents invariant under doubling contains only zero. Unique factorization identifies degree zero with exact matching. Integrating the phase gives convergence to the matching projector for fixed finite lists.

**Extension groups.** Let $m,n$ have all prime factors in $\mathcal P$. For lines with diagonal factors $\alpha_p=p^{v_p(m)},\beta_p=p^{v_p(n)}$, $m\ne n$, module-split effective extensions form $\mathbb Z/g$ for $g=\gcd_p|\alpha_p-\beta_p|$. Composition at $z=1$ embeds this as the subgroup of order $g$ in $\mathbb Z/|m-n|$.

**Proof.** Solve the nonconstant coboundary equations on exponent chains $j,pj,\ldots$. Intersecting the localizations gives integral coefficients. Remaining constants are $(\alpha_p-\beta_p)t$ with $t\in g^{-1}\mathbb Z/\mathbb Z$. Composition sends $t$ to $(m-n)t$ modulo $|m-n|$. For equal lines constants instead give $\mathbb Z^{|P|}$.

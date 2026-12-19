# STATEMENT

**Theorem 24.** For an integer $d\ge1$ put $p=d+3$. Let $A_{{\rm win},d}$ be the [[WIDE_ARCHITECTURE|wide architecture]] whose training draws a $1\times N$ matrix $w$, scalars $w_0,T$, vectors $z,u,v$ and $N\times N$ matrices $M_1,\ldots,M_d$. Inference draws a vector $x$ and computes

$$
\begin{aligned}
q&=\min(1,(\operatorname{mean}z)^2), & g&=\min\big(q^2,(q|T|-|u\odot v|)_+\big),\\
h^0&=g\odot\max(-q,\min(q,x)), & h^\ell&=\min\big(q^{3+\ell},(\bar M_\ell h^{\ell-1})_+\big)\quad(1\le\ell\le d),\\
a&=q^p\mathbf 1,\qquad y=a+h^d, & S&=\big(q^{2p+2}-(\bar wa)^2\big)_++\big(q^2(q^{2p}+\operatorname{mean}(y\odot y))-(q^pw_0+\bar wy)^2\big)_+.
\end{aligned}
$$

Write $G=(w_0,w)$ for the readout, $U$ for the other model variables and $f(W,x)$ for the output at model $W$ and inference input $x$.

**(a)** $A_{{\rm win},d}\in\mathcal A_{\rm wide}\setminus\mathcal A^\circ_{\rm wide}$, so it belongs to $\mathcal A_{\rm gd}$ with zero steps, and $V_N\asymp N^{-(4d+17)}$.

**(b)** Fix $r\ge1$ and $C>0$. There is $c>0$ such that for all large $N$ and $1\le R\le N^r$ the following holds. Let $\xi$ be a random element independent of $W$. Let $F_1,\ldots,F_N$ be functions with $F_i(U,w_0,w_{-i},\xi)$ square-integrable, where $w_{-i}$ omits the entry $w_i$. Let $c_t(U,\xi)$ be real and $x_t(U,\xi)$ inference inputs with $\sum_{t=1}^R|c_t|\le N^C$. Then

$$
\widehat\mu=\sum_{i=1}^NF_i(U,w_0,w_{-i},\xi)+\sum_{t=1}^Rc_t(U,\xi)\,f\big(W,x_t(U,\xi)\big)
\quad\text{satisfies}\quad
\mathbb E\big(\widehat\mu-\mu_N(W)\big)^2\ge c\,\frac{V_N}R.
$$

A [[FORWARD-PASS_FORM|forward-pass form]] with $\sum_{t\ge1}|c_t|\le N^C$ is the case where $c_t,x_t$ depend on $\xi$ alone, $F_1=c_0$ and $F_i=0$ for $i\ge2$; if $\mathbb Ec_0^2=\infty$ its error is infinite. Consequently, if such estimates with $R$ passes have error at most $K(1+\ln N)^KV_N/N^{k+1}$, then $R\ge cN^{k+1}/(K(1+\ln N)^K)$ for large $N$, with $c$ taken at $r=k+1$.

**(c)** For every integer $k\ge0$, $A_{{\rm win},1}$ has an advice-free estimator [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]].

# PROOF

Write $\Pr$ for probabilities, $\varphi,\Phi$ for the standard normal density and distribution function, $\mathrm{He}_n$ for the probabilists' Hermite polynomials and $\nu$ for an error bounded by $O_s(N^{-s})$ for every $s$, as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Until the section on transfer, all entries are independent standard normals and arithmetic is real.

## Membership and the window identity

Absolute values, minima and positive parts are maxima after multiplying by the coefficient $-1$ or $0$. The scalar $q$ comes from a vector mean and scalar products, $q|T|-|u\odot v|$ adds a scalar to a vector, and $a=0\odot z+q^p$. The products with $M_\ell$ and $w$ are instructions of type 2, the latter with vector argument and scalar result. All coefficients are $0,\pm1$. So $A_{{\rm win},d}$ is wide, and the instruction computing $q|T|-|u\odot v|$ reads a scalar operand. With zero steps it is a [[GRADIENT_ARCHITECTURE|gradient architecture]].

Put $\zeta=N(\operatorname{mean}z)^2$, which has the $\chi^2_1$ law, so $q=\min(1,\zeta/N)$. Let $P(t)=(q^2-t^2)_+$, $e_*=(0,\mathbf 1/\sqrt N)\in\mathbb R^{N+1}$, and for an input $x$

$$
\psi_x=\big(1,\;y/(\sqrt Nq^p)\big),\qquad\lambda_x=\|\psi_x\|^2,\qquad e_x=\psi_x/\sqrt{\lambda_x}.
$$

Since $0\le h^d\le q^p$, every entry of $y/q^p$ lies in $[1,2]$. Hence $\lambda_x\in[2,5]$, $\lambda_xe_{x,0}^2=1$, $e_{x,i}^2\in[1/(5N),2/N]$ for $i\ge1$, and $\langle e_x,e_{x'}\rangle\ge0$. Expanding the squares,

$$
S=q^{2p}\big\{P(\langle G,e_*\rangle)+\lambda_xP(\langle G,e_x\rangle)\big\}\le6q^{2p+2},
$$

so the output clamp is inactive for $q\le1/2$. Here $G$ is independent of $U$ and $x$. Also $\int P=4q^3/3$ and, for $q\le1$, $\mathbb EP(Z)^2\in[\varphi(1),\varphi(0)]\cdot\frac{16}{15}q^5$.

## Windows

The density of $|u_iv_i|$ is

$$
f_*(t)=\frac2\pi\int_0^\infty e^{-(s^2+t^2/s^2)/2}\,\frac{ds}s=\frac2\pi\ln\frac1t+O(1)\qquad(0<t\le1).
$$

Split at $t$ and $1$. The outer pieces are bounded, using $s\mapsto t/s$ on $(0,t)$, and on $[t,1]$ replacing the exponential by one costs at most $\frac12\int_t^1(s^2+t^2/s^2)\,ds/s\le\frac12$. So $f_*$ is decreasing, its distribution function $F_*$ is concave and $F_*(t)\le Ct(1+\ln(1/t))$.

Call coordinate $i$ active if $g_i>0$ and the window partial if $0<g_i<q^2$. Given $\zeta,T$, activity is independent across coordinates with probability $F_*(q|T|)$. So $J=\#\{i:g_i>0\}$ is binomial with mean $NF_*(q|T|)=\frac2\pi\zeta|T|\ln N+O_B(1)$ for $\zeta\in[1,2]$, $|T|\in[B,2B]$. By concavity each window is partial with probability at most $F_*(q^2)$, so some window is partial with probability at most $CNq^2(1+\ln(1/q))$.

For $r\ge1$ fix $B\ge\pi(r+2)/\ln2$ and let $E_r$ be the event

$$
1\le\zeta\le2,\qquad B\le|T|\le2B,\qquad(r+2)\log_2N\le J\le6B\ln N,\qquad g_i\in\{0,q^2\}\ \text{for all }i.
$$

It depends only on $z,u,v,T$. By binomial concentration $\Pr(E_r)$ is bounded below for large $N$. On $E_r$, $q\in[1/N,2/N]$ and $q^2NJ\le1/64$ for large $N$.

Call an active $i$ saturated for $x$ if $|x_i|\ge q$; then $h^0_i=\pm q^3$. Two independent inputs are saturated with opposite signs at a given active coordinate with probability $2\Phi(-q)^2\ge\frac12-q$, independently over coordinates. So they have no such opposite coordinate with probability at most $(\frac12+q)^J\le2^{-J}e^{2qJ}$.

## Separation

Suppose $g_i\in\{0,q^2\}$ for all $i$, $q^2NJ\le1/64$, and inputs $x,x'$ have an opposite saturated coordinate. Then, over the matrices and except with probability $2de^{-c_1N/\sqrt J}$,

$$
0\le\langle e_x,e_{x'}\rangle\le1-c_d/\sqrt J.
$$

Put $s^\ell=h^\ell/q^{3+\ell}$ and likewise $s'^\ell$. Then $s^0\in[-1,1]^N$ is supported on the active coordinates and $\|s^0\|\in[1,\sqrt J]$. The opposite coordinate gives normalised vectors at distance at least $2/\sqrt J$, so the angle $\theta_0$ between $s^0,s'^0$ is at least $2/\sqrt J$. For the rows $m_k$ of $M_\ell$, independent of $s^{\ell-1},s'^{\ell-1}$,

$$
s^\ell_k=\min\big(1,(\langle m_k,s^{\ell-1}\rangle/(q\sqrt N))_+\big).
$$

The event $\langle m_k,s^{\ell-1}\rangle>0\ge\langle m_k,s'^{\ell-1}\rangle$ has probability $\theta_{\ell-1}/(2\pi)$. Also $0<\langle m_k,s^{\ell-1}\rangle<q\sqrt N$ has probability at most $q\sqrt N/\|s^{\ell-1}\|$. At $\ell=1$ this gives $(s^1_k,s'^1_k)=(1,0)$ with probability at least $(1/\pi-1/8)/\sqrt J\ge1/(6\sqrt J)$, and likewise $(0,1)$. Rows are independent, so a binomial tail gives at least $N/(12\sqrt J)$ rows of each type except with probability $2e^{-c_1N/\sqrt J}$. These rows give $\|s^1\|^2\ge N/(12\sqrt J)$ and normalised distance at least $(12\sqrt J)^{-1/2}$, so $\theta_1\ge J^{-1/4}/4$. At later layers the threshold term is $O(qJ^{1/4})=o(J^{-1/4})$ since $q\sqrt J\le1/(8\sqrt N)$. Inductively every layer has at least $c_1N/\sqrt J$ rows of each type, with $c_1$ absolute, except with probability $2de^{-c_1N/\sqrt J}$.

At layer $d$, with at least $c_1N/\sqrt J$ rows of each type, $\psi_x=(1,(\mathbf 1+s^d)/\sqrt N)$. On $(1,0)$ rows $\psi_x-t\psi_{x'}$ has entries $(2-t)/\sqrt N$ and on $(0,1)$ rows $(1-2t)/\sqrt N$. Thus

$$
\operatorname{dist}(\psi_x,\mathbb R\psi_{x'})^2\ge\frac{c_1}{\sqrt J}\min_t\big[(2-t)^2+(1-2t)^2\big]=\frac{9c_1}{5\sqrt J}.
$$

Since $\lambda_x\le5$, $1-\langle e_x,e_{x'}\rangle^2\ge9c_1/(25\sqrt J)$, and $1-\rho\ge(1-\rho^2)/2$ for $\rho\in[0,1]$.

## Noise

Write $Y=\operatorname{clamp}(S)$ for the real output. Clamping is $1$-Lipschitz, so $\operatorname{Var}(Y\mid W)\le\mathbb E[(Y-\operatorname{clamp}(q^{2p}P(\langle G,e_*\rangle)))^2\mid W]\le25q^{4p}\mathbb E_xP(\langle G,e_x\rangle)^2$. For fixed $x$ and $U$, $\langle G,e_x\rangle$ is standard normal, so $V_N\le25\cdot\frac{16}{15}\varphi(0)\mathbb Eq^{4p+5}\le CN^{-(4p+5)}$ since $q\le\zeta/N$.

For the lower bound use $V_N=\frac12\mathbb E(Y-Y')^2$ for inputs $x,x'$ sharing $W$. On $E_1$ clamping is inactive, the model-only term cancels and

$$
\mathbb E_G(S-S')^2\ge2q^{4p}\lambda_x\lambda_{x'}\big(\mathbb EP(Z)^2-\mathbb EP(Z_1)P(Z_2)\big),
$$

where $Z_1,Z_2$ are standard normals with correlation $\rho=\langle e_x,e_{x'}\rangle$. Their joint density is at most $1/(2\pi\sqrt{1-\rho^2})$, so $\mathbb EP(Z_1)P(Z_2)\le(4q^3/3)^2/(2\pi\sqrt{1-\rho^2})$. On $E_1$, pairs with an opposite coordinate and separation have probability tending to one, and for them this is $O(q^6J^{1/4})=o(q^5)$. Hence $V_N\ge c\,\mathbb E[\mathbf 1_{E_1}q^{4p+5}]\ge cN^{-(4p+5)}$. As $4p+5=4d+17$, this gives the exponent in (a) for the real process.

## Hermite coefficients

Write $P=\sum_n\widehat A_n\mathrm{He}_n/\sqrt{n!}$ with $\widehat A_n=\mathbb E[P(Z)\mathrm{He}_n(Z)]/\sqrt{n!}$ and $\sum_n\widehat A_n^2=\mathbb EP(Z)^2$. Odd coefficients vanish. For $n=2l$,

$$
\mathrm{He}_n(t)=\mathrm{He}_n(0)\sum_{j=0}^l\kappa_jt^{2j},\qquad\kappa_0=1,\qquad|\kappa_j|=\frac{2^jl!}{(l-j)!(2j)!}\le\frac{n^j}{(2j)!}.
$$

So $|\mathrm{He}_n(t)/\mathrm{He}_n(0)-1|\le\cosh(\sqrt n|t|)-1<1/30$ for $nt^2\le1/16$. Also $|\mathrm{He}_n(0)|/\sqrt{n!}=(\binom{2l}l4^{-l})^{1/2}\in[(2n)^{-1/4},(\pi n/2)^{-1/4}]$. Since $P\ge0$ is supported on $[-q,q]$, for even $n\ge2$ with $nq^2\le1/16$

$$
\tfrac{29}{30}(2n)^{-1/4}\varphi(1)\tfrac43q^3\le|\widehat A_n|\le\tfrac{31}{30}(\pi n/2)^{-1/4}\varphi(0)\tfrac43q^3.
$$

On the band of even $n$ with $1/32\le nq^2\le1/16$ there are at least $1/(64q^2)-1$ terms, each with $n^{-1/2}\ge4q$. Hence $\sum_{\rm band}\widehat A_n^2\ge c_2q^5$ for small $q$. Also $\sum_{n\le M_0}\widehat A_n^2\le Cq^6\sqrt{M_0}$ whenever $M_0\ge1$ and $M_0q^2\le1/16$.

For unit vectors $e,e'$, $\mathbb E_G\,\mathrm{He}_n(\langle G,e\rangle)\mathrm{He}_{n'}(\langle G,e'\rangle)=\delta_{nn'}n!\langle e,e'\rangle^n$.

## Two blocks

Fix $U,\xi$ with $U\in E_r$, so only $G$ varies. Index $G$ by $0,\ldots,N$, with $0$ for $w_0$. The degree-$n$ chaos of $L^2(G)$ is isometric to symmetric tensors in $(\mathbb R^{N+1})^{\otimes n}$ with the Hilbert–Schmidt norm, and $\mathrm{He}_n(\langle G,e\rangle)/\sqrt{n!}$ corresponds to $e^{\otimes n}$. So the degree-$n$ part of $P(\langle G,e\rangle)$ is $\widehat A_ne^{\otimes n}$. Call index tuples strings. A square-integrable function not depending on $G_i$ has zero tensor at every string containing $i$, since the corresponding Hermite product has positive degree in $G_i$. So on strings containing every index $1,\ldots,N$ all terms $F_i$ vanish.

Take $n=2l$ in the band, so $l\ge N^2/256$. Flatten to matrices with $l$ indices per side. Let $S_{\rm I}$ be the $l$-strings over $\{1,\ldots,N\}$ containing every index, and $S_{\rm II}$ the $l$-strings over $\{0,\ldots,N\}$ starting with $0$ and containing every index $1,\ldots,N$. The blocks $S_{\rm I}\times S_{\rm I}$ and $S_{\rm II}\times S_{\rm II}$ are disjoint sets of strings, since only the second uses $0$. Let $s=\sum_tc_t$. After dividing the degree-$n$ part of $\widehat\mu-\mu$ by $q^{2p}\widehat A_n$, the blocks are:

- **Block I:** $(s-1)\omega\omega^\top$ plus $\sum_tc_t\lambda_{x_t}e_{x_t}^{\otimes2l}-\mathbb E_x\lambda_xe_x^{\otimes2l}$ restricted, where $\omega$ is $e_*^{\otimes l}$ restricted to $S_{\rm I}$.
- **Block II:** $K-D$ with $K=\sum_tc_tv_{x_t}v_{x_t}^\top$ and $D=\mathbb E_xv_xv_x^\top$. Here $v_x$ is $\sqrt{\lambda_x}e_x^{\otimes l}$ restricted to $S_{\rm II}$, and $e_*$ vanishes at index $0$.

$\|\omega\|^2$ is the chance that $l$ uniform draws from $\{1,\ldots,N\}$ cover every index, at least $1-Ne^{-l/N}$. Since $e_{x,0}^2\ge1/5$, each restricted $\lambda_xe_x^{\otimes2l}$ in Block I has norm at most $5(4/5)^l$. Since $\lambda_xe_{x,0}^2=1$ and $e_{x,i}^2\ge1/(5N)$, $\|v_x\|^2$ is the chance that $l-1$ draws with law $(e_{x,i}^2)_i$ cover $1,\ldots,N$. Nonnegativity gives

$$
1-Ne^{-(l-1)/(5N)}\le\|v_x\|^2\le1,\qquad0\le v_x^\top v_{x'}\le\langle e_x,e_{x'}\rangle^{l-1}.
$$

These hold for all inputs, chosen or random. Let $\varepsilon_N=5(N^C+1)(4/5)^l+N^{C+1}e^{-(l-1)/(5N)}$, which is $\nu$. By the reverse triangle inequality, Block I has squared norm at least $(|1-s|\|\omega\|^2-\varepsilon_N)_+^2\ge(1-s)^2/4-\varepsilon_N^2$ for large $N$. $K$ is symmetric of rank at most $R$ with $|\operatorname{tr}K-s|\le\varepsilon_N$. Cauchy–Schwarz on its eigenvalues gives $\|K\|_F^2\ge(\operatorname{tr}K)^2/R$, and $\|K-D\|_F^2\ge\|K\|_F^2/2-\|D\|_F^2$. The two blocks together are at least

$$
\frac{(1-s)^2}4+\frac{s^2}{4R}-\|D\|_F^2-2\varepsilon_N^2\ge\frac1{4(R+1)}-\|D\|_F^2-2\varepsilon_N^2.
$$

This holds whatever $s$ is, including when it depends on the hidden matrices. Write $D_l$ for the matrix at degree $2l$. Multiply by $q^{4p}\widehat A_n^2$ and sum the orthogonal degrees. Since $\|D_l\|_F^2=\mathbb E_{x,x'}(v_x^\top v_{x'})^2\le\mathbb E_{x,x'}\langle e_x,e_{x'}\rangle^{N^2/128-2}$ for every $l$ in the band,

$$
\mathbb E_G(\widehat\mu-\mu)^2\ge q^{4p}\sum_{\rm band}\widehat A_n^2\Big(\frac1{4(R+1)}-2\varepsilon_N^2\Big)-q^{4p}\,\mathbb EP(Z)^2\,\mathbb E_{x,x'}\langle e_x,e_{x'}\rangle^{N^2/128-2}.
$$

The inputs are independent of the matrices. By the opposite-coordinate bound with $J\ge(r+2)\log_2N$, separation and $J\le6B\ln N$, the last expectation averages over $E_r$ to at most $2N^{-r-2}$ for large $N$. With $q\in[1/N,2/N]$ and the band bound,

$$
\mathbb E(\widehat\mu-\mu)^2\ge N^{-(4p+5)}\Big(\frac{c_2\Pr(E_r)}{8R}-2^{4p+6}N^{-r-2}-\nu\Big)\ge\frac{c_3N^{-(4p+5)}}R
$$

for $R\le N^r$ and large $N$. With $V_N\le CN^{-(4p+5)}$ this is (b) for the real process.

## Transfer and regularity

Couple every entry to its printed value as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]: the printed weights are $W=Q(W_{\mathbb R})$ coordinatewise, with $Q$ the rounded quantile map, and likewise fresh inputs. Off events of probability $N^{O(1)}2^{-b}$ all entries are $O(\sqrt b)$ and within $O(2^{-b})$ of their real values. The program has fixed depth with polynomially Lipschitz instructions on polynomial boxes, and inputs enter only through $\max(-q,\min(q,x))$. With [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]], printed and real outputs then differ by $N^{O(1)}2^{-b}$, uniformly over input settings. Outputs are bounded, so the two-draw formula transfers $V_N$ up to $\nu$, and $\mu_N(W)$ is within $\nu$ of the real conditional mean in $L^2$. This proves the exponent in (a).

For (b) evaluate $F_i,c_t,x_t$ at the printed values. Each $F_i\circ Q$ still omits $w_{i,\mathbb R}$, and the real passes take the printed input settings. So the real bound applies to the real-arithmetic counterpart of $\widehat\mu$. By $\sum_t|c_t|\le N^C$ the two differ by $\nu$ in $L^2$, and the printed error is at least half the real error minus $\nu$. The pass count follows by applying (b) at $r=k+1$ when $R\le N^{k+1}$.

Written values are Gaussian draws, $\operatorname{mean}z$ and its square, products $u_iv_i$, quantities bounded by $6$, normalised products of independent Gaussian matrices or rows with vectors of entries at most $2$, and sums and squares of these. All have bounded second moments, also after transfer. Dense templates cost at least quadratic size and print linearly, so $A_{{\rm win},d}$ is [[ADMISSIBLE|admissible]] once $V_N>0$.

To check $V_N>0$ at every width take $z$ and all $M_\ell$ with entries $2$, $u=0$, $T=1$ and $x=\pm\mathbf 1$. For $N\ge2$, $b\ge4$; take $w=0$ and $w_0=3/2$. Then $q=1$ and $h^d=\mathbf 1$ or $0$, so the output is $1+(1+\operatorname{mean}(y\odot y)-9/4)_+$. Rounding gives $\operatorname{mean}(y\odot y)\ge3.25$ at $x=\mathbf 1$, hence a clamped output $2-2^{-b}$, and output $1$ at $x=-\mathbf 1$. For $N=1$, $b=1$ and values are clamped to $[-2,2]$. Take $w=1$ and $w_0=0$: the outputs are $0$ at $x=1$ and $1$ at $x=-1$. The values $0,\pm\frac12,\pm1,\frac32,2$ all have positive mass under $\gamma_b$ at these precisions. So $A_{{\rm win},d}$ is [[REGULAR|regular]], proving (a).

## An estimator at every order for $d=1$

Take $d=1$, $p=4$, so $V_N\asymp N^{-21}$ and $t_I\ge N^2$. Fix $k$. Put $T_1=q^8P(\langle G,e_*\rangle)$ and $T_2(x)=q^8\lambda_xP(\langle G,e_x\rangle)$, so $S=T_1+T_2(x)$ for $q\le1/2$. The estimator reads $W$ and branches on quantities depending only on $z,u,v,T$.

- **F.** If $q>N^{-3/4}$ or $J>(1+\ln N)^5$, return $0$.
- **P.** Otherwise, if some window is partial, average $n_P=N^k\lceil1+\ln N\rceil$ passes.
- **S.** Otherwise, if $2^J\le N^{k+1}$, use enumeration.
- **H.** Otherwise use Hermite truncation.

**F** has probability $\nu$. Indeed $\zeta>(\ln N)^{3/2}$ or $|T|>(\ln N)^{3/2}$ has probability $\nu$, and otherwise $J$ has mean at most $C(\ln N)^4$, so $\Pr(J>(1+\ln N)^5)\le2^{-(1+\ln N)^5}$. Off F, $q^2NJ\le1/64$ and $qJ\le1/8$ for large $N$. Errors below are averaged over $G$, which is independent of the branch and of fresh inputs, and $\mathbb E_G\mathbb E_xT_2^2\le25q^{16}\mathbb EP(Z)^2\le25q^{21}$.

**P.** The passes are unbiased with error at most $\mathbb E_xT_2^2/n_P$. The branch has probability at most $CNq^2(1+\ln(1/q))$ given $z$. Its contribution is at most $CN\mathbb E[q^{23}(1+\ln(1/q))]/n_P\le CN^{-22-k}$.

**S.** Let $\Sigma$ be the set of inputs with $|x_i|\ge q$ at every active $i$. On $\Sigma$, $h^0=q^3\sigma$ on the active coordinates for a sign pattern $\sigma\in\{\pm1\}^J$, uniform given $\Sigma$. With $\pi_\Sigma=(2\Phi(-q))^J$,

$$
\mu=T_1+\pi_\Sigma2^{-J}\sum_\sigma T_2(\sigma)+\mathbb E_x\big[T_2(x)\mathbf 1_{x\notin\Sigma}\big].
$$

Compute the first two terms exactly and estimate the third by $N^{-k}\sum_{t\le N^k}T_2(x_t)\mathbf 1_{x_t\notin\Sigma}$. Since $\Pr(|x_i|<q)\le q$, the error averages over $G$ to at most $25q^{22}J/N^k$. Its contribution is $O((1+\ln N)^5N^{-22-k})$. Enumerate patterns in reflected Gray code on $J_{\max}=\lfloor(k+1)\log_2N\rfloor$ bits, where bit $j$ acts on the $j$th active coordinate for $j\le J$ and on none otherwise. Each pattern then appears $2^{J_{\max}-J}$ times. A flip changes $\bar M_1h^0$ by $\pm2q^3$ times one column of $\bar M_1$, so each step costs $O(N)$, including $y$, $\bar wy$ and $\operatorname{mean}(y\odot y)$. Active coordinates are gathered once by sorting, and the total cost is $\widetilde O(N^{k+2})$.

**H.** Let $P_\le=\sum_{n\le M_0}\widehat A_n\mathrm{He}_n/\sqrt{n!}$ with $M_0=\lceil C_0\sqrt J(1+\ln N)\rceil$ and $n_H=N^k\lceil\sqrt{M_0}\rceil$. Return

$$
\widehat\mu=T_1+\frac{q^8}{n_H}\sum_{t\le n_H}\lambda_{x_t}P_\le(\langle G,e_{x_t}\rangle)
$$

for independent inputs $x_t$. Hermite orthogonality and $0\le\langle e_x,e_{x'}\rangle\le1$ give

$$
\mathbb E(\widehat\mu-\mu)^2\le50q^{16}\Big[\frac1{n_H}\sum_{n\le M_0}\widehat A_n^2+\mathbb EP(Z)^2\,\mathbb E_{x,x'}\langle e_x,e_{x'}\rangle^{M_0}\Big].
$$

Since $M_0q^2\le1/16$, the first term is $O(q^{22}N^{-k})$. Pairs without an opposite coordinate have probability at most $e^{1/4}2^{-J}<e^{1/4}N^{-k-1}$. Otherwise separation holds off matrix events of probability $\nu$, since $J\le(1+\ln N)^5$, and then $\langle e_x,e_{x'}\rangle^{M_0}\le e^{-c_dC_0(1+\ln N)}\le N^{-k-1}$ for $C_0\ge(k+1)/c_d$. The contribution is $O(N^{-22-k})$. Compute the $\widehat A_n$ to precision $2^{-2b}$ by integrating the Taylor expansion of $\varphi$ on $[-q,q]$ exactly and evaluate $P_\le$ by the three-term recurrence. Each sample costs $O(N^2+M_0)$, so the total is $\widetilde O(N^{k+2})$.

Summing, the real error is $O((1+\ln N)^5N^{-22-k})+\nu\le K(1+\ln N)^KV_N/N^{k+1}$ at cost $\widetilde O(N^{k+2})\le\widetilde O(N^kt_I)$. The estimator runs on the printed model under the coupling above. Use a dyadic logarithm in the cutoffs and sample counts, enlarging constants as needed. The probability of $q<2^{-\alpha b}$ is $O(\sqrt N\,2^{-\alpha b/2})=\nu$ for any fixed $\alpha>0$. Reject such inputs. The $\chi_1^2$ density bounds the probability of a change in the upper cutoff for $q$. Conditional on $z,T$, a window test within $\delta=N^{O(1)}2^{-b}$ of either threshold has probability at most $F_*(2\delta)=\nu$ by concavity. Fresh saturation tests have bounded density conditional on $q$. A union bound gives agreement off probability $\nu$.

For $q\ge2^{-\alpha b}$, normalising the directions amplifies input errors by at most $N^{O(1)}q^{-O(1)}$. Choose $\alpha$ small enough that this is at most $2^{b/8}$ for large $N$. Conditional on the directions, all Gaussian readout arguments lie in $[-\ln N,\ln N]$ off probability $\nu$. There $|\mathrm{He}_n(t)|/\sqrt{n!}\le1.1e^{t^2/4}$ and $\mathrm{He}'_n=n\mathrm{He}_{n-1}$ bound the normalised values and derivatives through $M_0$ by $2^{b/4}$ for large $N$. The coefficients vary Lipschitzly in $q$ by Cauchy–Schwarz and $|\partial_q P|\le2$ almost everywhere. Use polynomially many guard bits in $b$ for the polynomial degrees and coefficient lengths involved. The total change is at most $2^{-b/2}$ for large $N$. Outputs are clipped to $[0,2]$, so the bound transfers with an added $\nu$, absorbed by regularity. Print uniformly with masks and sorting networks as in Theorem 8. Below the budget threshold use [[SAMPLING_THEN_ENUMERATION|Theorem 5]], and cover finitely many widths by enlarging $K$. No advice is used, proving (c).

# RELATION TO MOTIVATION

The first limitation of [[MECHANISTIC_TO_ORDER_K|Definition 14]] is that accuracy alone gives no structural test. Parts (b) and (c) make this concrete at every order. On $A_{{\rm win},1}$ an advice-free estimator attains each order $k$. With a polynomial bound on the sum of absolute coefficients, forward-pass forms need about $N^{k+1}$ passes even when coefficients and inputs see every weight except the readout. [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]] gives the same pass bound for ReLU networks with arbitrary coefficients independent of training. [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] separates only at its single order $p$, with pass bound $cN^{p+3/4}$.

The model-only term penalises coefficient sums other than one. The input-dependent term spreads the conditional mean over many directions, each pass adding rank one in Block II. The estimator reads the readout twice: through the exact model-only term and through Hermite truncation of the window. The readout enters through the window $P$, so side information on the other weights does not help forms. With a linear readout it would make $N$ passes exact.

The scalar $q$ of size $1/N$ sets the windows, and about $\frac2\pi\zeta|T|\ln N$ of them are active. For $d\ge2$ enumeration needs a dense product per pattern. [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]] shows that $A_{{\rm win},2}$ is advice-free mechanistic at every order $k\ge2$. $A_{{\rm win},d}$ with $d\ge3$, and $A_{{\rm win},2}$ at order one, are the candidate obstructions in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]]. Without scalar operands, untrained architectures reach every order ([[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]]).

Measured at small $q$: $\mathbb EP(Z)^2/q^5=0.4255$, matching $\frac{16}{15}\varphi(0)$, and $|\widehat A_n|/(q^3n^{-1/4})$ lies between $0.469$ and $0.474$ on the band.
